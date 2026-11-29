"""Planning computations for the A0 specification, made before the R7 registration. Read-only.

Inputs: committed R0 records in the repository given as argv[1], and the 2021 run inventory,
run_inventory.tsv in this folder (argv[2]). Writes only to stdout.

What it computes (each is a design input, not an A0 result):
  P1  Monte Carlo precision of a bootstrap p-value as a function of the resample count B.
  P2  Seed-level interval multipliers at n = 5 and n = 4 (leave-one-out), and the 95% single-run
      prediction interval (PI) for every v1 trained-once level claim in R0's setups A, B, C.
      NOTE: the PI readings are closed-form functions of per-seed values already published in
      R0's summary.json; they are printed so that the registration can state what is known before it.
  P3  Paired bootstrap SE of the seed-averaged dSharpe against 1/N (B = 2,000, mean block 8, seed 0),
      the MDE at one-sided 5% / 80% power, and power against v1's edge over 1/N. Planning values;
      the registered A0 computation uses B = 20,000 and the block rules of the registration's section 7.2.
  P4  MinTRL planning values for v1's Sharpe claims under normal returns.
  P5  Trial counts on the 2019-2020 window from the 2021 run inventory (DSR markers).
  P6  Wall time of one 20,000-resample paired bootstrap on synthetic returns (compute basis).
"""
import csv
import json
import math
import sys
import time
from pathlib import Path
from statistics import NormalDist

import numpy as np

REPO = Path(sys.argv[1])
INVENTORY = Path(sys.argv[2])
sys.path.insert(0, str(REPO))
from rl.bench import scoring  # noqa: E402

N = NormalDist()
R = REPO / "reports/r0-wang-zhang-2026/evidence"
SUMMARY = json.loads((R / "summary.json").read_text())
EQ = json.loads((R / "paper-2021-share-env-equity.json").read_text())
PPY = 252
AGENTS = ["a2c", "ppo", "ddpg", "td3", "sac"]
SETUPS = {"A": "share-rule", "B": "share-no-rule", "C": "benchmark"}
# v1 trained-once rows, main.tex:318, 321, 324, 327, 330 (annual return %, Sharpe)
V1 = {"a2c": (20.47, 0.82), "ppo": (27.89, 1.09), "ddpg": (55.51, 1.38), "td3": (42.00, 1.37), "sac": (38.95, 1.33)}
# Student t quantiles (scipy.stats.t.ppf), hard-coded so the script needs numpy only
T975 = {3: 3.182446305284263, 4: 2.7764451051977987}

print("== P1 Monte Carlo SE of a bootstrap p-value: sqrt(p(1-p)/B)")
for p in (0.05 / 16, 0.05 / 5, 0.05, 0.133):
    row = [f"p={p:.5f}"] + [f"B={b}: {math.sqrt(p * (1 - p) / b):.5f}" for b in (2000, 20000, 100000)]
    print("  " + "  ".join(row))
print("  resolution 1/(B+1): " + ", ".join(f"B={b}: {1 / (b + 1):.6f}" for b in (2000, 20000, 100000)))

print("\n== P2 seed-level multipliers")
for n in (5, 4):
    t = T975[n - 1]
    print(f"  n={n}: t={t:.4f}  CI half-width = {t / math.sqrt(n):.4f} sd  PI half-width = {t * math.sqrt(1 + 1 / n):.4f} sd"
          f"  smallest rank p (v1 above every seed) = 1/(n+1) = {1 / (n + 1):.4f}")
print("  PI (95%, one future run) for v1's level claims; reading: above / inside / below")
for setup, key in SETUPS.items():
    for agent in AGENTS:
        rec = SUMMARY["per_setup"][key][agent]
        for j, metric in enumerate(("annual_return", "sharpe")):
            vals = np.array(rec[metric]["values"], dtype=float) * (100 if metric == "annual_return" else 1)
            n = vals.size
            m, s = vals.mean(), vals.std(ddof=1)
            half = T975[n - 1] * s * math.sqrt(1 + 1 / n)
            claim = V1[agent][j]
            reading = "above" if claim > m + half else ("below" if claim < m - half else "inside")
            above_all = bool((vals < claim).all())
            print(f"  {setup} {agent:4s} {metric:13s} mean {m:8.3f} sd {s:7.3f}  PI [{m - half:8.3f}, {m + half:8.3f}]"
                  f"  v1 {claim:6.2f}  {reading:6s}  v1 above every seed: {above_all}")

print("\n== P3 paired SE of dSharpe (seed-averaged series minus 1/N), planning: B=2000, block 8, seed 0")


def daily(e):
    e = np.asarray(e, dtype=float)
    return e[1:] / e[:-1] - 1


def boot_sd(r, b, n_boot=2000, block=8, seed=0):
    rng = np.random.default_rng(seed)
    idx = scoring._stationary_indices(rng, n_boot, r.size, block)
    out = np.zeros(n_boot)
    for series, sign in ((r, 1.0), (b, -1.0)):
        s = series[idx]
        out += sign * s.mean(axis=1) / s.std(axis=1, ddof=1)
    return float(np.std(out * math.sqrt(PPY), ddof=1))


one_n_ab = daily(EQ["equal_weight_buy_and_hold"])
groups = {}
for run in EQ["runs"]:
    groups.setdefault(("A" if run["turbulence_rule"] else "B", run["agent"]), []).append(daily(run["equity"]))
bench = {}
LB = REPO / "leaderboard/historical/paper-2021"
for agent in AGENTS:
    rec = json.loads((LB / f"{agent}.json").read_text())
    groups[("C", agent)] = [daily(r["equity"]) for r in rec["runs"]]
one_n_c_rec = json.loads((LB / "equal-weight-buy-hold.json").read_text())
one_n_c = daily(one_n_c_rec["runs"][0]["equity"])
z = N.inv_cdf(0.95) + N.inv_cdf(0.80)
for setup in ("A", "B", "C"):
    b = one_n_c if setup == "C" else one_n_ab
    sr_b = b.mean() / b.std(ddof=1) * math.sqrt(PPY)
    for agent in AGENTS:
        r = np.mean(groups[(setup, agent)], axis=0)
        se = boot_sd(r, b)
        edge = V1[agent][1] - sr_b
        power = 1 - N.cdf(N.inv_cdf(0.95) - edge / se) if edge > 0 else float("nan")
        rho = float(np.corrcoef(r, b)[0, 1])
        print(f"  {setup} {agent:4s} n={r.size} corr {rho:.3f}  SE {se:.3f}  MDE80 {z * se:.3f}  1/N Sharpe {sr_b:.4f}"
              f"  v1 edge {edge:+.3f}  power vs v1 edge {power:.2f}")
print(f"  MDE multiplier z(0.95)+z(0.80) = {z:.4f}")

print("\n== P4 MinTRL planning values (normal returns: skew 0, kurtosis 3), one-sided 95%")
for agent in AGENTS:
    sr = V1[agent][1] / math.sqrt(PPY)
    for label, star in (("SR*=0", 0.0), ("SR*=1/N 1.1049", 1.1049 / math.sqrt(PPY))):
        if sr <= star:
            print(f"  {agent:4s} {label:15s} v1 Sharpe at or below the threshold: MinTRL undefined")
            continue
        mintrl = 1 + (1 + 0.5 * sr ** 2) * (N.inv_cdf(0.95) / (sr - star)) ** 2
        print(f"  {agent:4s} {label:15s} MinTRL {mintrl:9.1f} sessions = {mintrl / PPY:6.2f} years")

print("\n== P5 trial counts on the 2019-2020 window (2021 run inventory)")
rows = list(csv.DictReader(INVENTORY.open(), delimiter="\t"))
once = [r for r in rows if r["scheme"] == "once"]
cols = ["a2c_ann", "ppo_ann", "ddpg_ann", "td3_ann", "sac_ann"]
valid = 0
for r in once:
    vals = [r[c] for c in cols]
    artefact = r["session"].startswith("S5")
    for c, v in zip(cols, vals):
        if v in ("-", "(bug)"):
            continue
        if artefact and c in ("ddpg_ann", "td3_ann", "sac_ann"):
            continue
        valid += 1
ddpg_once = [r["session"] for r in once if r["ddpg_ann"] not in ("-", "(bug)") and not r["session"].startswith("S5")]
rolling = [r for r in rows if r["scheme"].startswith("rolling")]
roll_n = sum(1 for r in rolling for c in cols if r[c] not in ("-", ""))
lstm_n = sum(1 for r in rows if r["session"].startswith("L1"))
print(f"  once-trained valid agent-session results: {valid} (+1 SAC 80-step trial, aff8a54 cell 74) = {valid + 1}")
print(f"  DDPG once-trained valid sessions: {len(ddpg_once)} {ddpg_once}")
print(f"  rolling agent results scored on the window (RS1-RS9 rows): {roll_n}; LSTM backtests: 2 (row {lstm_n})")
print(f"  all results scored on the window: {valid + 1 + roll_n + 2}")

print("\n== P6 timing: one 20,000-resample paired bootstrap, synthetic returns, n = 504")
rng = np.random.default_rng(12345)
x = rng.normal(0.0008, 0.015, 504)
y = 0.9 * x + rng.normal(0.0, 0.004, 504)
t0 = time.perf_counter()
scoring.sharpe_difference(x, y, PPY, n_boot=20000, block=8, seed=0)
t1 = time.perf_counter()
print(f"  rl.bench.scoring.sharpe_difference, B=20,000: {t1 - t0:.2f} s")

print("\n== P2b leave-one-out PI readings (n = 4) for v1's annual-return and Sharpe claims")
for setup, key in SETUPS.items():
    for agent in AGENTS:
        rec = SUMMARY["per_setup"][key][agent]
        for j, metric in enumerate(("annual_return", "sharpe")):
            vals = np.array(rec[metric]["values"], dtype=float) * (100 if metric == "annual_return" else 1)
            claim = V1[agent][j]
            reads = []
            for drop in range(vals.size):
                v = np.delete(vals, drop)
                m, s = v.mean(), v.std(ddof=1)
                half = T975[v.size - 1] * s * math.sqrt(1 + 1 / v.size)
                reads.append("above" if claim > m + half else ("below" if claim < m - half else "inside"))
            print(f"  {setup} {agent:4s} {metric:13s} " + " ".join(f"-s{d}:{r}" for d, r in enumerate(reads)))

print("\n== P3b MDE for the primary comparison under Holm (16 tests), one-sided, 80% power")
for k, label in ((1, "unadjusted 0.05"), (16, "Holm first bar 0.05/16")):
    zz = N.inv_cdf(1 - 0.05 / k) + N.inv_cdf(0.80)
    print(f"  {label}: multiplier {zz:.4f} x SE")


def pw_block(x, kind="cb"):
    """Politis-White (2004) automatic block length with the Patton-Politis-White (2009) correction."""
    x = np.asarray(x, float) - np.mean(x)
    n = x.size
    kn = max(5, int(math.ceil(math.sqrt(math.log10(n)))))
    mmax = int(math.ceil(math.sqrt(n))) + kn
    bmax = int(math.ceil(min(3 * math.sqrt(n), n / 3)))
    c = 2.0
    acov = np.array([np.dot(x[: n - k], x[k:]) / n for k in range(mmax + kn + 1)])
    rho = acov / acov[0]
    crit = c * math.sqrt(math.log10(n) / n)
    mhat = None
    for m in range(1, mmax + 1):
        if np.all(np.abs(rho[m + 1 : m + kn + 1]) < crit):
            mhat = m
            break
    if mhat is None:
        mhat = mmax
    M = min(2 * mhat, mmax)
    ks = np.arange(-M, M + 1)
    lam = np.where(np.abs(ks / M) <= 0.5, 1.0, np.where(np.abs(ks / M) <= 1.0, 2 * (1 - np.abs(ks / M)), 0.0))
    R = acov[np.abs(ks)]
    G = np.sum(lam * np.abs(ks) * R)
    g0 = np.sum(lam * R)
    D = (4.0 / 3.0) * g0 ** 2 if kind == "cb" else 2.0 * g0 ** 2
    b = (2 * G ** 2 / D) ** (1 / 3) * n ** (1 / 3)
    return float(min(max(b, 1.0), bmax))


def lw_studentised(a, b, block, n_boot=20000, seed=0, chunk=2000):
    """Prototype: studentised circular block bootstrap for a Sharpe difference (after Ledoit-Wolf 2008)."""
    T = a.size
    y = np.column_stack((a, b, a * a, b * b))

    def stat_and_se(Y):  # Y: (rows, T, 4)
        mu = Y.mean(axis=1)
        va, vb = mu[:, 2] - mu[:, 0] ** 2, mu[:, 3] - mu[:, 1] ** 2
        d = mu[:, 0] / np.sqrt(va) - mu[:, 1] / np.sqrt(vb)
        grad = np.stack((mu[:, 2] / va ** 1.5, -mu[:, 3] / vb ** 1.5,
                         -mu[:, 0] / (2 * va ** 1.5), mu[:, 1] / (2 * vb ** 1.5)), axis=1)
        L = T // block
        Z = (Y[:, : L * block, :] - mu[:, None, :]).reshape(Y.shape[0], L, block, 4).mean(axis=2) * math.sqrt(block)
        psi = np.einsum("rlk,rlj->rkj", Z, Z) / L
        se = np.sqrt(np.einsum("rk,rkj,rj->r", grad, psi, grad) / T)
        return d, se

    d0, se0 = stat_and_se(y[None])
    t0 = d0[0] / se0[0]
    rng = np.random.default_rng(seed)
    nb = int(math.ceil(T / block))
    exceed = 0
    for lo in range(0, n_boot, chunk):
        rows = min(chunk, n_boot - lo)
        starts = rng.integers(0, T, size=(rows, nb))
        idx = ((starts[:, :, None] + np.arange(block)[None, None, :]) % T).reshape(rows, -1)[:, :T]
        d, se = stat_and_se(y[idx])
        exceed += int(np.count_nonzero((d - d0[0]) / se >= t0))
    return float(d0[0] * math.sqrt(PPY)), (1 + exceed) / (n_boot + 1)


print("\n== P6b prototype timing on synthetic returns (n = 504); no committed record is used")
blk = pw_block((x - x.mean()) - (y - y.mean()))
print(f"  PW-Patton CB block length on a synthetic difference series: {blk:.2f}")
ar = np.zeros(20000)
e = rng.normal(size=20000)
for i in range(1, ar.size):
    ar[i] = 0.5 * ar[i - 1] + e[i]
print(f"  PW-Patton CB block length on AR(1) phi=0.5, n=20000: {pw_block(ar):.2f}")
for bl in (4, 8, 16):
    t0 = time.perf_counter()
    lw_studentised(x, y, bl, n_boot=20000, seed=0)
    print(f"  studentised CBB, block {bl}, B=20,000: {time.perf_counter() - t0:.2f} s")
