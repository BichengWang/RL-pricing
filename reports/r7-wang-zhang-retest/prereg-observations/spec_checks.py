"""Checks of the A0 specification made before the R7 registration, from committed records only (read-only).

Inputs: reports/r0-wang-zhang-2026/evidence/summary.json (R0 per-seed values), and v1's
printed Table 4 values, typed below with their main.tex lines.
scipy is used here for planning arithmetic only (not pinned in the lock).
"""
import json, math, sys
from pathlib import Path
import numpy as np
from scipy import stats

ROOT = Path(sys.argv[1])
S = json.loads((ROOT / "reports/r0-wang-zhang-2026/evidence/summary.json").read_text())
PS = S["per_setup"]
SET = {"A": "share-rule", "B": "share-no-rule", "C": "benchmark"}
AG = ["a2c", "ppo", "ddpg", "td3", "sac"]
V1 = {  # printed Table 4 trained-once values (main.tex:318-330)
    "a2c": {"annual_return": 0.2047, "sharpe": 0.82, "max_drawdown": -0.3111},
    "ppo": {"annual_return": 0.2789, "sharpe": 1.09, "max_drawdown": -0.2533},
    "ddpg": {"annual_return": 0.5551, "sharpe": 1.38, "max_drawdown": -0.3352},
    "td3": {"annual_return": 0.4200, "sharpe": 1.37, "max_drawdown": -0.2524},
    "sac": {"annual_return": 0.3895, "sharpe": 1.33, "max_drawdown": -0.2419},
}
DELTA_RET = {"a2c": 9.36, "ppo": 4.27, "ddpg": -25.69, "td3": -0.11, "sac": 1.49}  # v1's Table 4, retrained minus trained-once annual return, pp

def holm(p):
    p = np.asarray(p, float); m = len(p); o = np.argsort(p)
    adj = np.empty(m); run = 0.0
    for i, k in enumerate(o):
        run = max(run, (m - i) * p[k]); adj[k] = min(1.0, run)
    return adj

print("== one-sided predictive p of v1's printed value under the 95% single-run PI (n = 5)")
print("   p_hi = P(T4 >= (x - mean)/(sd*sqrt(1+1/n))); 'above' iff p_hi < 0.025; 'below' iff p_lo < 0.025")
for s, key in SET.items():
    rows = []
    for a in AG:
        for m in ("annual_return", "sharpe", "max_drawdown"):
            d = PS[key][a][m]; n = d["n"]; x = V1[a][m]
            t = (x - d["mean"]) / (d["sd"] * math.sqrt(1 + 1 / n))
            p_hi = stats.t.sf(t, n - 1); p_lo = stats.t.cdf(t, n - 1)
            read = "above" if p_hi < 0.025 else ("below" if p_lo < 0.025 else "inside")
            rows.append((a, m, d["mean"], d["sd"], x, t, p_hi, read))
    adj = holm([r[6] for r in rows])
    n_above = sum(r[7] == "above" for r in rows)
    for r, q in zip(rows, adj):
        print(f"  {s} {r[0]:4s} {r[1]:13s} mean {r[2]:8.4f} sd {r[3]:7.4f} v1 {r[4]:7.4f} t {r[5]:7.3f} p_hi {r[6]:.4f} Holm15 {q:.4f} {r[7]}")
    print(f"  {s}: 'above' readings {n_above} of 15; expected by chance under exchangeability 15 x 0.025 = 0.375; Holm-adjusted p_hi < 0.05: {int((adj < 0.05).sum())}")

print("\n== power of the PI rule: true excess delta (in sd) of v1's run over the seed mean, one-sided 2.5%")
for n in (4, 5, 10, 20):
    tq = stats.t.ppf(0.975, n - 1); infl = math.sqrt(1 + 1 / n)
    # statistic (x - mean)/(s*infl) with x ~ N(mu + delta*sigma, sigma^2): noncentral t, df n-1, ncp delta/infl
    def power(delta): return stats.nct.sf(tq, n - 1, delta / infl)
    lo, hi = 0.0, 50.0
    for _ in range(200):
        mid = (lo + hi) / 2
        (lo, hi) = (mid, hi) if power(mid) < 0.8 else (lo, mid)
    print(f"  n={n:2d}: PI half-width {tq*infl:.4f} sd; power at delta = half-width {power(tq*infl):.3f}; delta for 80% power {hi:.3f} sd")
for s, key in SET.items():
    d = PS[key]["ddpg"]["annual_return"]
    print(f"  DDPG annual return {s}: sd {d['sd']*100:.3f} pp; v1 excess over mean {(0.5551-d['mean'])*100:.2f} pp = {(0.5551-d['mean'])/d['sd']:.3f} sd")

print("\n== estimands: Sharpe of the seed-averaged series against the mean of per-seed Sharpe")
for s, key in SET.items():
    for a in AG:
        e = PS[key][a]
        print(f"  {s} {a:4s} seed-averaged {e['avg_sharpe']:.4f}  mean per-seed {e['sharpe']['mean']:.4f}  gap {e['avg_sharpe']-e['sharpe']['mean']:+.4f}  dSharpe(avg) {e['delta_sharpe']:+.4f}")

print("\n== C-94: v1's retraining delta against seed noise of a difference of two single runs")
print("   95% PI of x1 - x2 for two new runs: +- t(0.975, n-1) * sd * sqrt(2); also counted: sd > |delta|")
for s, key in SET.items():
    cnt_sd = 0; cnt_pi = 0
    for a in AG:
        sd = PS[key][a]["annual_return"]["sd"] * 100; n = PS[key][a]["annual_return"]["n"]
        hw = stats.t.ppf(0.975, n - 1) * sd * math.sqrt(2)
        inside = abs(DELTA_RET[a]) <= hw; cnt_pi += inside; cnt_sd += sd > abs(DELTA_RET[a])
        print(f"  {s} {a:4s} sd {sd:6.3f} pp  |delta| {abs(DELTA_RET[a]):6.2f}  sd>|delta| {sd>abs(DELTA_RET[a])!s:5s}  diff-PI half-width {hw:6.2f}  inside {inside}")
    print(f"  {s}: sd > |delta| {cnt_sd}/5; inside the difference PI {cnt_pi}/5 ('supported' needs >= 3 inside in B)")

print("\n== A0.9 comparative readings (Welch, Holm within each claim x metric x setup)")
def welch(m1, s1, m2, s2, n=5):
    se = math.sqrt(s1**2 / n + s2**2 / n); t = (m1 - m2) / se
    df = (s1**2 / n + s2**2 / n) ** 2 / ((s1**2 / n) ** 2 / (n - 1) + (s2**2 / n) ** 2 / (n - 1))
    return t, df
for s, key in SET.items():
    for m in ("annual_return", "sharpe"):
        d = PS[key]["ddpg"][m]; res = []
        for a in ("a2c", "ppo", "td3", "sac"):
            o = PS[key][a][m]; t, df = welch(d["mean"], d["sd"], o["mean"], o["sd"])
            res.append((a, t, df, stats.t.sf(t, df), 2 * stats.t.sf(abs(t), df)))
        a1 = holm([r[3] for r in res]); a2 = holm([r[4] for r in res])
        if all(r[1] > 0 for r in res):
            sym = "✅" if all(q < 0.05 for q in a1) else "◐"
        else:
            sym = "✗" if any(r[1] < 0 and q < 0.05 for r, q in zip(res, a2)) else "?"
        txt = "; ".join(f"{r[0]} t {r[1]:+.2f} df {r[2]:.1f} p2 {r[4]:.4f} Holm2 {q:.4f}" for r, q in zip(res, a2))
        print(f"  DDPG highest {m:13s} {s}: {sym}   [{txt}]")
    res = []
    for a in ("td3", "sac"):
        o = PS[key][a]["max_drawdown"]; d = PS[key]["ddpg"]["max_drawdown"]
        t, df = welch(o["mean"], o["sd"], d["mean"], d["sd"])  # oriented: larger (shallower) is better
        res.append((a, t, df, stats.t.sf(t, df), 2 * stats.t.sf(abs(t), df)))
    a1 = holm([r[3] for r in res]); a2 = holm([r[4] for r in res])
    if all(r[1] > 0 for r in res):
        sym = "✅" if all(q < 0.05 for q in a1) else "◐"
    else:
        sym = "✗" if any(r[1] < 0 and q < 0.05 for r, q in zip(res, a2)) else "?"
    txt = "; ".join(f"{r[0]} t {r[1]:+.2f} df {r[2]:.1f} p1 {r[3]:.4f} p2 {r[4]:.4f}" for r in res)
    print(f"  TD3/SAC shallower MDD than DDPG {s}: {sym}   [{txt}]")
    # per-agent reading
    for r, q1, q2 in zip(res, a1, a2):
        per = ("✅" if q1 < 0.05 else "◐") if r[1] > 0 else ("✗" if q2 < 0.05 else "?")
        print(f"     per agent {r[0]}: {per}")

print("\n== Holm bars and multipliers for a 15-test family (LSTM outside) and a 16-test family (LSTM inside)")
for m in (15, 16):
    bar = 0.05 / m; z = stats.norm.ppf(1 - bar)
    print(f"  m={m}: first bar {bar:.6f}; MC SE at B=20,000 {math.sqrt(bar*(1-bar)/20000):.6f} ({math.sqrt(bar*(1-bar)/20000)/bar*100:.1f}% of bar); MDE80 multiplier {z+stats.norm.ppf(0.8):.4f}")
print("  unadjusted MDE80 multiplier", round(stats.norm.ppf(0.95) + stats.norm.ppf(0.8), 4))

print("\n== power against v1's implied edge at Holm's first bar (planning SEs of setup B, a0_planning.out block P3)")
for a, se, edge in (("ddpg", 0.173, 0.275), ("td3", 0.147, 0.265), ("sac", 0.189, 0.225)):
    for m in (15, 16):
        z = stats.norm.ppf(1 - 0.05 / m)
        print(f"  {a} m={m}: unadjusted {stats.norm.cdf(edge/se - 1.6449):.3f}; at first bar {stats.norm.cdf(edge/se - z):.3f}")

print("\n== annualisation exponent: v1 used 252/505 (pyfolio), R0 A/B use 252/504 (504 returns)")
for a, cum in (("a2c", 0.4523), ("ppo", 0.6371), ("ddpg", 1.4226), ("td3", 1.0193), ("sac", 0.9332)):
    a505 = (1 + cum) ** (252 / 505) - 1; a504 = (1 + cum) ** (252 / 504) - 1
    d = PS["share-no-rule"][a]["annual_return"]; n = 5
    hi = d["mean"] + stats.t.ppf(0.975, 4) * d["sd"] * math.sqrt(1.2)
    print(f"  {a:4s} cum {cum:.4f}: at 252/505 {a505*100:.3f}%  at 252/504 {a504*100:.3f}%  B PI upper {hi*100:.3f}%")
print("  DDPG stored cumulative 1.422632: at 252/504", round(((2.422632) ** 0.5 - 1) * 100, 3))

print("\n== C-93 rule at the planning SEs (a0_planning.out block P3): MDE80 vs v1 edge")
P3 = {"A": {"ddpg": (0.370, 0.275), "td3": (0.345, 0.265), "sac": (0.349, 0.225)},
      "B": {"ddpg": (0.173, 0.275), "td3": (0.147, 0.265), "sac": (0.189, 0.225)},
      "C": {"ddpg": (0.143, 0.269), "td3": (0.168, 0.259), "sac": (0.119, 0.219)}}
for s, d in P3.items():
    for a, (se, edge) in d.items():
        mde = 2.4865 * se
        print(f"  {s} {a:4s} SE {se:.3f} MDE80 {mde:.3f} edge {edge:.3f} MDE>edge {mde>edge}  SE at which MDE80 = edge {edge/2.4865:.3f} ({(1-edge/2.4865/se)*100:.0f}% below planning)")

# The blocks below print values first computed on 2026-11-22 by separate commands; they were
# added to this script on 2026-11-29, so that every line of spec_checks.out comes from it.
print("\n== Friedman test of a common seed effect on per-seed Sharpe ranks (agents as blocks, seeds as treatments)")
for key in SET.values():
    x = np.array([PS[key][a]["sharpe"]["values"] for a in AG])
    ranks = np.array([np.argsort(np.argsort(row)) + 1 for row in x], float)
    ties = any(len(set(row)) < row.size for row in x)
    b, k = x.shape
    chi2 = 12.0 / (b * k * (k + 1)) * float((ranks.sum(axis=0) ** 2).sum()) - 3 * b * (k + 1)
    p = math.exp(-chi2 / 2) * (1 + chi2 / 2)  # chi2 with 4 df
    print(f"{key} sharpe ranks chi2 {chi2:.2f} p {p:.6f} ties {ties}")

print("\n== C-61 arithmetic at point values: mu solves ln(1 + g) = mu - mu^2/(2 S^2) - mu^2/504; mu_b = (mu - alpha_ann)/beta")
T4 = [  # v1's Table 4 rows (main.tex:315-331): name, annual return g, Sharpe S, alpha, beta
    ("LSTM", 0.1699, 1.19, 0.09, 0.31), ("LSTM lev", 0.3425, 1.19, 0.20, 0.61),
    ("A2C", 0.2047, 0.82, -0.03, 1.02), ("A2C r", 0.2983, 0.99, 0.03, 1.14),
    ("PPO", 0.2789, 1.09, 0.05, 0.91), ("PPO r", 0.3216, 1.30, 0.10, 0.84),
    ("DDPG", 0.5551, 1.38, 0.22, 1.24), ("DDPG r", 0.2982, 1.09, 0.04, 1.02),
    ("TD3", 0.4200, 1.37, 0.18, 0.89), ("TD3 r", 0.4189, 1.27, 0.13, 1.11),
    ("SAC", 0.3895, 1.33, 0.15, 0.90), ("SAC r", 0.4044, 1.28, 0.19, 0.83)]


def mu_of(g, s):
    q = 1 / (2 * s * s) + 1 / 504
    return (1 - math.sqrt(1 - 4 * q * math.log1p(g))) / (2 * q)


lin, comp = [], []
for name, g, s, al, be in T4:
    mu = mu_of(g, s)
    lin.append((mu - al) / be)  # alpha read as linear (252 x daily)
    comp.append((mu - 252 * ((1 + al) ** (1 / 252) - 1)) / be)  # alpha read as compounded
    print(f"{name:9s} mu {mu:.4f}  mu_b linear {lin[-1]:.4f}  mu_b compounded {comp[-1]:.4f}")
print("point mu_b spread: linear", round(min(lin), 4), round(max(lin), 4), "sd", round(float(np.std(lin, ddof=1)), 4),
      "| compounded", round(min(comp), 4), round(max(comp), 4), "sd", round(float(np.std(comp, ddof=1)), 4))
print(f"SPY cell 52 (annual 0.244922, Sharpe 0.997196): mu_b = {mu_of(0.244922, 0.997196):.4f}")

print("\n== power of the PI rule at DDPG's excess in setup B (n = 5)")
print("power of PI rule if true excess = 2.986 sd (DDPG B observed):",
      round(float(stats.nct.sf(stats.t.ppf(0.975, 4), 4, 2.986 / math.sqrt(1.2))), 3))

print("\n== drawdown PI half-widths in setup B (n = 5)")
for a in AG:
    sd = PS["share-no-rule"][a]["max_drawdown"]["sd"] * 100
    print(a, "B MDD sd pp", round(sd, 3), "PI half-width pp", round(stats.t.ppf(0.975, 4) * sd * math.sqrt(1.2), 2))

print("\n== MDE80 at Holm's first bar for 15 tests, at the planning SEs of setup B (a0_planning.out block P3)")
mult = stats.norm.ppf(1 - 0.05 / 15) + stats.norm.ppf(0.8)
for a, se in (("a2c", 0.145), ("ppo", 0.189), ("ddpg", 0.173), ("td3", 0.147), ("sac", 0.189)):
    print(a, "MDE80 Holm15", round(mult * se, 3))
