"""A0 statistics (post hoc), for R7's analysis-only re-reading of v1.

Pure numpy and standard-library functions.  Every definition follows
``reports/r7-wang-zhang-retest/preregistration.md`` (sections 6-8), with the
three conventions that matter for reading the code:

* a *level* value is oriented so that larger is better, so a drawdown enters as
  ``-depth`` (``orient`` converts either sign to that form);
* a per-period Sharpe ratio is ``mean / std(ddof=1)`` with risk-free rate zero,
  and an annualised one multiplies it by ``sqrt(252)``;
* PSR, DSR and the minimum track record use the *non-excess* kurtosis
  ``gamma_4`` (3 for a normal), as ``rl/bench/scoring.py`` does.

No function reads a file or fits anything; the module computes from arrays and
mappings supplied by the caller.  The market-noise bootstrap and its columns
live in ``market_a0.py``; this module keeps the seed-level statistics, the
comparative readings, the distribution primitives and the closed forms.
"""

from __future__ import annotations

import math
from collections.abc import Mapping, Sequence
from statistics import NormalDist

import numpy as np

__all__ = [
    "ALPHA",
    "EULER_GAMMA",
    "METRIC_ALIASES",
    "METRICS",
    "PPY",
    "R0_EXPONENT",
    "SEED_AGENTS",
    "SEED_SETUPS",
    "SYMBOL",
    "V1_EXPONENT",
    "alpha_compounded",
    "alpha_compounded_from_linear",
    "alpha_convert",
    "alpha_convert_interval",
    "alpha_daily_from_compounded",
    "alpha_daily_from_linear",
    "alpha_linear",
    "alpha_linear_from_compounded",
    "annual_return_at_exponent",
    "average_ranks",
    "break_even_label",
    "break_even_trials",
    "canonical_metric",
    "common_exponent_reading",
    "comparative_assembly",
    "comparative_claim",
    "confidence_interval",
    "deflated_sharpe_from_moments",
    "expected_max_sharpe",
    "friedman",
    "holm",
    "lab_rule",
    "lab_rule_symbol",
    "leave_one_out_pi",
    "level_reading",
    "min_track_record",
    "orient",
    "paired_t",
    "pi_multiplier",
    "pi_reading",
    "prediction_interval",
    "predictive_p",
    "probabilistic_sharpe_from_moments",
    "psr_from_moments",
    "rank_p",
    "regularized_incomplete_beta",
    "sample_moments",
    "seed_level_assembly",
    "seed_stats",
    "sharpe_variance_floor",
    "t_cdf",
    "t_ppf",
    "t_sf",
    "v1_levels_from_cells",
    "welch_t",
]

PPY = 252
ALPHA = 0.05
EULER_GAMMA = 0.5772156649015329
V1_EXPONENT = 252.0 / 505.0
R0_EXPONENT = 252.0 / 504.0
METRICS = ("annual_return", "sharpe", "max_drawdown")
SEED_SETUPS = {"A": "share-rule", "B": "share-no-rule", "C": "benchmark"}
SEED_AGENTS = ("a2c", "ppo", "ddpg", "td3", "sac")
SYMBOL = {"holds": "\u2705", "partly": "\u25d0", "does-not-hold": "\u2717", "inconclusive": "?"}

#: v1's column names and the internal metric keys.  ``max_drawdown`` is
#: oriented: the value passed to the statistics is ``-depth``.
METRIC_ALIASES = {
    "annual_return": "annual_return",
    "annual return": "annual_return",
    "cagr": "annual_return",
    "sharpe": "sharpe",
    "sharpe ratio": "sharpe",
    "max_drawdown": "max_drawdown",
    "max drawdown": "max_drawdown",
    "mdd": "max_drawdown",
    "-mdd": "max_drawdown",
    "cumulative_return": "cumulative_return",
    "cumulative return": "cumulative_return",
    "alpha": "alpha",
    "beta": "beta",
}

_NORMAL = NormalDist()
#: R0's rounded two-sided 97.5% Student-t quantiles, by degrees of freedom.
#: The lab-rule symbol reproduces ``analyze.py`` with this table, not the
#: exact quantiles used for the registered intervals.
_T975_R0 = {
    1: 12.706,
    2: 4.303,
    3: 3.182,
    4: 2.776,
    5: 2.571,
    6: 2.447,
    7: 2.365,
    8: 2.306,
    9: 2.262,
    10: 2.228,
}


def canonical_metric(name: str) -> str:
    """Internal metric key for a v1 table column or a descriptive name."""
    key = str(name).strip().lower()
    try:
        return METRIC_ALIASES[key]
    except KeyError:
        raise ValueError(f"unknown metric name {name!r}") from None


def _series(x, name: str, *, minimum: int = 2) -> np.ndarray:
    a = np.asarray(x, dtype=float)
    if a.ndim != 1:
        raise ValueError(f"{name} must be one-dimensional, got shape {a.shape}")
    if a.size < minimum:
        raise ValueError(f"{name} needs at least {minimum} observations, got {a.size}")
    if not np.isfinite(a).all():
        raise ValueError(f"{name} contains NaN or infinite values")
    return a


def _has_variance(std, mean):
    """``rl.trade.metrics.has_variance``: std above float-rounding residue."""
    return std > 1e-12 * np.maximum(1.0, np.abs(mean))


# --------------------------------------------------------------------------
# Distribution functions: normal, exact Student t, regularised incomplete beta
# --------------------------------------------------------------------------


def normal_cdf(x: float) -> float:
    return float(_NORMAL.cdf(float(x)))


def normal_ppf(q: float) -> float:
    q = float(q)
    if not 0.0 < q < 1.0:
        raise ValueError(f"q must lie in (0, 1), got {q!r}")
    return float(_NORMAL.inv_cdf(q))


def _betacf(a: float, b: float, x: float) -> float:
    """Continued fraction for the incomplete beta, modified Lentz."""
    tiny = 1e-300
    eps = 3e-16
    qab, qap, qam = a + b, a + 1.0, a - 1.0
    c = 1.0
    d = 1.0 - qab * x / qap
    if abs(d) < tiny:
        d = tiny
    d = 1.0 / d
    h = d
    for m in range(1, 500):
        m2 = 2 * m
        aa = m * (b - m) * x / ((qam + m2) * (a + m2))
        d = 1.0 + aa * d
        if abs(d) < tiny:
            d = tiny
        c = 1.0 + aa / c
        if abs(c) < tiny:
            c = tiny
        d = 1.0 / d
        h *= d * c
        aa = -(a + m) * (qab + m) * x / ((a + m2) * (qap + m2))
        d = 1.0 + aa * d
        if abs(d) < tiny:
            d = tiny
        c = 1.0 + aa / c
        if abs(c) < tiny:
            c = tiny
        d = 1.0 / d
        delta = d * c
        h *= delta
        if abs(delta - 1.0) < eps:
            return h
    raise ArithmeticError("incomplete beta continued fraction did not converge")


def regularized_incomplete_beta(a: float, b: float, x: float) -> float:
    """``I_x(a, b)`` for positive a, b and x in [0, 1]."""
    a, b = float(a), float(b)
    x = float(x)
    if not (a > 0 and b > 0):
        raise ValueError("a and b must be positive")
    if x <= 0.0:
        return 0.0
    if x >= 1.0:
        return 1.0
    log_bt = (
        math.lgamma(a + b)
        - math.lgamma(a)
        - math.lgamma(b)
        + a * math.log(x)
        + b * math.log1p(-x)
    )
    bt = math.exp(log_bt)
    if x < (a + 1.0) / (a + b + 2.0):
        return bt * _betacf(a, b, x) / a
    return 1.0 - bt * _betacf(b, a, 1.0 - x) / b


def t_cdf(t: float, df: float) -> float:
    """Student-t CDF with real degrees of freedom (regularised beta)."""
    df = float(df)
    if not df > 0:
        raise ValueError(f"df must be positive, got {df!r}")
    t = float(t)
    if math.isnan(t):
        return float("nan")
    if t == math.inf:
        return 1.0
    if t == -math.inf:
        return 0.0
    tail = 0.5 * regularized_incomplete_beta(df / 2.0, 0.5, df / (df + t * t))
    return 1.0 - tail if t >= 0.0 else tail


def t_sf(t: float, df: float) -> float:
    """Upper tail ``P(T_df >= t)``, computed directly to avoid cancellation."""
    df = float(df)
    if not df > 0:
        raise ValueError(f"df must be positive, got {df!r}")
    t = float(t)
    if math.isnan(t):
        return float("nan")
    if t == math.inf:
        return 0.0
    if t == -math.inf:
        return 1.0
    tail = 0.5 * regularized_incomplete_beta(df / 2.0, 0.5, df / (df + t * t))
    return tail if t >= 0.0 else 1.0 - tail


def t_ppf(q: float, df: float) -> float:
    """Exact Student-t quantile by bisection on :func:`t_cdf`."""
    q = float(q)
    df = float(df)
    if not 0.0 < q < 1.0:
        raise ValueError(f"q must lie in (0, 1), got {q!r}")
    if not df > 0:
        raise ValueError(f"df must be positive, got {df!r}")
    if q == 0.5:
        return 0.0
    lo, hi = -1.0, 1.0
    while t_cdf(lo, df) > q:
        lo *= 2.0
    while t_cdf(hi, df) < q:
        hi *= 2.0
    for _ in range(200):
        mid = 0.5 * (lo + hi)
        if mid == lo or mid == hi:
            break
        if t_cdf(mid, df) < q:
            lo = mid
        else:
            hi = mid
    return 0.5 * (lo + hi)


# --------------------------------------------------------------------------
# Multiplicity and ranks
# --------------------------------------------------------------------------


def holm(pvalues):
    """Holm (1979) adjusted p-values, the max-prefix form.

    Accepts a mapping (returns a dict with the same keys) or a sequence
    (returns a numpy array in the input order).  The adjustment is valid under
    any dependence; the registered family-wise level is 0.05, applied by the
    caller.
    """
    if isinstance(pvalues, Mapping):
        keys = list(pvalues)
        p = np.array([float(pvalues[k]) for k in keys], dtype=float)
        mapping = True
    else:
        keys = None
        p = np.asarray(pvalues, dtype=float)
        mapping = False
    if p.ndim != 1:
        raise ValueError("p-values must be one-dimensional")
    if p.size == 0:
        return {} if mapping else p.copy()
    if not np.isfinite(p).all() or (p < 0).any() or (p > 1).any():
        raise ValueError("p-values must be finite and lie in [0, 1]")
    m = p.size
    order = np.argsort(p, kind="stable")
    adjusted = np.empty(m)
    running = 0.0
    for i, k in enumerate(order):
        running = max(running, (m - i) * float(p[k]))
        adjusted[k] = min(1.0, running)
    return dict(zip(keys, adjusted.tolist())) if mapping else adjusted


def average_ranks(row) -> np.ndarray:
    """Ranks 1..n with ties replaced by their average (midrank)."""
    x = np.asarray(row, dtype=float)
    n = x.size
    order = np.argsort(x, kind="stable")
    ranks = np.empty(n)
    i = 0
    while i < n:
        j = i
        while j + 1 < n and x[order[j + 1]] == x[order[i]]:
            j += 1
        ranks[order[i : j + 1]] = 0.5 * (i + 1 + j + 1)
        i = j + 1
    return ranks


def friedman(values) -> dict:
    """Friedman test with agents as blocks and seeds as treatments.

    ``values`` has shape ``(blocks, treatments)``.  The registered family is
    five agents and five seeds, so the p-value is the chi-square survival at
    4 df, ``exp(-x/2) (1 + x/2)``.  Ranks are taken within each block, with
    average ranks on ties.
    """
    x = np.asarray(values, dtype=float)
    if x.ndim != 2:
        raise ValueError(f"values must be two-dimensional, got shape {x.shape}")
    b, k = x.shape
    if k != 5:
        raise ValueError(f"the registered Friedman test has 5 treatments, got {k}")
    ranks = np.vstack([average_ranks(row) for row in x])
    rank_sums = ranks.sum(axis=0)
    chi2 = 12.0 / (b * k * (k + 1.0)) * float(np.dot(rank_sums, rank_sums)) - 3.0 * b * (k + 1.0)
    p = math.exp(-chi2 / 2.0) * (1.0 + chi2 / 2.0)
    return {
        "chi2": float(chi2),
        "df": k - 1,
        "p": float(p),
        "ranks": ranks.tolist(),
        "rank_sums": rank_sums.tolist(),
        "ties": bool(any(len(set(row.tolist())) < k for row in x)),
    }


# --------------------------------------------------------------------------
# Section 7.1: seed-level statistics
# --------------------------------------------------------------------------


def orient(metric: str, value):
    """Orient a level value so that larger is better.

    ``max_drawdown`` enters as ``-abs(depth)``; the other metrics are returned
    unchanged.  A scalar yields a float, an array an array.
    """
    key = canonical_metric(metric)
    if key == "max_drawdown":
        arr = -np.abs(np.asarray(value, dtype=float))
        return float(arr) if np.isscalar(value) else arr
    if key in ("annual_return", "sharpe"):
        return value
    return value


def pi_multiplier(n: int, *, level: float = 0.95) -> float:
    """``t_{1-alpha/2,n-1} sqrt(1 + 1/n)``, the single-run PI in sd units."""
    n = int(n)
    if n < 2:
        raise ValueError("a prediction interval needs at least two values")
    return float(t_ppf(1.0 - (1.0 - level) / 2.0, n - 1) * math.sqrt(1.0 + 1.0 / n))


def prediction_interval(values, *, level: float = 0.95) -> tuple[float, float]:
    x = _series(values, "values")
    mean = float(x.mean())
    half = pi_multiplier(x.size, level=level) * float(x.std(ddof=1))
    return mean - half, mean + half


def confidence_interval(values, *, level: float = 0.95) -> tuple[float, float]:
    x = _series(values, "values")
    mean = float(x.mean())
    half = float(t_ppf(1.0 - (1.0 - level) / 2.0, x.size - 1) * x.std(ddof=1) / math.sqrt(x.size))
    return mean - half, mean + half


def pi_reading(values, claimed) -> str:
    """``"above"``, ``"inside"`` or ``"below"`` the 95% single-run PI."""
    lo, hi = prediction_interval(values)
    claimed = float(claimed)
    if claimed > hi:
        return "above"
    if claimed < lo:
        return "below"
    return "inside"


def rank_p(values, claimed) -> dict:
    """``k`` seeds at or above the claimed value; rank p ``(k + 1)/(n + 1)``."""
    x = _series(values, "values")
    claimed = float(claimed)
    k = int(np.count_nonzero(x >= claimed))
    return {"k": k, "n": int(x.size), "p": (k + 1.0) / (x.size + 1.0)}


def predictive_p(values, claimed) -> dict:
    """One-sided predictive tail probabilities for one future run.

    ``t = (claimed - mean) / (sd sqrt(1 + 1/n))``.  ``upper`` is
    ``P(T_{n-1} >= t)``, the favourable side when larger is better; ``lower``
    is its mirror.
    """
    x = _series(values, "values")
    claimed = float(claimed)
    mean = float(x.mean())
    sd = float(x.std(ddof=1))
    if sd == 0.0:
        if claimed > mean:
            upper, lower = 0.0, 1.0
        elif claimed < mean:
            upper, lower = 1.0, 0.0
        else:
            upper = lower = 0.5
        return {"t": math.nan, "upper": upper, "lower": lower}
    t = (claimed - mean) / (sd * math.sqrt(1.0 + 1.0 / x.size))
    return {"t": float(t), "upper": float(t_sf(t, x.size - 1)), "lower": float(t_cdf(t, x.size - 1))}


def _log_scale_pi(x: np.ndarray, claimed: float):
    if (1.0 + x <= 0).any() or 1.0 + claimed <= 0:
        return None
    y = np.log1p(x)
    mean = float(y.mean())
    half = pi_multiplier(x.size) * float(y.std(ddof=1))
    return {
        "space": "ln(1 + value)",
        "mean": mean,
        "sd": float(y.std(ddof=1)),
        "pi95": [math.exp(mean - half) - 1.0, math.exp(mean + half) - 1.0],
        "claimed": claimed,
        "half_width": math.exp(mean + half) - math.exp(mean),
    }


def r0_seed_stats(values) -> dict:
    """``analyze.py``'s seed statistics, with its rounded t table."""
    x = _series(values, "values")
    n = x.size
    mean = float(x.mean())
    sd = float(x.std(ddof=1))
    if n - 1 not in _T975_R0:
        raise ValueError(f"R0's t table has no df {n - 1}")
    half = _T975_R0[n - 1] * sd / math.sqrt(n)
    return {
        "n": n,
        "values": x.tolist(),
        "mean": mean,
        "sd": sd,
        "ci95": [mean - half, mean + half],
        "min": float(x.min()),
        "max": float(x.max()),
        "median": float(np.median(x)),
    }


def lab_rule(claimed, stats: Mapping, *, p=None, comparable: bool = True) -> str:
    """The word form of ``analyze.py:234-243`` (``judge``).

    ``stats`` is :func:`r0_seed_stats` (or a dict with ``mean``, ``max`` and
    ``ci95``); ``p`` is R0's own ``p_value`` for that agent and setup.
    """
    if not comparable:
        return "inconclusive"
    claimed = float(claimed)
    mean = float(stats["mean"])
    maximum = float(stats["max"])
    if (claimed > 0 and mean <= 0) or maximum < claimed:
        return "does-not-hold"
    lo, hi = stats["ci95"]
    inside = lo <= claimed <= hi
    if inside and p is not None and float(p) < ALPHA:
        return "holds"
    return "partly"


def lab_rule_symbol(claimed, stats: Mapping, *, p=None, comparable: bool = True) -> str:
    """The symbol form of :func:`lab_rule`."""
    return SYMBOL[lab_rule(claimed, stats, p=p, comparable=comparable)]


def leave_one_out_pi(values, claimed) -> list[dict]:
    """PI reading for each leave-one-out sample (n - 1)."""
    x = _series(values, "values")
    out = []
    for drop in range(x.size):
        kept = np.delete(x, drop)
        out.append({"dropped": drop, "reading": pi_reading(kept, claimed)})
    return out


def leave_one_out_lab(values, claimed, *, p=None) -> list[dict]:
    """Lab-rule symbol for each leave-one-out sample."""
    x = _series(values, "values")
    out = []
    for drop in range(x.size):
        stats = r0_seed_stats(np.delete(x, drop))
        out.append({"dropped": drop, "symbol": lab_rule_symbol(claimed, stats, p=p)})
    return out


def seed_stats(
    values,
    *,
    claimed=None,
    metric: str | None = None,
    r0_p=None,
    comparable: bool = True,
) -> dict:
    """Section 7.1 statistics for one agent, setup and metric.

    Values must already be oriented (larger better); if ``metric`` is given
    they are oriented here, so raw v1 drawdown depths are also accepted.
    ``claimed`` is v1's value in the same orientation.
    """
    x = _series(values, "values")
    if metric is not None:
        key = canonical_metric(metric)
        x = np.asarray(orient(key, x), dtype=float)
    else:
        key = None
    n = x.size
    mean = float(x.mean())
    sd = float(x.std(ddof=1))
    half = pi_multiplier(n) * sd
    ci_lo, ci_hi = confidence_interval(x)
    out = {
        "n": n,
        "values": x.tolist(),
        "mean": mean,
        "sd": sd,
        "median": float(np.median(x)),
        "min": float(x.min()),
        "max": float(x.max()),
        "ci95": [ci_lo, ci_hi],
        "pi95": [mean - half, mean + half],
        "pi_half_width": half,
        "pi_multiplier": half / sd if sd > 0 else None,
    }
    if claimed is not None:
        claimed = float(orient(key, claimed)) if key is not None else float(claimed)
        out["claimed"] = claimed
        out["reading"] = pi_reading(x, claimed)
        out["rank"] = rank_p(x, claimed)
        pp = predictive_p(x, claimed)
        out["predictive"] = pp
        out["predictive_p_upper"] = pp["upper"]
        out["predictive_p_lower"] = pp["lower"]
        out["log_scale_pi"] = _log_scale_pi(x, claimed) if key in ("annual_return", "max_drawdown") else None
        out["leave_one_out"] = leave_one_out_pi(x, claimed)
        r0_stats = r0_seed_stats(x)
        out["lab_rule"] = {
            "word": lab_rule(claimed, r0_stats, p=r0_p, comparable=comparable),
            "symbol": lab_rule_symbol(claimed, r0_stats, p=r0_p, comparable=comparable),
            "ci95_r0": r0_stats["ci95"],
            "leave_one_out": leave_one_out_lab(x, claimed, p=r0_p),
        }
    return out


# --------------------------------------------------------------------------
# Section 7.7 and 8.2: Welch, paired t, comparative readings
# --------------------------------------------------------------------------


def welch_t(x, y) -> dict:
    """Welch t for ``mean(x) > mean(y)`` with Welch-Satterthwaite df."""
    a = _series(x, "x")
    b = _series(y, "y")
    na, nb = a.size, b.size
    ma, mb = float(a.mean()), float(b.mean())
    va, vb = float(a.var(ddof=1)), float(b.var(ddof=1))
    se2 = va / na + vb / nb
    if se2 <= 0.0:
        t = math.inf if ma > mb else (-math.inf if ma < mb else 0.0)
        p1 = 0.0 if ma > mb else (1.0 if ma < mb else 0.5)
        return {"t": t, "df": math.nan, "p_one_sided": p1, "p_two_sided": 1.0 if ma == mb else 0.0,
                "mean_x": ma, "mean_y": mb, "sd_x": math.sqrt(va), "sd_y": math.sqrt(vb)}
    t = (ma - mb) / math.sqrt(se2)
    df = se2 * se2 / ((va / na) ** 2 / (na - 1) + (vb / nb) ** 2 / (nb - 1))
    return {
        "t": float(t),
        "df": float(df),
        "p_one_sided": float(t_sf(t, df)),
        "p_two_sided": float(2.0 * t_sf(abs(t), df)),
        "mean_x": ma,
        "mean_y": mb,
        "sd_x": math.sqrt(va),
        "sd_y": math.sqrt(vb),
    }


def paired_t(differences) -> dict:
    """One-sample t on paired differences, ``H1: mean(diff) > 0``."""
    d = _series(differences, "differences")
    n = d.size
    mean = float(d.mean())
    sd = float(d.std(ddof=1))
    if sd == 0.0:
        t = math.inf if mean > 0 else (-math.inf if mean < 0 else 0.0)
        p1 = 0.0 if mean > 0 else (1.0 if mean < 0 else 0.5)
        return {"t": t, "df": n - 1, "p_one_sided": p1, "p_two_sided": 1.0 if mean == 0 else 0.0,
                "mean": mean, "sd": sd}
    t = mean / (sd / math.sqrt(n))
    return {
        "t": float(t),
        "df": n - 1,
        "p_one_sided": float(t_sf(t, n - 1)),
        "p_two_sided": float(2.0 * t_sf(abs(t), n - 1)),
        "mean": mean,
        "sd": sd,
    }


def _comparison_symbol(holds: bool, p_one: float, p_two: float) -> str:
    if not holds and p_two < ALPHA:
        return SYMBOL["does-not-hold"]
    if holds and p_one < ALPHA:
        return SYMBOL["holds"]
    if not holds:
        return SYMBOL["inconclusive"]
    return SYMBOL["partly"]


def comparative_claim(comparisons: Mapping, *, paired: bool = False) -> dict:
    """Section 8.2 reading for one claim x metric x setup family.

    ``comparisons`` maps a label to ``(claimed_values, other_values)``; every
    value is oriented so that larger is better.  Each ordered test is
    ``H1: claimed mean > other mean``.  Holm runs within the family over the
    two-sided p for a reversal and the one-sided p for the claimed direction.
    The per-comparison symbol uses the unadjusted p, as section 7.7 prints for
    "better balance".
    """
    labels = list(comparisons)
    if not labels:
        raise ValueError("a comparative claim needs at least one comparison")
    rows = []
    for label in labels:
        x, y = comparisons[label]
        a = _series(x, f"{label} claimed")
        b = _series(y, f"{label} other")
        if paired:
            result = paired_t(a - b)
            mean_x, mean_y, sd_x, sd_y = float(a.mean()), float(b.mean()), float(a.std(ddof=1)), float(b.std(ddof=1))
            result.update({"mean_x": mean_x, "mean_y": mean_y, "sd_x": sd_x, "sd_y": sd_y})
        else:
            result = welch_t(a, b)
        result["holds"] = result["mean_x"] > result["mean_y"]
        rows.append(result)
    p_one = holm([r["p_one_sided"] for r in rows])
    p_two = holm([r["p_two_sided"] for r in rows])
    for r, q1, q2 in zip(rows, p_one, p_two):
        r["p_one_sided_holm"] = float(q1)
        r["p_two_sided_holm"] = float(q2)
        r["symbol"] = _comparison_symbol(r["holds"], r["p_one_sided"], r["p_two_sided"])
    significant_reversal = any(
        (not r["holds"]) and r["p_two_sided_holm"] < ALPHA for r in rows
    )
    all_hold = all(r["holds"] for r in rows)
    if significant_reversal:
        symbol = SYMBOL["does-not-hold"]
    elif all_hold and all(r["p_one_sided_holm"] < ALPHA for r in rows):
        symbol = SYMBOL["holds"]
    elif not all_hold:
        symbol = SYMBOL["inconclusive"]
    else:
        symbol = SYMBOL["partly"]
    return {
        "symbol": symbol,
        "paired": bool(paired),
        "comparisons": {
            label: {
                "t": r["t"],
                "df": r["df"],
                "mean_claimed": r["mean_x"],
                "mean_other": r["mean_y"],
                "sd_claimed": r["sd_x"],
                "sd_other": r["sd_y"],
                "holds": r["holds"],
                "p_one_sided": r["p_one_sided"],
                "p_two_sided": r["p_two_sided"],
                "p_one_sided_holm": r["p_one_sided_holm"],
                "p_two_sided_holm": r["p_two_sided_holm"],
                "symbol": r["symbol"],
            }
            for label, r in zip(labels, rows)
        },
    }


def level_reading(
    values,
    claimed,
    *,
    metric: str,
    edge_holm=None,
    seed_mean_interval_above=None,
    r0_p=None,
    comparable: bool = True,
) -> dict:
    """Section 8.1 reading for one level cell.

    ``edge_holm`` is the same agent's F-1N Holm-adjusted p in that setup;
    ``seed_mean_interval_above`` says whether the same agent's seed-mean
    Delta-Sharpe 95% interval lies above zero.  The check order is the
    registered one: the \"above\" symbol, then the edge symbol, then the
    partial reading.
    """
    stats = seed_stats(values, claimed=claimed, metric=metric, r0_p=r0_p, comparable=comparable)
    reading = stats["reading"]
    above_all = stats["claimed"] > stats["max"]
    p_upper = stats["predictive_p_upper"]
    if p_upper < 0.025 and above_all:
        symbol = SYMBOL["does-not-hold"]
    elif (
        reading == "inside"
        and edge_holm is not None
        and float(edge_holm) < ALPHA
        and seed_mean_interval_above is True
    ):
        symbol = SYMBOL["holds"]
    else:
        symbol = SYMBOL["partly"]
    label = {"inside": "consistent", "below": "below", "above": "above"}[reading]
    return {
        "metric": canonical_metric(metric),
        "symbol": symbol,
        "reading": reading,
        "label": label,
        "above_all_seeds": bool(above_all),
        "edge_holm": None if edge_holm is None else float(edge_holm),
        "seed_mean_interval_above": None if seed_mean_interval_above is None else bool(seed_mean_interval_above),
        "stats": stats,
    }


# --------------------------------------------------------------------------
# Section 6: annualisation by an explicit exponent
# --------------------------------------------------------------------------


def annual_return_at_exponent(cumulative_return: float, exponent: float = R0_EXPONENT) -> float:
    """``(1 + cumulative)^exponent - 1`` (252/505 for v1, 252/504 for R0 A/B)."""
    return float((1.0 + float(cumulative_return)) ** float(exponent) - 1.0)


def common_exponent_reading(
    values,
    v1_cumulative_return: float,
    *,
    exponent: float = R0_EXPONENT,
) -> dict:
    """Re-annualise v1's printed cumulative return at R0's exponent and read it.

    The PI reading uses R0's per-seed annual returns as supplied.  Section 8.1
    prints this beside the annual-return cells in A and B.
    """
    claimed = annual_return_at_exponent(v1_cumulative_return, exponent)
    lo, hi = prediction_interval(values)
    return {
        "exponent": float(exponent),
        "claimed": claimed,
        "pi95": [lo, hi],
        "reading": pi_reading(values, claimed),
    }


# --------------------------------------------------------------------------
# Section 7.3: minimum track record
# --------------------------------------------------------------------------


def min_track_record(
    sr: float,
    sr_star: float = 0.0,
    *,
    skew: float = 0.0,
    kurt: float = 3.0,
    z: float | None = None,
) -> dict:
    """Bailey-Lopez de Prado minimum track record length (section 7.3).

    ``sr`` and ``sr_star`` are per-period Sharpe ratios; ``kurt`` is the
    non-excess kurtosis.  The result is in sessions and years (sessions/252),
    and undefined when ``sr <= sr_star``.
    """
    sr = float(sr)
    sr_star = float(sr_star)
    z_value = normal_ppf(0.95) if z is None else float(z)
    denominator = 1.0 - float(skew) * sr + (float(kurt) - 1.0) / 4.0 * sr * sr
    if sr <= sr_star or not denominator > 0:
        return {"sessions": None, "years": None, "defined": False, "denominator": float(denominator)}
    sessions = 1.0 + denominator * (z_value / (sr - sr_star)) ** 2
    return {
        "sessions": float(sessions),
        "years": float(sessions / PPY),
        "defined": True,
        "denominator": float(denominator),
    }


# --------------------------------------------------------------------------
# Section 7.4: PSR and DSR from moments
# --------------------------------------------------------------------------


def sample_moments(returns) -> dict:
    """Sample moments in the conventions of ``scoring.probabilistic_sharpe``."""
    r = _series(returns, "returns")
    mean = float(r.mean())
    sd = float(r.std(ddof=1))
    sr = mean / sd if _has_variance(sd, mean) else math.nan
    if _has_variance(sd, mean):
        # scoring.probabilistic_sharpe standardises with the ddof-0 sd.
        z = (r - mean) / float(r.std())
        skew = float(np.mean(z ** 3))
        kurt = float(np.mean(z ** 4))
    else:
        skew = kurt = math.nan
    return {
        "n": int(r.size),
        "mean": mean,
        "sd": sd,
        "sharpe": float(sr),
        "skew": skew,
        "kurtosis": kurt,
    }


def probabilistic_sharpe_from_moments(
    sr: float,
    n_obs: int,
    skew: float,
    kurt: float,
    sr_star: float = 0.0,
) -> float:
    """PSR from a per-period Sharpe and the sample moments."""
    sr = float(sr)
    n_obs = float(n_obs)
    if n_obs < 2:
        raise ValueError("n_obs must be at least 2")
    denominator = 1.0 - float(skew) * sr + (float(kurt) - 1.0) / 4.0 * sr ** 2
    if not denominator > 0:
        return math.nan
    statistic = (sr - float(sr_star)) * math.sqrt(n_obs - 1.0) / math.sqrt(denominator)
    return float(normal_cdf(statistic))


psr_from_moments = probabilistic_sharpe_from_moments


def expected_max_sharpe(trials: int, sharpe_variance: float) -> float:
    """Expected maximum Sharpe of ``trials`` skill-less strategies."""
    n_trials = int(trials)
    if n_trials != trials or n_trials < 1:
        raise ValueError(f"trials must be a positive integer, got {trials!r}")
    variance = float(sharpe_variance)
    if not (math.isfinite(variance) and variance >= 0):
        raise ValueError("sharpe_variance must be finite and non-negative")
    if n_trials == 1:
        return 0.0
    return float(
        math.sqrt(variance)
        * (
            (1.0 - EULER_GAMMA) * normal_ppf(1.0 - 1.0 / n_trials)
            + EULER_GAMMA * normal_ppf(1.0 - 1.0 / (n_trials * math.e))
        )
    )


def deflated_sharpe_from_moments(
    sr: float,
    n_obs: int,
    skew: float,
    kurt: float,
    trials: int,
    sharpe_variance: float,
) -> float:
    """DSR from moments: PSR against the expected maximum of ``trials``."""
    sr0 = expected_max_sharpe(trials, sharpe_variance)
    return probabilistic_sharpe_from_moments(sr, n_obs, skew, kurt, sr_star=sr0)


def sharpe_variance_floor(variance: float, n_obs: int) -> float:
    """The board's ``max(V, 1/T)`` (``rl/bench/leaderboard.py:242``)."""
    return float(max(float(variance), 1.0 / int(n_obs)))


def break_even_trials(
    sr: float,
    n_obs: int,
    skew: float,
    kurt: float,
    sharpe_variance: float,
    *,
    threshold: float = 0.95,
    limit: int = 1000,
) -> int | None:
    """Smallest integer N in 1..limit with DSR < threshold, else None."""
    for trials in range(1, int(limit) + 1):
        if deflated_sharpe_from_moments(sr, n_obs, skew, kurt, trials, sharpe_variance) < threshold:
            return trials
    return None


def break_even_label(trials: int | None) -> str:
    return f">{1000:,}" if trials is None else str(int(trials))


# --------------------------------------------------------------------------
# Section 7.5: alpha conversions
# --------------------------------------------------------------------------


def alpha_linear(alpha_daily: float) -> float:
    """Linear annualised alpha: ``252 * alpha_daily``."""
    return float(PPY * float(alpha_daily))


def alpha_compounded(alpha_daily: float) -> float:
    """Compounded annualised alpha: ``(1 + alpha_daily)^252 - 1``."""
    return float((1.0 + float(alpha_daily)) ** PPY - 1.0)


def alpha_daily_from_linear(alpha_linear_value: float) -> float:
    return float(alpha_linear_value) / PPY


def alpha_daily_from_compounded(alpha_compounded_value: float) -> float:
    return float((1.0 + float(alpha_compounded_value)) ** (1.0 / PPY) - 1.0)


def alpha_linear_from_compounded(alpha_compounded_value: float) -> float:
    """The linear reading of a compounded annual alpha (section 7.5)."""
    return float(PPY * ((1.0 + float(alpha_compounded_value)) ** (1.0 / PPY) - 1.0))


def alpha_compounded_from_linear(alpha_linear_value: float) -> float:
    """The compounded reading of a linear annual alpha."""
    return float((1.0 + float(alpha_linear_value) / PPY) ** PPY - 1.0)


def alpha_convert(value: float, *, from_convention: str, to_convention: str) -> float:
    """Convert an annual alpha between ``"linear"`` and ``"compounded"``."""
    source = str(from_convention).lower()
    target = str(to_convention).lower()
    aliases = {"linear": "linear", "compounded": "compounded", "comp": "compounded"}
    if source not in aliases or target not in aliases:
        raise ValueError("conventions are 'linear' or 'compounded'")
    source, target = aliases[source], aliases[target]
    if source == target:
        return float(value)
    if source == "compounded":
        return alpha_linear_from_compounded(value)
    return alpha_compounded_from_linear(value)


def alpha_convert_interval(
    value: float,
    half_width: float,
    *,
    from_convention: str,
    to_convention: str,
) -> tuple[float, float]:
    """Carry a rounding interval ``[value - h, value + h]`` through a conversion.

    Both conversions are increasing on the admissible range, so the interval's
    endpoints map to the interval's endpoints.
    """
    lo = alpha_convert(float(value) - float(half_width), from_convention=from_convention, to_convention=to_convention)
    hi = alpha_convert(float(value) + float(half_width), from_convention=from_convention, to_convention=to_convention)
    return (min(lo, hi), max(lo, hi))


# --------------------------------------------------------------------------
# A0.3 and A0.9 assemblies
# --------------------------------------------------------------------------

_V1_TABLE4_ROWS = {
    "A2C": "a2c",
    "PPO": "ppo",
    "DDPG": "ddpg",
    "TD3": "td3",
    "SAC": "sac",
}


def v1_levels_from_cells(v1_cells: Mapping, *, row_agents: Mapping | None = None) -> dict:
    """v1's trained-once level values in decimal, oriented units.

    Reads ``v1_cells["table4"]["rows"]``, keeps annual return, Sharpe and max
    drawdown, converts percent cells to decimals, and orients max drawdown so
    that larger is better.  Retrained and LSTM rows are not level claims.
    """
    mapping = dict(_V1_TABLE4_ROWS if row_agents is None else row_agents)
    rows = {row["row"]: row for row in v1_cells["table4"]["rows"]}
    out: dict = {}
    for row_name, agent in mapping.items():
        row = rows.get(row_name)
        if row is None:
            continue
        values: dict = {}
        for cell in row["cells"]:
            try:
                metric = canonical_metric(cell["column"])
            except ValueError:
                continue
            if metric not in METRICS:
                continue
            value = float(cell["value"])
            if cell.get("unit") == "percent":
                value /= 100.0
            values[metric] = float(orient(metric, value))
        out[agent] = values
    return out


def seed_level_assembly(
    per_setup: Mapping,
    v1_levels: Mapping,
    *,
    setups: Mapping = SEED_SETUPS,
    agents: Sequence[str] = SEED_AGENTS,
    metrics: Sequence[str] = METRICS,
    edge_holm: Mapping | None = None,
    seed_mean_above: Mapping | None = None,
) -> dict:
    """A0.3: seed statistics, level readings, lab symbols, Friedman and Holm.

    ``per_setup`` is R0's ``summary.json["per_setup"]``.  ``v1_levels`` maps
    agent to metric to a decimal value already oriented (see
    :func:`v1_levels_from_cells`).  ``edge_holm[setup][agent]`` is the agent's
    F-1N Holm-adjusted p and ``seed_mean_above[setup][agent]`` the indicator
    that its seed-mean Delta-Sharpe interval is above zero; both are optional
    and only complete the section 8.1 edge row.

    Returns ``{"setups": {A: {"agents": ..., "friedman": ..., "holm_predictive":
    ...}}, "family_size": 15}``.
    """
    out: dict = {"setups": {}, "family_size": len(agents) * len(metrics)}
    for setup, key in setups.items():
        cells: dict = {}
        names: list[str] = []
        pvalues: list[float] = []
        for agent in agents:
            record = per_setup[key][agent]
            cells[agent] = {}
            for metric in metrics:
                claimed = v1_levels[agent][metric]
                edge = None if edge_holm is None else edge_holm.get(setup, {}).get(agent)
                above = None if seed_mean_above is None else seed_mean_above.get(setup, {}).get(agent)
                cell = level_reading(
                    record[metric]["values"],
                    claimed,
                    metric=metric,
                    edge_holm=edge,
                    seed_mean_interval_above=above,
                    r0_p=record.get("p_value"),
                )
                cell["cell"] = f"{agent}.{metric}"
                cells[agent][metric] = cell
                names.append(cell["cell"])
                pvalues.append(float(cell["stats"]["predictive_p_upper"]))
        adjusted = holm(pvalues)
        for name, q in zip(names, adjusted):
            agent, metric = name.split(".")
            cells[agent][metric]["predictive_p_holm"] = float(q)
            if cells[agent][metric]["symbol"] == SYMBOL["does-not-hold"]:
                cells[agent][metric]["above_after_holm"] = bool(float(q) < ALPHA)
        friedman_cells = {}
        for metric in ("sharpe", "annual_return"):
            matrix = np.array([per_setup[key][agent][metric]["values"] for agent in agents])
            friedman_cells[metric] = friedman(matrix)
        out["setups"][setup] = {
            "agents": cells,
            "friedman": friedman_cells,
            "holm_predictive": {"family_size": len(names), "cells": dict(zip(names, adjusted.tolist()))},
        }
    return out


def _descriptive_risk_return(record: Mapping, agents: Sequence[str]) -> dict:
    out = {}
    for agent in agents:
        annual = np.asarray(record[agent]["annual_return"]["values"], dtype=float)
        sharpe = np.asarray(record[agent]["sharpe"]["values"], dtype=float)
        mdd = np.abs(np.asarray(record[agent]["max_drawdown"]["values"], dtype=float))
        mean_mdd = float(mdd.mean())
        out[agent] = {
            "mean_sharpe": float(sharpe.mean()),
            "mean_annual_return": float(annual.mean()),
            "mean_abs_max_drawdown": mean_mdd,
            "return_over_abs_mdd": {
                "ratio_of_means": float(annual.mean() / mean_mdd) if mean_mdd > 0 else None,
                "mean_of_ratios": float(np.mean(annual / mdd)) if np.all(mdd > 0) else None,
            },
        }
    return out


def comparative_assembly(
    per_setup: Mapping,
    *,
    setups: Mapping = SEED_SETUPS,
    agents: Sequence[str] = SEED_AGENTS,
) -> dict:
    """A0.9: "DDPG highest" and "TD3 and SAC better balance" readings.

    Each family is computed unpaired (Welch) and paired (sensitivity), with
    Holm inside the registered claim x metric x setup family.  Sharpe and
    return/|MDD| are descriptive.  Returns ``{setup: {...}}``.
    """
    out: dict = {}
    for setup, key in setups.items():
        record = per_setup[key]
        values = {
            agent: {metric: np.asarray(record[agent][metric]["values"], dtype=float) for metric in METRICS}
            for agent in agents
        }
        highest = {}
        highest_paired = {}
        for metric in ("annual_return", "sharpe"):
            family = {
                other: (values["ddpg"][metric], values[other][metric]) for other in agents if other != "ddpg"
            }
            highest[metric] = comparative_claim(family)
            highest_paired[metric] = comparative_claim(family, paired=True)
        balance_family = {
            agent: (
                np.asarray(orient("max_drawdown", values[agent]["max_drawdown"]), dtype=float),
                np.asarray(orient("max_drawdown", values["ddpg"]["max_drawdown"]), dtype=float),
            )
            for agent in ("td3", "sac")
        }
        out[setup] = {
            "ddpg_highest": {
                "annual_return": highest["annual_return"],
                "sharpe": highest["sharpe"],
                "paired": highest_paired,
            },
            "better_balance": {
                "max_drawdown": comparative_claim(balance_family),
                "paired": comparative_claim(balance_family, paired=True),
                "descriptive": _descriptive_risk_return(record, agents),
            },
        }
    return out
