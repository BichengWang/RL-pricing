"""Planning pilot for the RL-estimator study. Training sessions only; no validation or test return is read.

A batched, differentiable copy of the benchmark account (torch, float64) and the gradient
estimators the plan compares. ``check_account`` proves the copy equals ``PortfolioEnv``.
"""
from __future__ import annotations

import dataclasses
import math

import numpy as np
import torch
from torch import nn

from rl.bench.features import LOOKBACK, N_FEATURES, feature_panel
from rl.bench.gym_env import PortfolioEnv
from rl.bench.market import MarketData

torch.set_default_dtype(torch.float64)
torch.set_num_threads(1)


class Market:
    """Tensors of a panel whose assets are all listed (ETF, industry and planted panels)."""

    def __init__(self, data: MarketData, fee: float):
        assert np.isfinite(data.close).all(), "pilot supports fully listed panels only"
        self.data, self.fee, self.n = data, fee, len(data.tickers)
        self.features = torch.from_numpy(feature_panel(data).copy()).flatten(1)
        o, c = torch.from_numpy(data.open.copy()), torch.from_numpy(data.close.copy())
        self.night = torch.ones_like(c)
        self.night[1:] = o[1:] / c[:-1]          # close t-1 -> open t
        self.day = c / o                          # open t -> close t
        self.first = LOOKBACK
        self.obs_size = self.features.shape[1] + self.n + 1

    def starts(self, length: int) -> np.ndarray:
        """First traded session of every possible window, as PortfolioEnv draws them."""
        return np.arange(self.first, len(self.data) - length + 1)


def post_fee(target, pre, fee):
    """Post-fee equity V solving V + fee * sum|w V - pre| = 1, differentiable in w and pre (Newton, as the engine)."""
    v = torch.ones(target.shape[0])
    with torch.no_grad():
        for _ in range(target.shape[1] + 2):
            s = torch.sign(target * v[:, None] - pre)
            new = (1 + fee * (s * pre).sum(1)) / (1 + fee * (s * target).sum(1))
            done = (new - v).abs().max() <= 1e-15
            v = new
            if done:
                break
        s = torch.sign(target * v[:, None] - pre)
    return (1 + fee * (s * pre).sum(1)) / (1 + fee * (s * target).sum(1))


def step(market: Market, t, held, target):
    """Trade to ``target`` at session ``t``'s open; returns (log growth close to close, weights at the close)."""
    grown = held * market.night[t]
    gross = grown.sum(1) + 1 - held.sum(1)
    pre = grown / gross[:, None]
    net = post_fee(target, pre, market.fee)
    marked = target * market.day[t]
    close = marked.sum(1) + 1 - target.sum(1)
    return torch.log(gross * net * close), marked / close[:, None]


class Actor(nn.Module):
    """Dirichlet policy over assets and cash: the repo's SimplexActor head and network."""

    def __init__(self, inputs, assets, hidden=64, value=False):
        super().__init__()
        def mlp(out):
            return nn.Sequential(nn.Linear(inputs, hidden), nn.Tanh(), nn.Linear(hidden, hidden), nn.Tanh(), nn.Linear(hidden, out))
        self.net, self.assets = mlp(assets + 1), assets
        self.value = mlp(1) if value else None

    def alpha(self, obs):
        return nn.functional.softplus(self.net(obs)).clamp(0.05, 100.0)

    def mean(self, obs):
        a = self.alpha(obs)
        return a / a.sum(-1, keepdim=True)

    def dist(self, obs):
        return torch.distributions.Dirichlet(self.alpha(obs), validate_args=False)


def rollout(market, actor, starts, length, mode="sample", grad=False):
    """Trade every window in ``starts`` from cash. mode: sample | mean. Returns dict of (B, T, ...) tensors."""
    b = len(starts)
    held = torch.zeros(b, market.n)
    t = torch.as_tensor(np.asarray(starts), dtype=torch.long)
    out = {"obs": [], "act": [], "rew": []}
    with torch.set_grad_enabled(grad):
        for k in range(length):
            obs = torch.cat([market.features[t - 1 + k], held, 1 - held.sum(1, keepdim=True)], 1)
            if mode == "mean":
                full = actor.mean(obs)
            else:
                d = actor.dist(obs)
                full = d.rsample() if grad else d.sample()
                full = full.clamp_min(1e-300)     # keeps log finite; the draw itself is what is traded and scored
            rew, held = step(market, t + k, held, full[:, :-1])
            out["obs"].append(obs); out["act"].append(full); out["rew"].append(rew)
    return {k: torch.stack(v, 1) for k, v in out.items()}


def flat_grad(actor):
    return torch.cat([(p.grad if p.grad is not None else torch.zeros_like(p)).flatten() for p in actor.net.parameters()])


def group_advantage(ret, groups, size, kind):
    """ret (groups*size, T) rewards -> per-step advantages of the named estimator."""
    r = ret.reshape(groups, size, -1)
    total = r.sum(2)
    if kind == "raw":
        a = total
    elif kind == "pooled":                    # batch mean over every trajectory
        a = total - total.mean()
    elif kind == "loo":                       # leave-one-out group mean (RLOO)
        a = (total - total.mean(1, keepdim=True)) * size / (size - 1)
    elif kind == "zscore":                    # GRPO
        a = (total - total.mean(1, keepdim=True)) / (total.std(1, unbiased=False, keepdim=True) + 1e-8)
    elif kind == "rtg":                       # per-step reward-to-go against the group (GR2PO-style)
        togo = r.flip(2).cumsum(2).flip(2)
        return ((togo - togo.mean(1, keepdim=True)) * size / (size - 1)).reshape(groups * size, -1)
    else:
        raise ValueError(kind)
    return a.reshape(-1, 1).expand(-1, r.shape[2])


def check_account(data, fee, length=40, trials=6, seed=0):
    """Largest absolute difference between this account and PortfolioEnv on random actions."""
    market, rng, worst = Market(data, fee), np.random.default_rng(seed), 0.0
    for _ in range(trials):
        env = PortfolioEnv(data, fee, length)
        obs, info = env.reset(seed=int(rng.integers(2**31)))
        t0 = data.index_of(info["date"]) + 1
        held = torch.zeros(1, market.n)
        for k in range(length):
            logits = rng.normal(0, 2, market.n + 1).clip(-5, 5)
            full = np.exp(logits - logits.max()); full /= full.sum()
            _, rew, _, _, _ = env.step(logits)
            r, held = step(market, torch.tensor([t0 + k]), held, torch.from_numpy(full[None, :-1]))
            worst = max(worst, abs(float(r) - rew), float(np.abs(held[0].numpy() - env._account.weights(t0 + k)).max()))
    return worst


def planted(data: MarketData, ic: float, seed: int, sessions: int | None = None):
    """Real returns with all predictability of the mean destroyed, then a known signal planted.

    Demeaned daily *vectors* of asset log returns are resampled in blocks (stationary bootstrap, mean block 20)
    and each day's whole vector is multiplied by an independent random sign. Co-movement, fat tails and volatility
    clustering survive; the expected log return given the past is exactly zero, so at ic=0 no direction can be predicted. The planted
    part adds ic * sigma_i * z_i(t-1), z the cross-sectional z-score of the sign-flipped 5-session return
    (short-term reversal), a column of the observation (ret_5). Volume is constant.
    """
    rng = np.random.default_rng(seed)
    lr = np.diff(np.log(data.close), axis=0)
    n_days, n = lr.shape
    want = sessions or n_days
    idx = np.empty(want + 1, dtype=int); cur = int(rng.integers(n_days))
    for i in range(want + 1):
        cur = int(rng.integers(n_days)) if rng.random() < 1 / 20 else (cur + 1) % n_days
        idx[i] = cur
    base = (lr[idx] - lr.mean(0)) * rng.choice([-1.0, 1.0], (want + 1, 1))
    market = base.mean(1, keepdims=True)
    idio = base - market
    source = lr - lr.mean(0); sigma = (source - source.mean(1, keepdims=True)).std(0)     # fixed by the source panel, not by the draw
    x = np.zeros((want + 1, n)); level = np.zeros((want + 2, n))
    for t in range(want + 1):
        z = np.zeros(n)
        if t >= 5:
            past = level[t] - level[t - 5]
            s = past.std()
            z = -(past - past.mean()) / s if s > 0 else z
        x[t] = z
        level[t + 1] = level[t] + market[t] + idio[t] + ic * sigma * z
    close = 100 * np.exp(level[1:])
    opens = np.vstack([np.full(n, 100.0), close[:-1]])   # no overnight gap: a fill at the open earns the whole session
    dates = np.arange(np.datetime64("1900-01-01"), np.datetime64("1900-01-01") + len(close))
    hi, lo = np.maximum(opens, close), np.minimum(opens, close)
    return MarketData(dates, data.tickers, opens, hi, lo, close, np.ones_like(close))
