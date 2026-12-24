"""Mechanics of the industry panel, on sessions before 1955 only. No growth, return or Sharpe ratio of any policy is printed or stored.

1. The 11 features are finite on a panel with open = high = low = close and constant volume.
2. In the benchmark's engine an order decided at the close of t earns nothing on t + 1 and first earns the return of t + 2.
3. The batched account equals PortfolioEnv on this panel.
4. Seconds for one fit and for scoring one checkpoint, by arm and network.
"""
import json, os, re, sys, time
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import runs
from lib import Actor, Market, check_account
from rl.bench.engine import simulate
from rl.bench.features import LOOKBACK
from rl.bench.market import MarketData
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); days, rows = [], []; text = open(os.path.join(ROOT, "french/12_Industry_Portfolios_Daily.csv"), errors="replace").read().split("Average Equal Weighted")[0].split("\n")
for line in text:
    p = [x.strip() for x in line.split(",")]
    if re.fullmatch(r"\d{8}", p[0] or "") and p[0] < "19550101": days.append(p[0]); rows.append([float(x) / 100 for x in p[1:]])
names = [x.strip() for x in next(l for l in text if l.strip().startswith(",") and "NoDur" in l).split(",")[1:]]
x = np.array(rows); c = 100 * np.cumprod(1 + x, 0); d = MarketData(np.array([f"{a[:4]}-{a[4:6]}-{a[6:]}" for a in days], dtype="datetime64[D]"), tuple(names), c.copy(), c.copy(), c.copy(), c, np.ones_like(c)); m = Market(d, 0.0005)
out = {"sessions": len(d), "first": str(d.dates[0]), "last": str(d.dates[-1]), "assets": len(names), "sha256": d.sha256(), "features finite after the lookback": bool(np.isfinite(m.features[LOOKBACK - 1:].numpy()).all())}
w = np.zeros(12); w[3] = 1.0; b = simulate(d, lambda view: w if len(view.history) == 501 else None, 501, 0.0, stop=506)      # one order, decided at the close of row 500
out["order decided at row 500, no fee: earned on rows 501 to 505 equals asset return on row"] = [("none" if abs(r) < 1e-15 else 500 + k if abs(r - x[500 + k, 3]) < 1e-12 else "?") for k, r in enumerate(b.returns, 1)]
out["largest difference from PortfolioEnv"] = check_account(d, 0.0005); print(json.dumps(out, indent=1), flush=True)
for net in ("flat", "shared"):
    for arm in ("ppo", "grpo", "path"):
        t0 = time.time(); a, _ = runs.fit(arm, net, 2, 999, m); t1 = time.time(); short = Market(d.rows(len(d) - 955, len(d)), 0.0005); t2 = time.time(); runs.evaluate(short, lambda o, t, h: a.mean(o)[:, :-1], chunk=755); out[f"{net} {arm} seconds"] = {"fit": round(t1 - t0, 1), "score 755 sessions": round(time.time() - t2, 3)}; print(net, arm, out[f"{net} {arm} seconds"], flush=True)
json.dump(out, open(os.path.join(ROOT, "checks/industry_panel.json"), "w"), indent=1)
