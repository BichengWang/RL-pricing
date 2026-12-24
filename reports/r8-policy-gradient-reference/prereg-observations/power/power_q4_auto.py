"""Size and power of the registered Q4 test: studentised circular block bootstrap of a Sharpe difference at the automatic block length.

Data: the 12 industry returns before 1963 only. Each simulated panel resamples whole days in blocks (stationary bootstrap, mean block 63) to 16,065
sessions, so fat tails, co-movement and volatility clustering stay. An arm holds 1/N plus a slowly changing zero-sum tilt that knows nothing (AR(1), 0.98 a
session), scaled until the two series have the stated correlation; a constant added to its daily return sets the true Sharpe difference.
usage: power_q4.py <out.json>
"""
import json, math, os, re, sys
import numpy as np
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0, os.path.join(ROOT, "repo/reports/r7-wang-zhang-retest/evidence/a0"))
from market_a0 import pw_block_length, studentised_cbb
T, B, SIMS, ANN = 16065, 1000, 400, math.sqrt(252)

rows = []
for line in open(os.path.join(ROOT, "french/12_Industry_Portfolios_Daily.csv"), errors="replace").read().split("Average Equal Weighted")[0].split("\n"):
    p = [x.strip() for x in line.split(",")]
    if re.fullmatch(r"\d{8}", p[0] or "") and p[0] < "19630101": rows.append([float(x) / 100 for x in p[1:]])
X = np.array(rows); print("sessions before 1963:", X.shape)

def panel(rng, n):
    idx = np.empty(n, int); new = rng.random(n) < 1 / 63; jump = rng.integers(len(X), size=n); cur = jump[0]
    for i in range(n): cur = jump[i] if new[i] else (cur + 1) % len(X); idx[i] = cur
    return X[idx]
def tilt(rng, x):
    e = rng.standard_normal(x.shape); h = np.empty_like(e); h[0] = e[0] / math.sqrt(1 - .98 ** 2)
    for i in range(1, len(e)): h[i] = .98 * h[i - 1] + e[i]
    h -= h.mean(1, keepdims=True); return (h * x).sum(1)
def pair(rng, n, scale, both):
    x = panel(rng, n); m = x.mean(1); return m + scale * tilt(rng, x), m + scale * tilt(rng, x) if both else m
sr = lambda r: r.mean() / r.std()
def moments(y):
    mu = y.mean(0); va, vb = mu[2] - mu[0] ** 2, mu[3] - mu[1] ** 2
    return mu[0] / va ** .5 - mu[1] / vb ** .5, np.array([mu[2] / va ** 1.5, -mu[3] / vb ** 1.5, -mu[0] / (2 * va ** 1.5), mu[1] / (2 * vb ** 1.5)])
def test(a, b, rng, n_boot=B):
    """t statistic and bootstrap t* of the registered test; block sums instead of resampled rows, dropping the last partial block."""
    y = np.column_stack((a, b, a * a, b * b)); d, g = moments(y); _, k = pw_block_length(g @ (y - y.mean(0)).T); L = T // k
    c = np.vstack([np.zeros(4), np.cumsum(np.vstack([y, y[:k]]), 0)]); mean = (c[k:k + T] - c[:T]) / k                  # mean of every circular block
    z = (y[:L * k].reshape(L, k, 4).mean(1) - y.mean(0)) * k ** .5; se = math.sqrt(g @ (z.T @ z / L) @ g / T)
    s = mean[rng.integers(T, size=(n_boot, L))]; mu = s.mean(1); va, vb = mu[:, 2] - mu[:, 0] ** 2, mu[:, 3] - mu[:, 1] ** 2
    ds = mu[:, 0] / va ** .5 - mu[:, 1] / vb ** .5; G = np.stack((mu[:, 2] / va ** 1.5, -mu[:, 3] / vb ** 1.5, -mu[:, 0] / (2 * va ** 1.5), mu[:, 1] / (2 * vb ** 1.5)), 1)
    q = np.einsum("rlk,rk->rl", s - mu[:, None], G); ses = np.sqrt(k * (q ** 2).mean(1) / T)
    return d / se, (ds - d) / ses, k, se * ANN

rng = np.random.default_rng(0); a, b = pair(rng, T, .002, True); t, ts, k, se = test(a, b, np.random.default_rng(1), 20000); ref = studentised_cbb(a, b, n_boot=20000, seed=1)
print("against R7's code: t %.4f / %.4f, one-sided p %.4f / %.4f, block %d / %d" % (t, ref["t_obs"], (1 + (ts >= t).sum()) / 20001, ref["p"], k, ref["block"]))
out = {"T": T, "bootstrap": B, "simulations": SIMS, "cells": []}
for kind, both in (("contrast, two-sided", True), ("against 1/N, one-sided", False)):
    for rho in (.95, .99):
        big = np.random.default_rng(99); x = panel(big, 400_000); m = x.mean(1); u, w = tilt(big, x), tilt(big, x)
        corr = lambda s: np.corrcoef(m + s * u, m + s * w if both else m)[0, 1]; lo, hi = 0., 1.
        for _ in range(50): mid = (lo + hi) / 2; lo, hi = (mid, hi) if corr(mid) > rho else (lo, mid)
        va, vb = (m + lo * u).std(), (m + lo * w).std() if both else m.std()
        for delta in (0., .05, .10, .15, .20):
            shift = va * (delta / ANN + m.mean() / vb) - m.mean(); hit = {.05: 0, .01: 0, .00625: 0}; ses = []; ks = []
            for i in range(SIMS):
                r = np.random.default_rng([7, int(1000 * rho), int(1000 * delta), both, i]); a, b = pair(r, T, lo, both); t, ts, k, se = test(a + shift, b, r); ses.append(se); ks.append(k)
                p = (1 + ((np.abs(ts) >= abs(t)) if both else (ts >= t)).sum()) / (B + 1)
                for lev in hit: hit[lev] += p <= lev
            cell = {"test": kind, "rho": rho, "delta": delta, "se": round(float(np.mean(ses)), 4), "block": int(np.median(ks)), **{f"reject_{lev}": round(n / SIMS, 3) for lev, n in hit.items()}}; out["cells"].append(cell); print(cell, flush=True)
json.dump(out, open(sys.argv[1], "w"), indent=1)
