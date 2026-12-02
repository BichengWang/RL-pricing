"""A0 §7.2 time-level statistics and §7.3 power and track record.

This module owns the time-level primitives (the studentised circular block
bootstrap, the Politis-White-Patton block length, StepM/SPA_c, R0's
unstudentised bootstrap, the HAC and Jobson-Korkie columns, and Lo's eta).
:mod:`stats_a0` keeps the t/normal/Holm machinery, the seed-level statistics,
and :func:`stats_a0.min_track_record`.

The public entry point, :func:`time_analysis`, runs the market-noise family
F-1N (each setup's seed-averaged DRL series against that setup's 1/N), writes
the seed-0/seed-1 primary payload to disk before computing any secondary
column, and assembles §7.3.

Inputs are daily simple returns. ``curves`` maps::

    curves[setup][agent] = (n_seeds, T) array
    curves[setup]["1/N"] = (T,) array
    curves[setup]["lstm"] = (n_runs, T) array   # optional, C only

The LSTM series is tested like every DRL cell but stays outside the 15-test
Holm family and outside the StepM/SPA_c family, as the registration says.
"""

from __future__ import annotations

import json
import math
import os
import sys
from pathlib import Path
from statistics import NormalDist
from typing import Mapping, Sequence

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))
import stats_a0  # noqa: E402

__all__ = [
    "time_analysis",
    "pw_block_length",
    "studentised_cbb",
    "joint_studentised_cbb",
    "stepm",
    "spa_c",
    "stepm_spa",
    "r0_bootstrap",
    "delta_method_hac",
    "bartlett_lag",
    "jobson_korkie",
    "autocorrelations",
    "lo_eta",
    "autocorrelation_lo",
    "mde_80",
    "power_against_edge",
]

PERIODS_PER_YEAR = 252.0
FAMILY_NAME = "F-1N"
ONE_OVER_N = "1/N"
LSTM = "lstm"
BLOCK_GRID = (1, 4, 8, 16, 32, 63)
HOLM_ALPHA = 0.05
NORMAL = NormalDist()
#: v1's printed Table 4 Sharpe ratios, used by §7.3 as the planning reference.
V1_PRINTED_SHARPE = {
    "a2c": 0.82,
    "ppo": 1.09,
    "ddpg": 1.38,
    "td3": 1.37,
    "sac": 1.33,
}
#: SPY's stored Sharpe ratio (848a611 cell 52), used by §7.3's MinTRL (b).
SPY_SHARPE = 0.997196
#: Float residue guard used by rl.trade.metrics.has_variance.
_VARIANCE_FLOOR = 1e-12
PPY = int(PERIODS_PER_YEAR)
_CHUNK_ELEMENTS = 4_000_000


# ---------------------------------------------------------------------------
# small helpers


def _clean_float(value) -> float | None:
    """JSON-safe float; non-finite and missing values become None."""
    if value is None:
        return None
    number = float(value)
    return number if math.isfinite(number) else None


def _clean_int(value) -> int | None:
    if value is None:
        return None
    return int(value)


def _jsonable(value):
    """Recursively convert numpy scalars/arrays to JSON-compatible objects."""
    if isinstance(value, dict):
        return {str(key): _jsonable(item) for key, item in value.items()}
    if isinstance(value, (list, tuple)):
        return [_jsonable(item) for item in value]
    if isinstance(value, np.ndarray):
        return [_jsonable(item) for item in value.tolist()]
    if isinstance(value, (bool, np.bool_)):
        return bool(value)
    if isinstance(value, (int, np.integer)):
        return int(value)
    if isinstance(value, (float, np.floating)):
        return _clean_float(value)
    if value is None or isinstance(value, str):
        return value
    raise TypeError(f"not JSON-compatible: {type(value)!r}")


def _write_json(path, payload) -> None:
    target = Path(path)
    target.parent.mkdir(parents=True, exist_ok=True)
    text = json.dumps(_jsonable(payload), indent=2, sort_keys=True) + "\n"
    tmp = target.with_name(target.name + ".tmp")
    tmp.write_text(text, encoding="utf-8")
    os.replace(tmp, target)


def _has_variance(std, mean):
    return std > _VARIANCE_FLOOR * np.maximum(1.0, np.abs(mean))


def _sharpe_period(returns) -> float | None:
    r = np.asarray(returns, dtype=float)
    mean, std = float(r.mean()), float(r.std(ddof=1))
    if not _has_variance(std, mean):
        return None
    return mean / std


def _sharpe_annual(returns) -> float | None:
    ratio = _sharpe_period(returns)
    return None if ratio is None else ratio * math.sqrt(PERIODS_PER_YEAR)


def _sample_moments(returns) -> tuple[float | None, float | None]:
    """Skewness and non-excess kurtosis from ddof-0 standardised values."""
    r = np.asarray(returns, dtype=float)
    std = float(r.std())
    if not _has_variance(std, float(r.mean())):
        return None, None
    z = (r - r.mean()) / std
    return float(np.mean(z**3)), float(np.mean(z**4))


def _mintrl(
    sr: float | None,
    skew: float | None,
    kurt: float | None,
    *,
    sr_star: float | None = 0.0,
) -> float | None:
    """Bailey-López de Prado minimum track record length, in sessions."""
    if sr is None or sr_star is None or skew is None or kurt is None:
        return None
    if not (math.isfinite(sr) and math.isfinite(sr_star)):
        return None
    result = stats_a0.min_track_record(sr, sr_star, skew=skew, kurt=kurt)
    return None if not result["defined"] else float(result["sessions"])


def _median_half_up(values: Sequence[int]) -> int:
    ordered = sorted(int(v) for v in values)
    n = len(ordered)
    if n == 0:
        raise ValueError("median of no blocks")
    if n % 2:
        return ordered[n // 2]
    return int(math.floor((ordered[n // 2 - 1] + ordered[n // 2]) / 2.0 + 0.5))


def _below(value: float | None, alpha: float = HOLM_ALPHA) -> bool:
    return value is not None and value < alpha


def _cell_id(setup: str, agent: str) -> str:
    return f"{setup}.{agent}"


# ---------------------------------------------------------------------------
# §7.2 primitives (owned here; stats_a0 keeps §7.1, §7.3+ and Holm)


def _series(x, name: str, *, minimum: int = 2) -> np.ndarray:
    a = np.asarray(x, dtype=float)
    if a.ndim != 1:
        raise ValueError(f"{name} must be one-dimensional, got shape {a.shape}")
    if a.size < minimum:
        raise ValueError(f"{name} needs at least {minimum} observations, got {a.size}")
    if not np.isfinite(a).all():
        raise ValueError(f"{name} contains NaN or infinite values")
    return a


def _sharpe(r: np.ndarray) -> float:
    std = float(r.std(ddof=1))
    return float(r.mean() / std) if _has_variance(std, r.mean()) else float("nan")


def normal_cdf(x: float) -> float:
    return float(NORMAL.cdf(float(x)))


def pw_block_length(psi, *, cap: bool = True) -> tuple[float, int]:
    """Politis-White (2004) automatic block length with Patton et al. (2009).

    Returns ``(b_hat, b_int)`` where ``b_hat`` is the unrounded estimate (the
    registration caps it at ``ceil(min(3 sqrt(T), T/3))``) and ``b_int`` is
    ``max(1, floor(b_hat + 0.5))``, half rounding up.
    """
    x = np.asarray(psi, dtype=float)
    if x.ndim != 1:
        raise ValueError("psi must be one-dimensional")
    if not np.isfinite(x).all():
        raise ValueError("psi contains NaN or infinite values")
    n = x.size
    if n < 10:
        return 1.0, 1
    x = x - x.mean()
    kn = max(5, int(math.ceil(math.sqrt(math.log10(n)))))
    mmax = int(math.ceil(math.sqrt(n))) + kn
    bmax = int(math.ceil(min(3.0 * math.sqrt(n), n / 3.0)))
    max_lag = min(mmax + kn, n - 1)
    acov = np.array([float(np.dot(x[: n - k], x[k:]) / n) for k in range(max_lag + 1)])
    if acov[0] <= 0.0:
        return 1.0, 1
    rho = acov / acov[0]
    crit = 2.0 * math.sqrt(math.log10(n) / n)
    mhat = mmax
    for m in range(0, mmax + 1):
        if m + kn <= max_lag and np.all(np.abs(rho[m + 1 : m + kn + 1]) < crit):
            mhat = m
            break
    M = min(2 * mhat, mmax)
    if M == 0:
        g_hat = 0.0
        g0 = acov[0]
    else:
        ks = np.arange(-M, M + 1)
        s = ks / M
        lam = np.where(
            np.abs(s) <= 0.5,
            1.0,
            np.where(np.abs(s) <= 1.0, 2.0 * (1.0 - np.abs(s)), 0.0),
        )
        r = acov[np.abs(ks)]
        g_hat = float(np.sum(lam * np.abs(ks) * r))
        g0 = float(np.sum(lam * r))
    denominator = (4.0 / 3.0) * g0 * g0
    if denominator <= 0.0:
        b_hat = 1.0
    else:
        b_hat = (2.0 * g_hat * g_hat / denominator) ** (1.0 / 3.0) * n ** (1.0 / 3.0)
    if cap:
        b_hat = min(b_hat, float(bmax))
    b_int = max(1, int(math.floor(b_hat + 0.5)))
    return float(b_hat), b_int


def _cbb_moments(y: np.ndarray) -> tuple[float, np.ndarray]:
    """Per-period Sharpe difference and its gradient at one 4-moment vector."""
    mu = y.mean(axis=0)
    va = mu[2] - mu[0] ** 2
    vb = mu[3] - mu[1] ** 2
    d = mu[0] / math.sqrt(va) - mu[1] / math.sqrt(vb)
    grad = np.array(
        [
            mu[2] / va**1.5,
            -mu[3] / vb**1.5,
            -mu[0] / (2.0 * va**1.5),
            mu[1] / (2.0 * vb**1.5),
        ]
    )
    return float(d), grad


def _cbb_stat_rows(y: np.ndarray, block: int) -> tuple[np.ndarray, np.ndarray]:
    """Vectorised Delta_m and se for rows of y, shape ``(rows, T, 4)``."""
    rows, T, _ = y.shape
    mu = y.mean(axis=1)
    va = mu[:, 2] - mu[:, 0] ** 2
    vb = mu[:, 3] - mu[:, 1] ** 2
    with np.errstate(divide="ignore", invalid="ignore"):
        d = mu[:, 0] / np.sqrt(va) - mu[:, 1] / np.sqrt(vb)
        grad = np.stack(
            (
                mu[:, 2] / va**1.5,
                -mu[:, 3] / vb**1.5,
                -mu[:, 0] / (2.0 * va**1.5),
                mu[:, 1] / (2.0 * vb**1.5),
            ),
            axis=1,
        )
        n_blocks = T // block
        z = (
            (y[:, : n_blocks * block, :] - mu[:, None, :])
            .reshape(rows, n_blocks, block, 4)
            .mean(axis=2)
            * math.sqrt(block)
        )
        psi = np.einsum("rlk,rlj->rkj", z, z) / n_blocks
        variance = np.einsum("rk,rkj,rj->r", grad, psi, grad) / T
        se = np.sqrt(variance)
    se = np.where(np.isfinite(se) & (se > 0.0), se, np.inf)
    return d, se


def _block_indices(starts: np.ndarray, block: int, T: int) -> np.ndarray:
    """Circular block index matrix from ``(rows, ceil(T/block))`` starts."""
    rows, n_blocks = starts.shape
    pos = np.arange(block)
    idx = (starts[:, :, None] + pos[None, None, :]) % T
    return idx.reshape(rows, n_blocks * block)[:, :T]


def _cbb_core(
    series: Sequence[tuple[np.ndarray, np.ndarray]],
    *,
    block: int | None,
    n_boot: int,
    seed: int,
    chunk: int | None,
) -> list[dict]:
    """Shared studentised CBB for one or more (agent, benchmark) pairs."""
    if int(n_boot) != n_boot or n_boot < 1:
        raise ValueError(f"n_boot must be a positive integer, got {n_boot!r}")
    n_boot = int(n_boot)
    pairs = []
    T = None
    for a, b in series:
        a = _series(a, "agent returns")
        b = _series(b, "benchmark returns")
        if a.size != b.size:
            raise ValueError("agent and benchmark returns must have the same length")
        if T is None:
            T = a.size
        elif a.size != T:
            raise ValueError("all series must have the same length")
        pairs.append((a, b))
    assert T is not None
    ys = [np.column_stack((a, b, a * a, b * b)) for a, b in pairs]
    ybars = [y.mean(axis=0) for y in ys]
    stats0 = [_cbb_moments(y) for y in ys]
    delta_m = np.array([s[0] for s in stats0])
    grads = np.array([s[1] for s in stats0])

    block_hat = None
    if block is None:
        # Linearised series psi_t = grad' (y_t - ybar), one per pair; with
        # several pairs (not used by the registered calls) average them.
        psi = np.mean(
            [g @ (y - ybar).T for g, y, ybar in zip(grads, ys, ybars)], axis=0
        )
        block_hat, block = pw_block_length(psi)
    block = int(block)
    if block < 1 or block > T:
        raise ValueError(f"block must lie in 1..{T}, got {block}")

    t_obs = np.empty(len(pairs))
    se_obs = np.empty(len(pairs))
    for i, y in enumerate(ys):
        _, se = _cbb_stat_rows(y[None], block)
        se_obs[i] = se[0]
    for i in range(len(pairs)):
        t_obs[i] = (
            delta_m[i] / se_obs[i]
            if np.isfinite(se_obs[i]) and se_obs[i] > 0
            else np.inf
        )

    rng = np.random.default_rng(int(seed))
    n_blocks = int(math.ceil(T / block))
    starts = rng.integers(0, T, size=(n_boot, n_blocks))
    if chunk is None:
        chunk = max(1, 2_000_000 // max(1, T))
    chunk = int(chunk)

    k = len(pairs)
    t_star = np.empty((k, n_boot))
    delta_star = np.empty((k, n_boot))
    se_star = np.empty((k, n_boot))
    for lo in range(0, n_boot, chunk):
        hi = min(n_boot, lo + chunk)
        idx = _block_indices(starts[lo:hi], block, T)
        for i, y in enumerate(ys):
            d, se = _cbb_stat_rows(y[idx], block)
            delta_star[i, lo:hi] = d
            se_star[i, lo:hi] = se
            with np.errstate(divide="ignore", invalid="ignore"):
                ts = (d - delta_m[i]) / se
            t_star[i, lo:hi] = np.where(np.isfinite(se) & (se > 0.0), ts, np.inf)

    out = []
    for i, (a, b) in enumerate(pairs):
        q = float(np.quantile(np.abs(t_star[i]), 0.95))
        p = (1.0 + float(np.count_nonzero(t_star[i] >= t_obs[i]))) / (n_boot + 1.0)
        delta = math.sqrt(PPY) * (_sharpe(a) - _sharpe(b))
        scale = math.sqrt(PPY) * math.sqrt((T - 1.0) / T)
        out.append(
            {
                "T": int(T),
                "block_hat": None if block_hat is None else float(block_hat),
                "block": block,
                "l": int(T // block),
                "delta": float(delta),
                "delta_m": float(delta_m[i]),
                "se": float(se_obs[i]),
                "se_annual": float(scale * se_obs[i]),
                "t_obs": float(t_obs[i]),
                "p": float(p),
                "ci95": [
                    float(scale * (delta_m[i] - q * se_obs[i])),
                    float(scale * (delta_m[i] + q * se_obs[i])),
                ],
                "q_abs_t": q,
                "t_star": t_star[i],
                "delta_star": delta_star[i],
                "se_star": se_star[i],
            }
        )
    return out


def studentised_cbb(
    agent_returns,
    benchmark,
    *,
    block: int | None = None,
    n_boot: int,
    seed: int = 0,
    chunk: int | None = None,
) -> dict:
    """Studentised circular block bootstrap of a Sharpe difference."""
    return _cbb_core(
        [(agent_returns, benchmark)], block=block, n_boot=n_boot, seed=seed, chunk=chunk
    )[0]


def joint_studentised_cbb(
    series: Mapping,
    benchmark,
    *,
    block: int,
    n_boot: int,
    seed: int = 0,
    chunk: int | None = None,
) -> dict:
    """One shared block-index set per resample for every labelled series."""
    labels = list(series)
    pairs = [(series[label], benchmark) for label in labels]
    results = _cbb_core(pairs, block=block, n_boot=n_boot, seed=seed, chunk=chunk)
    return dict(zip(labels, results))


def stepm(t_obs: Mapping, t_star, labels: Sequence[str], *, n_boot: int) -> dict:
    """Romano-Wolf StepM adjusted p-values (section 7.2)."""
    labels = list(labels)
    t = np.array([float(t_obs[k]) for k in labels])
    stars = np.asarray(t_star, dtype=float)
    if stars.shape != (len(labels), int(n_boot)):
        raise ValueError(
            f"t_star must have shape ({len(labels)}, {n_boot}), got {stars.shape}"
        )
    order = np.argsort(-t, kind="stable")
    t_sorted = t[order]
    stars_sorted = stars[order]
    p_tilde_sorted = []
    for j in range(len(labels)):
        max_stat = stars_sorted[j:].max(axis=0)
        p_tilde_sorted.append(
            (1.0 + float(np.count_nonzero(max_stat >= t_sorted[j]))) / (n_boot + 1.0)
        )
    adjusted_sorted = np.maximum.accumulate(np.array(p_tilde_sorted))
    out = {}
    for rank, (j, label) in enumerate(
        zip(range(len(labels)), [labels[i] for i in order]), start=1
    ):
        out[label] = {
            "p_tilde": float(p_tilde_sorted[rank - 1]),
            "p_adjusted": float(adjusted_sorted[rank - 1]),
            "rank": rank,
        }
    return out


def spa_c(
    t_obs: Mapping,
    delta_m,
    delta_star,
    se,
    labels: Sequence[str],
    *,
    T: int,
    n_boot: int,
) -> dict:
    """Hansen's SPA_c (section 7.2)."""
    labels = list(labels)
    t = np.array([float(t_obs[k]) for k in labels])
    dm = np.asarray(delta_m, dtype=float)
    ds = np.asarray(delta_star, dtype=float)
    s = np.asarray(se, dtype=float)
    k = len(labels)
    if dm.shape != (k,) or s.shape != (k,) or ds.shape != (k, int(n_boot)):
        raise ValueError("delta_m, se or delta_star have the wrong shape")
    T = int(T)
    if T <= 1:
        raise ValueError("T must exceed 1")
    threshold = -math.sqrt(2.0 * math.log(math.log(T)))
    mu_hat = np.where(t <= threshold, dm, 0.0)
    t_spa = max(float(np.max(t)), 0.0)
    with np.errstate(divide="ignore", invalid="ignore"):
        centred = (ds - dm[:, None] + mu_hat[:, None]) / s[:, None]
    t_star = np.maximum(np.max(centred, axis=0), 0.0)
    p = (1.0 + float(np.count_nonzero(t_star >= t_spa))) / (n_boot + 1.0)
    return {
        "T_SPA": float(t_spa),
        "p": float(p),
        "threshold": float(threshold),
        "mu_hat": mu_hat.tolist(),
    }


def stepm_spa(
    t_obs: Mapping,
    t_star,
    delta_m,
    delta_star,
    se,
    labels: Sequence[str],
    *,
    n_boot: int,
    T: int,
) -> dict:
    """StepM and SPA_c on one set of joint draws (section 7.2)."""
    return {
        "stepm": stepm(t_obs, t_star, labels, n_boot=n_boot),
        "spa_c": spa_c(t_obs, delta_m, delta_star, se, labels, T=T, n_boot=n_boot),
    }


def _stationary_indices(
    rng: np.random.Generator, rows: int, n: int, block: float
) -> np.ndarray:
    """``(rows, n)`` stationary-bootstrap paths (Politis-Romano)."""
    starts = rng.integers(0, n, size=(rows, n))
    restart = rng.random((rows, n)) < 1.0 / block
    restart[:, 0] = True
    pos = np.arange(n)
    last = np.maximum.accumulate(np.where(restart, pos, 0), axis=1)
    anchor = np.take_along_axis(starts, last, axis=1)
    return (anchor + pos - last) % n


def r0_bootstrap(
    agent_returns, benchmark, *, block: int, n_boot: int, seed: int = 0
) -> dict:
    """``rl.bench.scoring.sharpe_difference``, reproduced exactly."""
    r = _series(agent_returns, "agent returns")
    b = _series(benchmark, "benchmark returns")
    if r.size != b.size:
        raise ValueError("agent and benchmark returns must have the same length")
    if int(n_boot) != n_boot or n_boot < 1:
        raise ValueError(f"n_boot must be a positive integer, got {n_boot!r}")
    n_boot = int(n_boot)
    n = r.size
    mean_block = block
    if not (isinstance(mean_block, (int, np.integer)) and mean_block >= 1):
        raise ValueError(f"block must be an integer >= 1, got {block!r}")
    scale = math.sqrt(PPY)
    sr_r, sr_b = _sharpe(r), _sharpe(b)
    if not (math.isfinite(sr_r) and math.isfinite(sr_b)):
        return {
            "delta": float("nan"),
            "p": float("nan"),
            "draws": np.array([]),
            "sd": float("nan"),
        }
    observed = (sr_r - sr_b) * scale
    rng = np.random.default_rng(int(seed))
    chunk = max(1, _CHUNK_ELEMENTS // n)
    draws = np.empty(n_boot)
    for lo in range(0, n_boot, chunk):
        rows = min(chunk, n_boot - lo)
        idx = _stationary_indices(rng, rows, n, mean_block)
        d = np.zeros(rows)
        for series, sign in ((r, 1.0), (b, -1.0)):
            sample = series[idx]
            mean, std = sample.mean(axis=1), sample.std(axis=1, ddof=1)
            ratio = np.divide(
                mean, std, out=np.zeros(rows), where=_has_variance(std, mean)
            )
            d += sign * ratio
        draws[lo : lo + rows] = d * scale
    exceed = int(np.count_nonzero(draws - observed >= observed))
    return {
        "delta": float(observed),
        "p": float((1 + exceed) / (n_boot + 1)),
        "draws": draws,
        "sd": float(np.std(draws, ddof=1)),
    }


def jobson_korkie(agent_returns, benchmark) -> dict:
    """Jobson-Korkie (1981) with Memmel's (2003) correction, one-sided."""
    a = _series(agent_returns, "agent returns")
    b = _series(benchmark, "benchmark returns")
    if a.size != b.size:
        raise ValueError("agent and benchmark returns must have the same length")
    T = a.size
    sr_a = _sharpe(a)
    sr_b = _sharpe(b)
    rho = float(np.corrcoef(a, b)[0, 1])
    theta = 2.0 - 2.0 * rho + 0.5 * (
        sr_a * sr_a + sr_b * sr_b - 2.0 * sr_a * sr_b * rho * rho
    )
    if not theta > 0:
        z = math.nan
        p = math.nan
    else:
        z = (sr_a - sr_b) / math.sqrt(theta / T)
        p = normal_cdf(-z)
    return {
        "z": float(z),
        "p": float(p),
        "sr_a": float(sr_a),
        "sr_b": float(sr_b),
        "rho": rho,
        "theta": float(theta),
        "T": T,
    }


def autocorrelations(returns, *, max_lag: int = 5) -> list[float]:
    """Lag-1..max_lag sample autocorrelations (divisor T, mean-centred)."""
    x = _series(returns, "returns")
    x = x - x.mean()
    T = x.size
    r0 = float(np.dot(x, x) / T)
    if r0 <= 0:
        return [math.nan] * int(max_lag)
    return [
        float(np.dot(x[: T - k], x[k:]) / T / r0)
        for k in range(1, int(max_lag) + 1)
    ]


def lo_eta(returns, *, ppy: int = PPY, max_lag: int = 5) -> float:
    """Lo's (2002) annualisation factor, autocorrelations beyond max_lag zero."""
    rho = autocorrelations(returns, max_lag=max_lag)
    if any(not math.isfinite(v) for v in rho):
        return math.nan
    total = float(ppy) + 2.0 * sum(
        (ppy - k) * rho[k - 1] for k in range(1, int(max_lag) + 1)
    )
    return float(ppy / math.sqrt(total)) if total > 0 else math.nan


def autocorrelation_lo(returns, *, ppy: int = PPY, max_lag: int = 5) -> dict:
    """Both halves of the autocorrelation column, JSON-safe."""
    rho = autocorrelations(returns, max_lag=max_lag)
    total = float(ppy) + 2.0 * sum(
        (ppy - k) * rho[k - 1] for k in range(1, int(max_lag) + 1)
    )
    eta = (
        float(ppy / math.sqrt(total))
        if total > 0 and all(math.isfinite(v) for v in rho)
        else math.nan
    )
    return {"autocorrelations": rho, "eta": eta}


# ---------------------------------------------------------------------------
# input normalisation


def _returns_matrix(values, name: str) -> np.ndarray:
    a = np.asarray(values, dtype=float)
    if a.ndim == 1:
        a = a[None, :]
    if a.ndim != 2:
        raise ValueError(f"{name} must be (n_seeds, T) or (T,), got {a.shape}")
    if a.shape[0] < 1 or a.shape[1] < 2:
        raise ValueError(f"{name} has no usable observations: {a.shape}")
    if not np.isfinite(a).all():
        raise ValueError(f"{name} contains NaN or infinite values")
    if (a < -1.0).any():
        raise ValueError(f"{name} contains a simple return below -1")
    return a


def _returns_vector(values, name: str) -> np.ndarray:
    a = np.asarray(values, dtype=float)
    if a.ndim != 1:
        if a.ndim == 2 and a.shape[0] == 1:
            a = a[0]
        else:
            raise ValueError(f"{name} must be one-dimensional, got {a.shape}")
    if a.size < 2:
        raise ValueError(f"{name} has no usable observations: {a.shape}")
    if not np.isfinite(a).all():
        raise ValueError(f"{name} contains NaN or infinite values")
    if (a < -1.0).any():
        raise ValueError(f"{name} contains a simple return below -1")
    return a


def _prepare(curves: Mapping) -> dict:
    if not isinstance(curves, Mapping):
        raise TypeError("curves must be a mapping setup -> agent -> returns")
    prepared: dict = {}
    for raw_setup, block in curves.items():
        setup = str(raw_setup)
        if not isinstance(block, Mapping):
            raise TypeError(f"curves[{setup!r}] must be a mapping")
        if ONE_OVER_N not in block:
            raise ValueError(f"curves[{setup!r}] has no {ONE_OVER_N!r} vector")
        benchmark = _returns_vector(block[ONE_OVER_N], f"curves[{setup!r}][{ONE_OVER_N!r}]")
        agents: dict[str, np.ndarray] = {}
        for raw_agent, series in block.items():
            if raw_agent == ONE_OVER_N:
                continue
            agent = str(raw_agent)
            matrix = _returns_matrix(series, f"curves[{setup!r}][{agent!r}]")
            if matrix.shape[1] != benchmark.size:
                raise ValueError(
                    f"curves[{setup!r}][{agent!r}] has T={matrix.shape[1]}, "
                    f"but 1/N has T={benchmark.size}"
                )
            agents[agent] = matrix
        if not agents:
            raise ValueError(f"curves[{setup!r}] has no agent series")
        prepared[setup] = {"benchmark": benchmark, "agents": agents}
    if not prepared:
        raise ValueError("curves is empty")
    return prepared


def _is_lstm(agent: str) -> bool:
    return agent.lower() == LSTM


def _family_cells(prepared: Mapping) -> tuple[list[str], list[tuple[str, str]]]:
    setups = sorted(prepared)
    cells: list[tuple[str, str]] = []
    for setup in setups:
        for agent in sorted(prepared[setup]["agents"]):
            if not _is_lstm(agent):
                cells.append((setup, agent))
    if not cells:
        raise ValueError("curves has no DRL agent series for the F-1N family")
    return setups, cells


def _lstm_cells(prepared: Mapping) -> list[tuple[str, str]]:
    return [
        (setup, agent)
        for setup in sorted(prepared)
        for agent in sorted(prepared[setup]["agents"])
        if _is_lstm(agent)
    ]


# ---------------------------------------------------------------------------
# primary family


def _cell_payload(result: Mapping, agent_series: np.ndarray, benchmark: np.ndarray) -> dict:
    sharpe_agent = _sharpe_annual(agent_series)
    sharpe_bench = _sharpe_annual(benchmark)
    correlation = None
    if agent_series.std() > 0 and benchmark.std() > 0:
        correlation = float(np.corrcoef(agent_series, benchmark)[0, 1])
    ci = result.get("ci95")
    return {
        "T": _clean_int(result.get("T", agent_series.size)),
        "delta": _clean_float(result.get("delta")),
        "delta_m": _clean_float(result.get("delta_m")),
        "se": _clean_float(result.get("se")),
        "se_annual": _clean_float(result.get("se_annual")),
        "t_obs": _clean_float(result.get("t_obs")),
        "p": _clean_float(result.get("p")),
        "ci95": None if ci is None else [_clean_float(ci[0]), _clean_float(ci[1])],
        "q_abs_t": _clean_float(result.get("q_abs_t")),
        "block_hat": _clean_float(result.get("block_hat")),
        "block": _clean_int(result.get("block")),
        "l": _clean_int(result.get("l")),
        "n_blocks_resampled": (
            None if result.get("block") is None else int(math.ceil(agent_series.size / result["block"]))
        ),
        "sharpe_agent": _clean_float(sharpe_agent),
        "sharpe_benchmark": _clean_float(sharpe_bench),
        "correlation_with_1/N": _clean_float(correlation),
    }


def _holm(pvalues: Mapping[str, float | None]) -> dict[str, float | None]:
    usable = {key: float(value) for key, value in pvalues.items() if value is not None}
    adjusted = stats_a0.holm(usable) if usable else {}
    return {key: _clean_float(adjusted.get(key)) for key in pvalues}


def _holm_block(pvalues: Mapping[str, float | None]) -> dict:
    adjusted = _holm(pvalues)
    rejected = {key: _below(adjusted[key]) for key in pvalues}
    finite = [value for value in adjusted.values() if value is not None]
    return {
        "p_unadjusted": {key: _clean_float(value) for key, value in pvalues.items()},
        "p_adjusted": adjusted,
        "rejected": rejected,
        "any_reject": bool(any(rejected.values())),
        "min_adjusted": min(finite) if finite else None,
    }


def _primary_cell(
    prepared: Mapping,
    setup: str,
    agent: str,
    *,
    boot: int,
    seed: int,
) -> dict:
    block = prepared[setup]
    series = block["agents"][agent].mean(axis=0)
    result = studentised_cbb(series, block["benchmark"], n_boot=boot, seed=seed)
    return _cell_payload(result, series, block["benchmark"])


def _run_primary(
    prepared: Mapping,
    *,
    boot: int,
    seeds: Sequence[int],
) -> dict:
    setups, cells = _family_cells(prepared)
    ids = [_cell_id(setup, agent) for setup, agent in cells]
    seed_blocks: dict[int, dict] = {}
    p_by_seed: dict[int, dict[str, float | None]] = {}
    adjusted_by_seed: dict[int, dict[str, float | None]] = {}

    for seed in seeds:
        nested: dict[str, dict] = {}
        flat_p: dict[str, float | None] = {}
        for setup in setups:
            nested[setup] = {}
            for agent in sorted(prepared[setup]["agents"]):
                if _is_lstm(agent):
                    continue
                payload = _primary_cell(prepared, setup, agent, boot=boot, seed=seed)
                nested[setup][agent] = payload
                flat_p[_cell_id(setup, agent)] = payload["p"]

        holm = _holm_block(flat_p)
        per_setup_holm = {}
        for setup in setups:
            pvals = {
                _cell_id(setup, agent): nested[setup][agent]["p"]
                for agent in nested[setup]
            }
            per_setup_holm[setup] = _holm_block(pvals)
        seed_blocks[seed] = {
            "cells": nested,
            "holm": holm,
            "per_setup_holm": per_setup_holm,
        }
        p_by_seed[seed] = flat_p
        adjusted_by_seed[seed] = holm["p_adjusted"]

    lstm: dict[str, dict] = {}
    for setup, agent in _lstm_cells(prepared):
        lstm.setdefault(setup, {})
        for seed in seeds:
            lstm[setup][f"seed_{seed}"] = _primary_cell(
                prepared, setup, agent, boot=boot, seed=seed
            )

    stability_cells: dict[str, dict] = {}
    unresolved: list[str] = []
    holm_disagreements: list[str] = []
    for cell in ids:
        p_values = [p_by_seed[seed].get(cell) for seed in seeds]
        adjusted = [adjusted_by_seed[seed].get(cell) for seed in seeds]
        unadjusted_cross = _below(p_values[0]) != _below(p_values[1])
        holm_cross = _below(adjusted[0]) != _below(adjusted[1])
        crossed = bool(unadjusted_cross or holm_cross)
        resolved_reject = bool(
            _below(adjusted[0]) and _below(adjusted[1]) and not crossed
        )
        if crossed:
            unresolved.append(cell)
        if holm_cross:
            holm_disagreements.append(cell)
        stability_cells[cell] = {
            "p": [_clean_float(value) for value in p_values],
            "holm_adjusted": [_clean_float(value) for value in adjusted],
            "unadjusted_crosses_0.05": bool(unadjusted_cross),
            "holm_decision_crosses_0.05": bool(holm_cross),
            "unresolved": crossed,
            "resolved_reject": resolved_reject,
        }

    for seed in seeds:
        seed_blocks[seed]["holm"]["rejected_after_stability"] = {
            cell: stability_cells[cell]["resolved_reject"] for cell in ids
        }

    normalised_seeds = [int(seed) for seed in seeds]
    document = {
        "schema": "a0-market-primary-v1",
        "registration": "reports/r7-wang-zhang-retest/preregistration.md",
        "family": {
            "name": FAMILY_NAME,
            "n_tests": len(ids),
            "cells": [
                {"id": _cell_id(setup, agent), "setup": setup, "agent": agent}
                for setup, agent in cells
            ],
            "excluded": [LSTM],
        },
        "periods_per_year": int(PERIODS_PER_YEAR),
        "boot": int(boot),
        "seeds": normalised_seeds,
        "primary_seed": normalised_seeds[0],
        "stability_seed": normalised_seeds[1],
        "stability": {
            "rule": (
                "A cell whose unadjusted p or Holm decision crosses 0.05 between "
                "the two generator seeds is 'not resolved by the bootstrap' and "
                "counts as not rejected."
            ),
            "cells": stability_cells,
            "unresolved_cells": unresolved,
            "holm_decisions_disagree": holm_disagreements,
            "resolved_reject": {
                cell: entry["resolved_reject"]
                for cell, entry in stability_cells.items()
            },
            "any_resolved_reject": any(
                entry["resolved_reject"] for entry in stability_cells.values()
            ),
        },
        "lstm": lstm,
        "lstm_note": (
            "The LSTM series is tested the same way but is outside the 15-test "
            "Holm family and outside StepM/SPA_c."
        ),
    }
    for seed in seeds:
        document[f"seed_{seed}"] = seed_blocks[seed]
    return document


# ---------------------------------------------------------------------------
# secondary columns


def _block_grid(
    prepared: Mapping,
    *,
    boot: int,
) -> dict:
    _, cells = _family_cells(prepared)
    all_cells = cells + _lstm_cells(prepared)
    out: dict[str, dict] = {}
    for setup, agent in all_cells:
        block = prepared[setup]
        series = block["agents"][agent].mean(axis=0)
        blocks = {}
        for length in BLOCK_GRID:
            result = studentised_cbb(
                series, block["benchmark"], block=length, n_boot=boot, seed=0
            )
            n_blocks = series.size // length
            blocks[str(length)] = {
                "block": int(length),
                "l": int(n_blocks),
                "few_blocks": bool(n_blocks < 20),
                "delta": _clean_float(result.get("delta")),
                "se": _clean_float(result.get("se")),
                "se_annual": _clean_float(result.get("se_annual")),
                "t_obs": _clean_float(result.get("t_obs")),
                "p": _clean_float(result.get("p")),
                "ci95": (
                    None
                    if result.get("ci95") is None
                    else [
                        _clean_float(result["ci95"][0]),
                        _clean_float(result["ci95"][1]),
                    ]
                ),
            }
        out.setdefault(setup, {})[agent] = {
            "family": _cell_id(setup, agent) in {_cell_id(s, a) for s, a in cells},
            "blocks": blocks,
        }
    return out


def _r0_test(
    prepared: Mapping,
    primary: Mapping,
    *,
    boot: int,
    seeds: Sequence[int],
) -> dict:
    _, cells = _family_cells(prepared)
    all_cells = cells + _lstm_cells(prepared)
    out: dict[str, dict] = {}
    for setup, agent in all_cells:
        block = prepared[setup]
        series = block["agents"][agent].mean(axis=0)
        if _is_lstm(agent):
            auto = primary["lstm"][setup][f"seed_{seeds[0]}"]["block"]
        else:
            auto = primary[f"seed_{seeds[0]}"]["cells"][setup][agent]["block"]
        entries = []
        for length in BLOCK_GRID:
            result = r0_bootstrap(
                series, block["benchmark"], block=length, n_boot=boot, seed=0
            )
            n_blocks = series.size // length
            entries.append(
                {
                    "kind": "grid",
                    "block": int(length),
                    "l": int(n_blocks),
                    "few_blocks": bool(n_blocks < 20),
                    "delta": _clean_float(result.get("delta")),
                    "p": _clean_float(result.get("p")),
                    "draw_sd": _clean_float(result.get("sd")),
                }
            )
        auto_block = int(auto) if auto is not None else BLOCK_GRID[-1]
        result = r0_bootstrap(
            series, block["benchmark"], block=auto_block, n_boot=boot, seed=0
        )
        n_blocks = series.size // auto_block
        entries.append(
            {
                "kind": "automatic",
                "block": int(auto_block),
                "l": int(n_blocks),
                "few_blocks": bool(n_blocks < 20),
                "delta": _clean_float(result.get("delta")),
                "p": _clean_float(result.get("p")),
                "draw_sd": _clean_float(result.get("sd")),
            }
        )
        out.setdefault(setup, {})[agent] = {
            "family": _cell_id(setup, agent) in {_cell_id(s, a) for s, a in cells},
            "blocks": entries,
        }
    return out


def _seed_mean_test(
    seed_returns: np.ndarray,
    benchmark: np.ndarray,
    *,
    boot: int,
    block: int = 8,
    seed: int = 0,
    chunk: int = 200,
) -> dict:
    """Paired stationary bootstrap of the mean per-seed Sharpe minus 1/N's."""
    n = benchmark.size
    sr_agent = np.array(
        [
            np.nan if (ratio := _sharpe_period(row)) is None else ratio
            for row in seed_returns
        ]
    )
    sr_bench = _sharpe_period(benchmark)
    if not np.isfinite(sr_agent).all() or sr_bench is None:
        return {
            "difference": None,
            "ci95": [None, None],
            "p": None,
            "block": int(block),
            "n_seeds": int(seed_returns.shape[0]),
            "edge": None,
        }
    observed = float(sr_agent.mean() - sr_bench)
    rng = np.random.default_rng(seed)
    draws = np.empty(boot)
    scale = math.sqrt(PERIODS_PER_YEAR)
    for lo in range(0, boot, chunk):
        rows = min(chunk, boot - lo)
        idx = _stationary_indices(rng, rows, n, block)
        sample = seed_returns[:, idx]
        mean, std = sample.mean(axis=2), sample.std(axis=2, ddof=1)
        ratios = np.divide(
            mean,
            std,
            out=np.full_like(mean, np.nan),
            where=std > _VARIANCE_FLOOR * np.maximum(1.0, np.abs(mean)),
        )
        b = benchmark[idx]
        b_mean, b_std = b.mean(axis=1), b.std(axis=1, ddof=1)
        b_ratio = np.divide(
            b_mean,
            b_std,
            out=np.full_like(b_mean, np.nan),
            where=b_std > _VARIANCE_FLOOR * np.maximum(1.0, np.abs(b_mean)),
        )
        draws[lo : lo + rows] = (ratios.mean(axis=0) - b_ratio) * scale
    draws = draws[np.isfinite(draws)]
    if draws.size == 0:
        return {
            "difference": _clean_float(observed * scale),
            "ci95": [None, None],
            "p": None,
            "block": int(block),
            "n_seeds": int(seed_returns.shape[0]),
            "edge": None,
        }
    lo, hi = np.percentile(draws, [2.5, 97.5])
    p = (1.0 + np.count_nonzero(draws - observed * scale >= observed * scale)) / (
        boot + 1.0
    )
    return {
        "difference": _clean_float(observed * scale),
        "ci95": [_clean_float(lo), _clean_float(hi)],
        "p": _clean_float(p),
        "block": int(block),
        "n_seeds": int(seed_returns.shape[0]),
        "edge": bool(lo > 0.0),
    }


def bartlett_lag(n: int) -> int:
    """``floor(4 (n/100)^(2/9))``, the lag of ``scoring.py:98``."""
    return min(int(math.floor(4.0 * (n / 100.0) ** (2.0 / 9.0))), n - 1)


def delta_method_hac(agent_returns, benchmark, *, lag: int) -> dict:
    """Delta-method z-test with a Bartlett HAC covariance (section 7.2).

    This is the form of Ledoit and Wolf's (2008) section 3.1 asymptotic test,
    one-sided, without prewhitening or their ``T/(T - 4)`` factor.
    """
    a = _series(agent_returns, "agent returns")
    b = _series(benchmark, "benchmark returns")
    if a.size != b.size:
        raise ValueError("agent and benchmark returns must have the same length")
    lag = int(lag)
    if lag < 0:
        raise ValueError("lag must be non-negative")
    T = a.size
    y = np.column_stack((a, b, a * a, b * b))
    delta_m, grad = _cbb_moments(y)
    d = y - y.mean(axis=0)
    psi_hat = d.T @ d / T
    for k in range(1, min(lag, T - 1) + 1):
        gamma = d[k:].T @ d[:-k] / T
        weight = 1.0 - k / (lag + 1.0)
        psi_hat += weight * (gamma + gamma.T)
    variance = float(grad @ psi_hat @ grad) / T
    se = math.sqrt(variance) if variance > 0 else float("nan")
    z = delta_m / se if math.isfinite(se) else float("nan")
    p = normal_cdf(-z) if math.isfinite(z) else float("nan")
    return {
        "lag": lag,
        "T": T,
        "delta_m": float(delta_m),
        "se": float(se),
        "z": float(z),
        "p": float(p),
    }


def _hac_cell(series: np.ndarray, benchmark: np.ndarray) -> dict:
    T = series.size
    lags = {
        "floor_4(n/100)^(2/9)": bartlett_lag(T),
        "floor_1.3 sqrt(n)": int(math.floor(1.3 * math.sqrt(T))),
    }
    out = {"delta_m": None, "lags": {}}
    for name, lag in lags.items():
        result = delta_method_hac(series, benchmark, lag=lag)
        out["delta_m"] = _clean_float(result["delta_m"])
        out["lags"][name] = {
            "L": int(result["lag"]),
            "se": _clean_float(result["se"]),
            "z": _clean_float(result["z"]),
            "p": _clean_float(result["p"]),
        }
    return out


def _jobson_korkie_cell(series: np.ndarray, benchmark: np.ndarray) -> dict:
    result = jobson_korkie(series, benchmark)
    return {
        key: (_clean_int(value) if key == "T" else _clean_float(value))
        for key, value in result.items()
    }


def _per_run(prepared: Mapping, *, boot: int) -> dict:
    setups, _ = _family_cells(prepared)
    out: dict[str, dict] = {}
    total = drl_total = lstm_total = 0
    primary_hits = 0
    r0_hits = 0
    smallest_primary = None
    smallest_r0 = None
    for setup in setups:
        out[setup] = {}
        block = prepared[setup]
        for agent in sorted(block["agents"]):
            runs = []
            is_lstm = _is_lstm(agent)
            for run_index, series in enumerate(block["agents"][agent]):
                result = studentised_cbb(
                    series, block["benchmark"], n_boot=boot, seed=0
                )
                r0 = r0_bootstrap(
                    series, block["benchmark"], block=8, n_boot=boot, seed=0
                )
                p_primary = _clean_float(result.get("p"))
                p_r0 = _clean_float(r0.get("p"))
                entry = {
                    "run": run_index,
                    "block": _clean_int(result.get("block")),
                    "delta": _clean_float(result.get("delta")),
                    "p_primary": p_primary,
                    "p_r0_block8": p_r0,
                }
                runs.append(entry)
                total += 1
                if is_lstm:
                    lstm_total += 1
                else:
                    drl_total += 1
                if _below(p_primary):
                    primary_hits += 1
                if _below(p_r0):
                    r0_hits += 1
                if p_primary is not None and (
                    smallest_primary is None or p_primary < smallest_primary["p"]
                ):
                    smallest_primary = {
                        "p": p_primary,
                        "setup": setup,
                        "agent": agent,
                        "run": run_index,
                        "series": "LSTM" if is_lstm else "DRL",
                    }
                if p_r0 is not None and (smallest_r0 is None or p_r0 < smallest_r0["p"]):
                    smallest_r0 = {
                        "p": p_r0,
                        "setup": setup,
                        "agent": agent,
                        "run": run_index,
                        "series": "LSTM" if is_lstm else "DRL",
                    }
            out[setup][agent] = {
                "family": not is_lstm,
                "runs": runs,
            }
    return {
        "n_runs": int(total),
        "n_drl": int(drl_total),
        "n_lstm": int(lstm_total),
        "counts": {
            "primary_p_below_0.05": int(primary_hits),
            "r0_block8_p_below_0.05": int(r0_hits),
        },
        "smallest_primary_p": smallest_primary,
        "smallest_r0_p": smallest_r0,
        "by_setup": out,
    }


def _autocorrelation(prepared: Mapping) -> dict:
    setups, _ = _family_cells(prepared)
    out: dict[str, dict] = {}
    for setup in setups:
        block = prepared[setup]
        out[setup] = {}
        for agent in sorted(block["agents"]):
            series = block["agents"][agent].mean(axis=0)
            out[setup][agent] = autocorrelation_lo(series, ppy=252, max_lag=5)
        out[setup][ONE_OVER_N] = autocorrelation_lo(
            block["benchmark"], ppy=252, max_lag=5
        )
    return out


def _secondary(
    prepared: Mapping,
    primary: Mapping,
    *,
    boot: int,
    seeds: Sequence[int],
) -> dict:
    setups, _ = _family_cells(prepared)
    setup_meta = {}
    for setup in setups:
        benchmark = prepared[setup]["benchmark"]
        setup_meta[setup] = {
            "T": int(benchmark.size),
            "one_over_n_sharpe": _clean_float(_sharpe_annual(benchmark)),
        }
    return {
        "block_grid": _block_grid(prepared, boot=boot),
        "r0_test": _r0_test(prepared, primary, boot=boot, seeds=seeds),
        "seed_mean": {
            setup: {
                agent: _seed_mean_test(
                    prepared[setup]["agents"][agent],
                    prepared[setup]["benchmark"],
                    boot=boot,
                )
                for agent in sorted(prepared[setup]["agents"])
                if not _is_lstm(agent)
            }
            for setup in setups
        },
        "hac": {
            setup: {
                agent: _hac_cell(
                    prepared[setup]["agents"][agent].mean(axis=0),
                    prepared[setup]["benchmark"],
                )
                for agent in sorted(prepared[setup]["agents"])
            }
            for setup in setups
        },
        "jobson_korkie": {
            setup: {
                agent: _jobson_korkie_cell(
                    prepared[setup]["agents"][agent].mean(axis=0),
                    prepared[setup]["benchmark"],
                )
                for agent in sorted(prepared[setup]["agents"])
            }
            for setup in setups
        },
        "per_run": _per_run(prepared, boot=boot),
        "autocorrelation": _autocorrelation(prepared),
        "setup_meta": setup_meta,
    }


# ---------------------------------------------------------------------------
# conditional StepM / SPA_c


def _stepm_spa(
    prepared: Mapping,
    primary: Mapping,
    *,
    boot: int,
    seeds: Sequence[int],
) -> dict:
    setups, cells = _family_cells(prepared)
    p0 = primary[f"seed_{seeds[0]}"]["holm"]["p_unadjusted"]
    p1 = primary[f"seed_{seeds[1]}"]["holm"]["p_unadjusted"]
    triggering = [
        _cell_id(setup, agent)
        for setup, agent in cells
        if _below(p0.get(_cell_id(setup, agent))) or _below(p1.get(_cell_id(setup, agent)))
    ]
    triggered = bool(triggering)
    document = {
        "triggered": triggered,
        "rule": (
            "Run per setup if any of the 15 unadjusted primary p-values is below "
            "0.05 at generator seed 0 or seed 1."
        ),
        "triggering_cells": triggering,
        "boot": int(boot),
        "draw_seed": 0,
    }
    if not triggered:
        document["note"] = (
            "StepM and SPA_c were not run because no unadjusted p is below 0.05; "
            "computed on one set of draws, neither can then reject, because the "
            "bootstrap maximum over agents dominates any one agent's statistic."
        )
        return document

    for setup in setups:
        agents = [agent for agent in sorted(prepared[setup]["agents"]) if not _is_lstm(agent)]
        blocks = [
            primary[f"seed_{seeds[0]}"]["cells"][setup][agent]["block"]
            for agent in agents
        ]
        usable = [int(block) for block in blocks if block is not None]
        if not usable:
            document[setup] = {"error": "no automatic block available"}
            continue
        block_j = _median_half_up(usable)
        series = {agent: prepared[setup]["agents"][agent].mean(axis=0) for agent in agents}
        joint = joint_studentised_cbb(
            series,
            prepared[setup]["benchmark"],
            block=block_j,
            n_boot=boot,
            seed=0,
        )
        labels = list(series)
        t_obs_raw = {agent: float(joint[agent]["t_obs"]) for agent in labels}
        se = np.array([joint[agent]["se"] for agent in labels], dtype=float)
        delta_m = np.array([joint[agent]["delta_m"] for agent in labels], dtype=float)
        t_star = np.vstack([np.asarray(joint[agent]["t_star"], dtype=float) for agent in labels])
        delta_star = np.vstack(
            [np.asarray(joint[agent]["delta_star"], dtype=float) for agent in labels]
        )
        result = stepm_spa(
            t_obs_raw,
            t_star,
            delta_m,
            delta_star,
            se,
            labels,
            n_boot=boot,
            T=prepared[setup]["benchmark"].size,
        )
        document[setup] = {
            "blocks": {agent: _clean_int(block) for agent, block in zip(agents, blocks)},
            "block_j": int(block_j),
            "l_j": int(prepared[setup]["benchmark"].size // block_j),
            "t_obs": {agent: _clean_float(value) for agent, value in t_obs_raw.items()},
            "se": {
                agent: _clean_float(value) for agent, value in zip(labels, se)
            },
            "delta_m": {
                agent: _clean_float(value) for agent, value in zip(labels, delta_m)
            },
            "stepm": result.get("stepm", {}),
            "spa_c": result.get("spa_c", {}),
        }
    return document


# ---------------------------------------------------------------------------
# §7.3 power and track record


def mde_80(se: float, *, tests: int = 1, alpha: float = HOLM_ALPHA) -> float:
    """Minimum detectable effect at 80% power, one-sided ``alpha/tests``."""
    se = float(se)
    if not (math.isfinite(se) and se >= 0):
        raise ValueError("se must be finite and non-negative")
    tests = int(tests)
    if tests < 1:
        raise ValueError("tests must be at least 1")
    return float(
        (NORMAL.inv_cdf(1.0 - alpha / tests) + NORMAL.inv_cdf(0.80)) * se
    )


def power_against_edge(
    edge: float, se: float, *, tests: int = 1, alpha: float = HOLM_ALPHA
) -> float:
    """``Phi(edge/se - z_{1-alpha/tests})`` for a positive edge."""
    edge, se = float(edge), float(se)
    if not (edge > 0 and se > 0):
        return math.nan
    return normal_cdf(edge / se - NORMAL.inv_cdf(1.0 - alpha / int(tests)))


def _power(
    prepared: Mapping,
    primary: Mapping,
    secondary: Mapping,
    *,
    seeds: Sequence[int],
    v1_sharpe: Mapping[str, float],
) -> dict:
    _, cells = _family_cells(prepared)
    m_tests = len(cells)
    z_95 = NORMAL.inv_cdf(0.95)
    z_80 = NORMAL.inv_cdf(0.80)
    z_holm = NORMAL.inv_cdf(1.0 - HOLM_ALPHA / m_tests)
    out: dict[str, dict] = {}
    for setup, agent in cells:
        cell = primary[f"seed_{seeds[0]}"]["cells"][setup][agent]
        se = cell["se_annual"]
        one_over_n = secondary["setup_meta"][setup]["one_over_n_sharpe"]
        v1 = v1_sharpe.get(agent.lower())
        edge = None if (v1 is None or one_over_n is None) else v1 - one_over_n
        r0_blocks = secondary["r0_test"][setup][agent]["blocks"]
        auto_sd = next(
            (entry["draw_sd"] for entry in r0_blocks if entry["kind"] == "automatic"),
            None,
        )
        block8_sd = next(
            (
                entry["draw_sd"]
                for entry in r0_blocks
                if entry["kind"] == "grid" and entry["block"] == 8
            ),
            None,
        )
        power = power_holm = None
        mde = mde_holm = None
        if se is not None and se > 0:
            mde = mde_80(se, tests=1)
            mde_holm = mde_80(se, tests=m_tests)
            if edge is not None and edge > 0:
                power = power_against_edge(edge, se, tests=1)
                power_holm = power_against_edge(edge, se, tests=m_tests)
        out.setdefault(setup, {})[agent] = {
            "se_primary_annual": _clean_float(se),
            "r0_draw_sd_automatic": _clean_float(auto_sd),
            "r0_draw_sd_block8": _clean_float(block8_sd),
            "one_over_n_sharpe": _clean_float(one_over_n),
            "v1_printed_sharpe": _clean_float(v1),
            "implied_edge": _clean_float(edge),
            "mde80": _clean_float(mde),
            "mde80_holm_first_bar": _clean_float(mde_holm),
            "power_against_v1_edge": _clean_float(power),
            "power_holm_first_bar": _clean_float(power_holm),
        }
    return {
        "z_0.95": _clean_float(z_95),
        "z_0.80": _clean_float(z_80),
        "holm_first_bar_z": _clean_float(z_holm),
        "mde80_multiplier": _clean_float(mde_80(1.0, tests=1)),
        "mde80_holm_multiplier": _clean_float(mde_80(1.0, tests=m_tests)),
        "n_tests": int(m_tests),
        "by_cell": out,
    }


def _mintrl_entry(
    sr: float | None,
    skew: float | None,
    kurt: float | None,
    *,
    sr_star: float | None,
) -> dict:
    sessions = _mintrl(sr, skew, kurt, sr_star=sr_star)
    return {
        "sr": _clean_float(sr),
        "skew": _clean_float(skew),
        "kurtosis": _clean_float(kurt),
        "sr_star": _clean_float(sr_star),
        "mintrl_sessions": _clean_float(sessions),
        "mintrl_years": _clean_float(None if sessions is None else sessions / PERIODS_PER_YEAR),
        "defined": sessions is not None,
    }


def _mintrl_analysis(
    prepared: Mapping, *, v1_sharpe: Mapping[str, float]
) -> dict:
    setups, cells = _family_cells(prepared)
    excess_cells = {}
    for setup, agent in cells:
        benchmark = prepared[setup]["benchmark"]
        excess = prepared[setup]["agents"][agent].mean(axis=0) - benchmark
        sr = _sharpe_period(excess)
        skew, kurt = _sample_moments(excess)
        sessions = _mintrl(sr, skew, kurt, sr_star=0.0)
        excess_cells[_cell_id(setup, agent)] = {
            "sr": _clean_float(sr),
            "skew": _clean_float(skew),
            "kurtosis": _clean_float(kurt),
            "mintrl_sessions": _clean_float(sessions),
            "mintrl_years": _clean_float(
                None if sessions is None else sessions / PERIODS_PER_YEAR
            ),
            "defined": sessions is not None,
        }

    one_n_b = None
    if "B" in prepared:
        one_n_b = _sharpe_annual(prepared["B"]["benchmark"])
    thresholds = {
        "zero": 0.0,
        "one_over_n_B": None if one_n_b is None else one_n_b / math.sqrt(PERIODS_PER_YEAR),
        "spy": SPY_SHARPE / math.sqrt(PERIODS_PER_YEAR),
    }
    by_agent_series = {}
    for setup in setups:
        for agent in prepared[setup]["agents"]:
            if _is_lstm(agent):
                continue
            by_agent_series[(agent, setup)] = prepared[setup]["agents"][agent].mean(axis=0)
    v1 = {}
    for agent, printed in v1_sharpe.items():
        sr = printed / math.sqrt(PERIODS_PER_YEAR)
        moments = {"normal": (0.0, 3.0)}
        for setup in setups:
            series = by_agent_series.get((agent, setup))
            if series is not None:
                moments[setup] = _sample_moments(series)
        by_moments = {}
        for label, (skew, kurt) in moments.items():
            by_threshold = {}
            for threshold_name, sr_star in thresholds.items():
                by_threshold[threshold_name] = _mintrl_entry(
                    sr, skew, kurt, sr_star=sr_star
                )
            by_moments[label] = by_threshold
        v1[agent] = {
            "printed_sharpe": printed,
            "sr_per_period": sr,
            "by_moments": by_moments,
        }
    return {
        "excess_cells": excess_cells,
        "v1": v1,
        "thresholds": thresholds,
        "note": (
            "Minimum track record ignores the correlation with the benchmark, "
            "because v1's daily returns are not stored."
        ),
    }


# ---------------------------------------------------------------------------
# public entry point


def time_analysis(
    curves: Mapping,
    *,
    boot: int,
    seeds: Sequence[int] = (0, 1),
    primary_path,
    v1_sharpe: Mapping[str, float] | None = None,
) -> dict:
    """Run the registered §7.2 family and its secondary columns, plus §7.3.

    ``curves`` is ``setup -> {agent: (n_seeds, T), "1/N": (T,), "lstm": ...}``
    of daily simple returns.  The seed-0/seed-1 primary F-1N payload is
    written to ``primary_path`` before any secondary computation.  The return
    value is JSON-compatible and nests every table input under ``primary``,
    ``secondary``, ``stepm_spa``, ``power`` and ``mintrl``.

    ``v1_sharpe`` supplies v1's printed Table 4 Sharpe ratios exactly as
    printed (not notebook precision).  It defaults to the registered printed
    values; a caller with ``v1_cells.json`` should pass that source's values.
    """
    if int(boot) != boot or boot < 1:
        raise ValueError(f"boot must be a positive integer, got {boot!r}")
    boot = int(boot)
    seeds = tuple(int(seed) for seed in seeds)
    if len(seeds) != 2:
        raise ValueError(f"seeds must name exactly two generator seeds, got {seeds!r}")
    if v1_sharpe is None:
        v1_sharpe = V1_PRINTED_SHARPE
    v1_used = {str(agent).lower(): float(value) for agent, value in v1_sharpe.items()}
    if not all(math.isfinite(value) and value > 0 for value in v1_used.values()):
        raise ValueError("v1_sharpe values must be finite and positive")
    prepared = _prepare(curves)

    # Primary first, and on disk before any secondary computation.
    primary = _run_primary(prepared, boot=boot, seeds=seeds)
    _write_json(primary_path, primary)

    secondary = _secondary(prepared, primary, boot=boot, seeds=seeds)
    stepm_spa = _stepm_spa(prepared, primary, boot=boot, seeds=seeds)
    power = _power(prepared, primary, secondary, seeds=seeds, v1_sharpe=v1_used)
    mintrl = _mintrl_analysis(prepared, v1_sharpe=v1_used)

    return _jsonable(
        {
            "schema": "a0-market-v1",
            "registration": "reports/r7-wang-zhang-retest/preregistration.md",
            "family": FAMILY_NAME,
            "boot": boot,
            "seeds": list(seeds),
            "v1_sharpe": v1_used,
            "primary_path_written": True,
            "primary": primary,
            "secondary": secondary,
            "stepm_spa": stepm_spa,
            "power": power,
            "mintrl": mintrl,
        }
    )
