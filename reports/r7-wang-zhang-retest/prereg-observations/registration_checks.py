"""Checks of the A0 registration made on 2026-11-23, from committed records only.

Usage: python registration_checks.py <repository root>

Reads R0's committed records and the 2021 notebooks in git history. Writes
nothing; prints one block per check. Trains nothing and runs no backtest.
Uses numpy, the standard library and rl.bench.scoring (PYTHONPATH = the
repository root). No line of the output depends on timing.
"""
import json
import math
import re
import subprocess
import sys
from pathlib import Path
from statistics import NormalDist

import numpy as np

from rl.bench import scoring

ROOT = Path(sys.argv[1])
R0 = ROOT / "reports/r0-wang-zhang-2026/evidence"
AGENTS = ["a2c", "ppo", "ddpg", "td3", "sac"]
SETUPS = {"A": "share-rule", "B": "share-no-rule", "C": "benchmark"}
SUMMARY = json.loads((R0 / "summary.json").read_text())
PER_SETUP = SUMMARY["per_setup"]


def git(*args):
    return subprocess.run(["git", "-C", str(ROOT), *args], capture_output=True, check=True).stdout


def notebook(blob):
    return json.loads(git("cat-file", "blob", blob))


def outputs(cell):
    parts = []
    for out in cell.get("outputs", []) or []:
        if "text" in out:
            parts.append("".join(out["text"]))
        for kind in ("text/plain", "text/html"):
            if kind in out.get("data", {}):
                parts.append("".join(out["data"][kind]))
    text = re.sub(r"<[^>]+>", " ", "\n".join(parts))
    return re.sub(r"\s+", " ", text)


def daily(values):
    v = np.asarray(values, float)
    return v[1:] / v[:-1] - 1.0


print("== C1 Friedman test of a common seed effect (agents as blocks, seeds as treatments, chi2 with 4 df)")
for label, key in SETUPS.items():
    line = []
    for metric in ("sharpe", "annual_return"):
        x = np.array([PER_SETUP[key][a][metric]["values"] for a in AGENTS])
        ranks = np.array([np.argsort(np.argsort(row)) + 1 for row in x], float)
        ties = any(len(set(row)) < row.size for row in x)
        b, k = x.shape
        chi2 = 12.0 / (b * k * (k + 1)) * float((ranks.sum(axis=0) ** 2).sum()) - 3 * b * (k + 1)
        p = math.exp(-chi2 / 2) * (1 + chi2 / 2)
        line.append(f"{metric} ranks chi2 {chi2:.2f} p {p:.6f} ties {ties}")
    print(f"  {label}: " + "; ".join(line))

print("\n== C2 best seed per agent in setup A (index of the largest per-seed value)")
for a in AGENTS:
    s = PER_SETUP["share-rule"][a]["sharpe"]["values"]
    r = PER_SETUP["share-rule"][a]["annual_return"]["values"]
    print(f"  {a:4s} Sharpe: seed {s.index(max(s))} ({max(s):.4f}); annual return: seed {r.index(max(r))} ({max(r):.4f})")

print("\n== C3 Jobson-Korkie statistic with Memmel's correction, SAC in setup B (seed-averaged series) against 1/N")
equity = json.loads((R0 / "paper-2021-share-env-equity.json").read_text())
sac_b = np.mean([daily(r["equity"]) for r in equity["runs"] if not r["turbulence_rule"] and r["agent"] == "sac"], axis=0)
one_n = daily(equity["equal_weight_buy_and_hold"])
for ddof in (1, 0):
    sa, sb = sac_b.mean() / sac_b.std(ddof=ddof), one_n.mean() / one_n.std(ddof=ddof)
    rho, t = float(np.corrcoef(sac_b, one_n)[0, 1]), sac_b.size
    theta = 2 - 2 * rho + 0.5 * (sa ** 2 + sb ** 2 - 2 * sa * sb * rho ** 2)
    z = (sa - sb) / math.sqrt(theta / t)
    print(f"  ddof {ddof}: T {t}  rho {rho:.4f}  z {z:.4f}  one-sided p {1 - NormalDist().cdf(z):.4f}")

print("\n== C4 R0's test (rl.bench.scoring.sharpe_difference), SAC in setup B, block 8, generator seed 0")
for n_boot in (2000, 20000):
    delta, p = scoring.sharpe_difference(sac_b, one_n, 252, n_boot=n_boot, block=8, seed=0)
    print(f"  B {n_boot}: delta {delta:.4f}  p {p:.6f} = {round(p * (n_boot + 1))}/{n_boot + 1}")
print(f"  1/N in setups A and B: annual return {np.prod(1 + one_n) ** (252 / one_n.size) - 1:.4f}, "
      f"Sharpe {math.sqrt(252) * one_n.mean() / one_n.std(ddof=1):.4f}")

print("\n== C5 stored DDPG (retrained) performance blocks: every distinct blob of the two paths, reachable from HEAD")
paths = ["rl_portfolio_trading_phase2.ipynb", ".ipynb_checkpoints/rl_portfolio_trading_phase2-checkpoint.ipynb"]
where = {}
for path in paths:
    for commit in git("log", "--format=%h", "HEAD", "--", path).decode().split():
        try:
            blob = git("rev-parse", f"{commit}:{path}").decode().strip()
        except subprocess.CalledProcessError:
            continue
        where.setdefault(blob, set()).add(path)
print(f"  distinct blobs over both paths: {len(where)}")
found = []
for blob in sorted(where):
    try:
        cells = notebook(blob)["cells"]
    except (json.JSONDecodeError, KeyError):
        continue
    for i, cell in enumerate(cells):
        text = outputs(cell)
        if re.search(r"Annual return\s+(29\.823%|0\.29823)", text):
            mdd = re.search(r"Max drawdown\s+(-?[0-9.]+%?)", text)
            found.append((blob, i, mdd.group(1) if mdd else "?"))
for blob, i, mdd in found:
    kind = "notebook path" if paths[0] in where[blob] else "checkpoint path only"
    print(f"  {blob} cell {i}: max drawdown {mdd} ({kind})")
print(f"  blobs with an annual return of 29.823%: {len({b for b, _, _ in found})}")

print("\n== C6 trained-once evaluation values with six decimals (Table 4 session)")
for commit, path, cell in (("848a611", "rl_portfolio_trading.ipynb", 51), ("2c4428f", "rl_portfolio_trading.ipynb", 51)):
    blob = git("rev-parse", f"{commit}:{path}").decode().strip()
    text = outputs(notebook(blob)["cells"][cell])
    rows = re.findall(r"evaluation_(\w+) performance backtest: Annual return (\S+) Cumulative returns (\S+) "
                      r"Annual volatility \S+ Sharpe ratio (\S+)", text)
    print(f"  {commit}:{path} cell {cell}: " + "; ".join(f"{a} {ar} / {cr} / {sr}" for a, ar, cr, sr in rows))
for cell in (61, 62):
    blob = git("rev-parse", "848a611:rl_portfolio_trading.ipynb").decode().strip()
    text = outputs(notebook(blob)["cells"][cell])
    ar, sr = re.search(r"Annual return\s+(\S+)", text), re.search(r"Sharpe ratio\s+(\S+)", text)
    print(f"  848a611 cell {cell} tear sheet: annual return {ar.group(1)}, Sharpe ratio {sr.group(1)}")

print("\n== C7 SPY baseline (848a611:rl_portfolio_trading.ipynb cell 52) and the 2021 README line")
cell = notebook(git("rev-parse", "848a611:rl_portfolio_trading.ipynb").decode().strip())["cells"][52]
source = "".join(cell.get("source", []))
print(f"  calls get_baseline(ticker=\"SPY\", ...): {source.count('get_baseline(ticker=' + chr(34) + 'SPY' + chr(34))} times")
evaluation = outputs(cell).split("Evaluation Period Perf")[-1]
for name in ("Annual return", "Cumulative returns", "Sharpe ratio", "Max drawdown", "Skew", "Kurtosis"):
    m = re.search(name + r"\s+(\S+)", evaluation)
    print(f"  evaluation {name}: {m.group(1) if m else '?'}")
print(f"  2c4428f:README.md line 2: {git('show', '2c4428f:README.md').decode().splitlines()[1]!r}")

print("\n== C8 one-pass DDPG and TD3 (0384ee7:rl_portfolio_trading_phase2.ipynb)")
cells = notebook(git("rev-parse", "0384ee7:rl_portfolio_trading_phase2.ipynb").decode().strip())["cells"]
for i in (33, 34):
    src = "".join(cells[i].get("source", []))
    print(f"  cell {i}: total_timesteps=1 in source: {'total_timesteps=1' in src}")
for i in (44, 45):
    text = outputs(cells[i])
    ar, sr = re.search(r"Annual return\s+(\S+)", text), re.search(r"Sharpe ratio\s+(\S+)", text)
    print(f"  cell {i} tear sheet: annual return {ar.group(1)}, Sharpe ratio {sr.group(1)}")

print("\n== C9 80-step SAC trial (aff8a54:FinRL_stock_trading_NeurIPS_2018.ipynb)")
blob = git("rev-parse", "aff8a54:FinRL_stock_trading_NeurIPS_2018.ipynb").decode().strip()
cells = notebook(blob)["cells"]
print(f"  blob {blob}")
print(f"  cell 55: total_timesteps=80 in source: {'total_timesteps=80' in ''.join(cells[55].get('source', []))}")
text = outputs(cells[74])
for name in ("Annual return", "Sharpe ratio", "Max drawdown"):
    m = re.search(name + r"\s+(\S+)", text)
    print(f"  cell 74 tear sheet: {name} {m.group(1) if m else '?'}")
