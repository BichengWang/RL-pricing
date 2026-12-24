"""Learning runs of the plan. One learning rate (1e-3) for every arm, final checkpoint, no selection.

usage: runs.py <net> <sessions> <ic> <seed> <groups> <out.jsonl> <arm,arm,...>
Every seed has its own training market and its own 20,000-session test market. All arms of a seed start from the same
actor. Growth is annualised log growth after fees; excess is over 1/N buy and hold and over 1/N rebalanced daily.
"""
import json, os, sys, time
import numpy as np, torch
from torch import nn
from lib import Actor, Market, group_advantage, planted, rollout, step
from rl.bench.data import load_task_data
from rl.bench.tasks import get_task

FEE, T, G, EPOCHS, UPDATES, LR = 0.0005, 21, 8, 4, 595, 1e-3
task = get_task("us-sectors"); d = load_task_data(task, cache_dir=os.environ["RL_PRICING_DATA"]); base = d.rows(0, d.index_of(task.validation_start))

class Shared(nn.Module):
    """One scorer applied to every asset (its features, their cross-sectional means, its weight, cash) and one for cash."""
    def __init__(self, n, hidden=64):
        super().__init__(); self.n = n
        mk = lambda i: nn.Sequential(nn.Linear(i, hidden), nn.Tanh(), nn.Linear(hidden, hidden), nn.Tanh(), nn.Linear(hidden, 1))
        self.asset, self.cash = mk(24), mk(12)
    def forward(self, obs):
        n = self.n; f = obs[..., :11 * n].reshape(*obs.shape[:-1], n, 11); w = obs[..., 11 * n:12 * n, None]; c = obs[..., -1:]
        m = f.mean(-2); mm = m[..., None, :].expand_as(f); cc = c[..., None, :].expand(*f.shape[:-1], 1)
        return torch.cat([self.asset(torch.cat([f, mm, w, cc], -1)).squeeze(-1), self.cash(torch.cat([m, c], -1))], -1)

@torch.no_grad()
def evaluate(market, policy, chunk=400):
    s0 = np.arange(market.first, len(market.data) - chunk + 1, chunk); t = torch.as_tensor(s0); held = torch.zeros(len(s0), market.n); tot = turn = 0.0
    for k in range(chunk):
        obs = torch.cat([market.features[t - 1 + k], held, 1 - held.sum(1, keepdim=True)], 1); w = policy(obs, t - 1 + k, held)
        turn += (w - held).abs().sum(1).mean().item(); r, held = step(market, t + k, held, w); tot += r.mean().item()
    return 252 * tot / chunk, 252 * turn / chunk
daily = lambda obs, t, held: torch.full_like(held, 1 / held.shape[1])
hold = lambda obs, t, held: torch.where(held.sum(1, keepdim=True) > 0, held, torch.full_like(held, 1 / held.shape[1]))

def signal(market):
    c = torch.log(torch.from_numpy(market.data.close.copy())); past = torch.zeros_like(c); past[5:] = c[5:] - c[:-5]
    return -(past - past.mean(1, keepdim=True)) / past.std(1, unbiased=False, keepdim=True).clamp_min(1e-12)
def rule(z, tau, speed):
    def f(obs, t, held):
        w = torch.softmax(z[t] * tau, 1); return torch.where(held.sum(1, keepdim=True) > 0, held + speed * (w - held), w)
    return f
def tuned_rule(ic):
    tune = Market(planted(base, ic, 7000, sessions=20000), FEE); z = signal(tune)
    return max(((tau, sp) for tau in (0, .25, .5, 1, 2, 4, 8) for sp in (.05, .1, .2, .4, .7, 1.0)), key=lambda p: evaluate(tune, rule(z, *p))[0])

def fit(arm, net, groups, seed, train):
    torch.manual_seed(seed); a = Actor(train.obs_size, train.n)
    if net == "shared": torch.manual_seed(seed); a.net = Shared(train.n)
    start = float(sum(p.sum() for p in a.net.parameters()))
    torch.manual_seed(10_000 + seed); critic = Actor(train.obs_size, train.n, value=True).value if arm == "ppo" else None
    torch.manual_seed(20_000 + seed); rng = np.random.default_rng(seed); params = list(a.net.parameters()); opt = torch.optim.Adam(params, LR)
    vopt = torch.optim.Adam(critic.parameters(), 1e-3) if critic is not None else None; B = G * groups
    for _ in range(UPDATES):
        s = rng.choice(train.starts(T), B) if arm in ("ppo", "pooled", "path", "path_mean") else np.repeat(rng.choice(train.starts(T), groups), G)
        if arm.startswith("path"):
            loss = -rollout(train, a, s, T, mode="mean" if arm == "path_mean" else "sample", grad=True)["rew"].sum(1).mean() * 100
            opt.zero_grad(); loss.backward(); nn.utils.clip_grad_norm_(params, 0.5); opt.step(); continue
        ro = rollout(train, a, s, T)
        if arm == "ppo":
            with torch.no_grad(): v = critic(ro["obs"]).squeeze(-1)
            rew = ro["rew"] * 100; nv = torch.cat([v[:, 1:], torch.zeros(B, 1)], 1); delta = rew + nv - v; adv = torch.zeros_like(delta); g = 0
            for k in reversed(range(T)): g = delta[:, k] + 0.95 * g; adv[:, k] = g
            target = adv + v; adv = (adv - adv.mean()) / (adv.std() + 1e-8)
        else:
            adv = group_advantage(ro["rew"], groups, G, {"pooled": "pooled", "rloo": "loo", "grpo": "zscore", "gspo": "zscore", "rtg": "rtg"}[arm])
            if arm not in ("grpo", "gspo"): adv = adv / (adv.std() + 1e-12)     # one scale per update, no per-group reweighting
        with torch.no_grad(): old = a.dist(ro["obs"]).log_prob(ro["act"])
        for _ in range(EPOCHS):
            dl = a.dist(ro["obs"]).log_prob(ro["act"]) - old
            r, A = (dl.mean(1).exp(), adv[:, 0]) if arm == "gspo" else (dl.exp(), adv)
            loss = -torch.min(r * A, r.clamp(0.8, 1.2) * A).mean()
            opt.zero_grad(); loss.backward(); nn.utils.clip_grad_norm_(params, 0.5); opt.step()
            if critic is not None:
                vl = ((critic(ro["obs"]).squeeze(-1) - target) ** 2).mean(); vopt.zero_grad(); vl.backward(); vopt.step()
    return a, start

if __name__ == "__main__":
    net, n, ic, seed, groups, path, arms = sys.argv[1], int(sys.argv[2]), float(sys.argv[3]), int(sys.argv[4]), int(sys.argv[5]), sys.argv[6], sys.argv[7].split(",")
    train, test = Market(planted(base, ic, 1000 + seed, sessions=n), FEE), Market(planted(base, ic, 5000 + seed, sessions=20000), FEE)
    ref = {k: (evaluate(m, hold)[0], evaluate(m, daily)[0]) for k, m in (("train", train), ("test", test))}; out = []
    if "rule" in arms:
        best = json.load(open("rules.json"))[str(ic)]; g, to = evaluate(test, rule(signal(test), *best)); arms.remove("rule")
        out.append({"arm": "rule", "ic": ic, "seed": seed, "best": best, "test": g - ref["test"][0], "test_vs_daily": g - ref["test"][1], "turnover": to})
    for arm in arms:
        t0 = time.time(); a, start = fit(arm, net, groups, seed, train); sec = time.time() - t0; pol = lambda obs, t, held: a.mean(obs)[:, :-1]
        (tr, _), (te, to) = evaluate(train, pol), evaluate(test, pol)
        out.append({"arm": arm, "net": net, "sessions": n, "ic": ic, "seed": seed, "steps": UPDATES * G * groups * T, "seconds": round(sec, 1), "start": start, "train": tr - ref["train"][0], "test": te - ref["test"][0], "test_vs_daily": te - ref["test"][1], "turnover": to})
    with open(path, "a") as f: f.write("".join(json.dumps(r) + "\n" for r in out))
