"""Size and power of the registered Q4 test: studentised circular block bootstrap of a Sharpe difference, block length 63 sessions.

size_q4.py shows why not the automatic length: it picks 1 to 8 sessions here, and industry returns before 1963 are autocorrelated enough that such short blocks
reject 7 to 9% of the time at a nominal 5%.
Data: the 12 industry returns before 1963 only. Each simulated panel resamples whole days in blocks (stationary bootstrap, mean block 63) to 16,065 sessions, so fat
tails, co-movement and volatility clustering stay. An arm holds 1/N plus a slowly changing zero-sum tilt that knows nothing (AR(1), 0.98 a session), scaled until the
two series have the stated correlation; a constant added to its daily return sets the true Sharpe difference.
usage: power_q4.py <block> <simulations under the null> <simulations per other cell, or 0> <out.json> [first day of the source, YYYYMMDD]
"""
import json, math, os, re, sys
import numpy as np
from scipy.signal import lfilter
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0, os.path.join(ROOT, "repo/reports/r7-wang-zhang-retest/evidence/a0"))
from market_a0 import studentised_cbb
T, B, ANN = 16065, 2000, math.sqrt(252); K, NULL, SIMS = int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3]); SOURCE = sys.argv[5] if len(sys.argv) > 5 else "19260701"
rows = []
for line in open(os.path.join(ROOT, "french/12_Industry_Portfolios_Daily.csv"), errors="replace").read().split("Average Equal Weighted")[0].split("\n"):
    p = [x.strip() for x in line.split(",")]
    if re.fullmatch(r"\d{8}", p[0] or "") and SOURCE <= p[0] < "19630101": rows.append([float(x) / 100 for x in p[1:]])
X = np.array(rows)
def panel(rng, n):
    new = rng.random(n) < 1 / 63; new[0] = True; jump = rng.integers(len(X), size=n); start = np.maximum.accumulate(np.where(new, np.arange(n), 0)); return X[(jump[start] + np.arange(n) - start) % len(X)]
def tilt(rng, x):
    e = rng.standard_normal(x.shape); e[0] /= math.sqrt(1 - .98 ** 2); h = lfilter([1], [1, -.98], e, axis=0); h -= h.mean(1, keepdims=True); return (h * x).sum(1)
def pair(rng, scale, both): x = panel(rng, T); m = x.mean(1); return m + scale * tilt(rng, x), m + scale * tilt(rng, x) if both else m
def moments(y):
    mu = y.mean(0); va, vb = mu[2] - mu[0] ** 2, mu[3] - mu[1] ** 2
    return mu[0] / va ** .5 - mu[1] / vb ** .5, np.array([mu[2] / va ** 1.5, -mu[3] / vb ** 1.5, -mu[0] / (2 * va ** 1.5), mu[1] / (2 * vb ** 1.5)])
def test(a, b, rng, k=K, n_boot=B):
    """t statistic and bootstrap t* of the registered test, from block means instead of resampled rows; the last partial block is dropped."""
    y = np.column_stack((a, b, a * a, b * b)); d, g = moments(y); L = T // k
    c = np.vstack([np.zeros(4), np.cumsum(np.vstack([y, y[:k]]), 0)]); mean = (c[k:k + T] - c[:T]) / k
    z = (y[:L * k].reshape(L, k, 4).mean(1) - y.mean(0)) * k ** .5; se = math.sqrt(g @ (z.T @ z / L) @ g / T)
    s = mean[rng.integers(T, size=(n_boot, L))]; mu = s.mean(1); va, vb = mu[:, 2] - mu[:, 0] ** 2, mu[:, 3] - mu[:, 1] ** 2
    ds = mu[:, 0] / va ** .5 - mu[:, 1] / vb ** .5; G = np.stack((mu[:, 2] / va ** 1.5, -mu[:, 3] / vb ** 1.5, -mu[:, 0] / (2 * va ** 1.5), mu[:, 1] / (2 * vb ** 1.5)), 1)
    q = np.einsum("rlk,rk->rl", s - mu[:, None], G); return d / se, (ds - d) / np.sqrt(k * (q ** 2).mean(1) / T), se * ANN
a, b = pair(np.random.default_rng(0), .002, True); t, ts, se = test(a, b, np.random.default_rng(1), n_boot=20000); ref = studentised_cbb(a, b, block=K, n_boot=20000, seed=1)
print("against R7's code at block %d: t %.4f / %.4f, one-sided p %.4f / %.4f" % (K, t, ref["t_obs"], (1 + (ts >= t).sum()) / 20001, ref["p"]))
out = {"T": T, "source": SOURCE, "source_sessions": len(X), "block": K, "bootstrap": B, "simulations_null": NULL, "simulations": SIMS, "cells": []}
for kind, both in (("contrast, two-sided", True), ("against 1/N, one-sided", False)):
    for rho in (.95, .99):
        vb0 = X.mean(1).var(); spread = ((X - X.mean(1, keepdims=True)) ** 2).sum(1).mean() / (1 - .98 ** 2)      # population values: days are drawn uniformly, tilts are independent of them
        va, vb = (math.sqrt(vb0 / rho),) * 2 if both else (math.sqrt(vb0) / rho, math.sqrt(vb0)); lo = math.sqrt((va ** 2 - vb0) / spread); mbar = X.mean()
        for delta in (0., .05, .10, .15, .20) if SIMS else (0.,):
            shift = va * (delta / ANN + mbar / vb) - mbar; hit = {.05: 0, .01: 0, .00625: 0}; ses = []; n = NULL if delta == 0 else SIMS; half = []
            for i in range(n):
                r = np.random.default_rng([7, int(1000 * rho), int(1000 * delta), both, i]); a, b = pair(r, lo, both); t, ts, se = test(a + shift, b, r); ses.append(se); half.append(np.quantile(abs(ts), .95) * se)
                p = (1 + ((abs(ts) >= abs(t)) if both else (ts >= t)).sum()) / (B + 1)
                for lev in hit: hit[lev] += bool(p <= lev)
            cell = {"test": kind, "rho": rho, "delta": delta, "se": round(float(np.mean(ses)), 4), "half_interval": round(float(np.mean(half)), 3), **{f"reject_{lev}": round(h / n, 4) for lev, h in hit.items()}}; out["cells"].append(cell); print(cell, flush=True)
json.dump(out, open(sys.argv[4], "w"), indent=1)
