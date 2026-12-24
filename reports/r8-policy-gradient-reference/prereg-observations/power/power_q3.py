"""Smallest differences of the Q3 contrasts, from the spreads over three pilot seeds. Paired t test, 40 seeds.

Holm rejects a hypothesis whenever its p-value is below 5%/10, whatever the other nine are, so power at 0.5% is a lower bound on the registered family's.
Prints the difference found with 80% power at 0.5% and the 95% half interval, for the pilot spread and for 1.5 times it.
"""
import json, os
import numpy as np
from scipy import stats
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); n, nu = 40, 39
P = {(r["net"], r["arm"], r["seed"]): 100 * r["test"] for r in map(json.loads, open(os.path.join(ROOT, "runs.jsonl"))) if r["arm"] != "rule" and r["ic"] == .1 and r["sessions"] == 4025}
power = lambda d, sd, a: float(stats.nct.sf(stats.t.ppf(1 - a / 2, nu), nu, d / (sd / n ** .5)) + stats.nct.cdf(-stats.t.ppf(1 - a / 2, nu), nu, d / (sd / n ** .5)))
def smallest(sd, a=.005, goal=.8):
    lo, hi = 0., 1.2 * sd      # scipy returns nonsense for very large noncentralities; at 1.2 spreads power is above 0.999
    assert power(hi, sd, a) > .999
    for _ in range(60): mid = (lo + hi) / 2; lo, hi = (lo, mid) if power(mid, sd, a) > goal else (mid, hi)
    return hi
out = []
for a, b in (("grpo", "ppo"), ("rloo", "pooled"), ("gspo", "grpo"), ("path", "ppo"), ("path", "grpo")):
    for net in ("mlp", "shared"):
        d = np.array([P[net, a, s] - P[net, b, s] for s in range(3)]); sd = float(d.std(ddof=1))
        out.append({"contrast": f"{a} - {b}", "network": net, "mean": round(float(d.mean()), 1), "sd": round(sd, 1), "smallest": round(smallest(sd), 1), "smallest_1.5": round(smallest(1.5 * sd), 1), "half_interval": round(float(stats.t.ppf(.975, nu)) * sd / n ** .5, 1), "half_interval_1.5": round(1.5 * float(stats.t.ppf(.975, nu)) * sd / n ** .5, 1)}); print(out[-1])
rng = np.random.default_rng(1); sd = 5.0; x = rng.normal(smallest(sd), sd, (400_000, n)); t = x.mean(1) / (x.std(1, ddof=1) / n ** .5); print("check: at the difference found for a spread of 5 (%.2f), simulated power is %.3f" % (smallest(sd), (abs(t) > stats.t.ppf(1 - .0025, nu)).mean()))
json.dump(out, open(os.path.join(ROOT, "power/q3.json"), "w"), indent=1)
