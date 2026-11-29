"""DSR of v1's DDPG 1.384265 under Var-1 to Var-4 (R7 registration, section 7.4), raw and floored at 1/T (rl/bench/leaderboard.py:242)."""
import math
from statistics import NormalDist
import numpy as np
N_ = NormalDist(); G = 0.5772156649015329; T = 504
once = {  # 20 valid once-trained session Sharpe ratios, sessions S1-S6 of run_inventory.tsv (stored 2021 outputs)
 "S1": [0.418237, 1.380355, 0.639372, 0.786237, 1.499526],
 "S2": [1.686867, 1.487889, 1.203971, 1.139264, 1.514906],
 "S3": [0.932570, 0.782907], "S4": [1.27], "S5": [1.01, 1.01],
 "S6": [0.821682, 1.094789, 1.384265, 1.368851, 1.326743]}
v4 = np.array([x for v in once.values() for x in v]); assert v4.size == 20
v3 = np.array([1.380355, 1.487889, 1.27, 1.384265])
r0b_ddpg = np.array([1.2423, 0.9841, 1.1055, 1.1816, 0.8012])
V = {"Var-1 = 1/T": 1 / T, "Var-2 R0 B DDPG seeds": r0b_ddpg.var(ddof=1) / 252,
     "Var-3 DDPG sessions": v3.var(ddof=1) / 252, "Var-4 all 20 once-trained": v4.var(ddof=1) / 252}
sr = 1.384265 / math.sqrt(252)
def dsr(n, var):
    sr0 = 0.0 if n == 1 else math.sqrt(var) * ((1 - G) * N_.inv_cdf(1 - 1 / n) + G * N_.inv_cdf(1 - 1 / (n * math.e)))
    return N_.cdf((sr - sr0) * math.sqrt(T - 1))  # normal moments: denominator 1 - 0 + (3-1)/4 sr^2
grid = [1, 2, 3, 4, 5, 7, 10, 15, 21, 30, 46, 50, 100]
print(f"annual sd: Var-2 {r0b_ddpg.std(ddof=1):.4f}  Var-3 {v3.std(ddof=1):.4f}  Var-4 {v4.std(ddof=1):.4f}")
for k, var in V.items():
    fl = max(var, 1 / T)
    raw = [dsr(n, var) for n in grid]; flo = [dsr(n, fl) for n in grid]
    be = next((n for n in range(1, 100001) if dsr(n, var) < 0.95), None)
    print(f"{k:25s} V {var:.3e} ({var*T:.4f} x 1/T)  raw break-even N {be}")
    print("   raw    " + " ".join(f"{n}:{d:.3f}" for n, d in zip(grid, raw)))
    print("   floored" + " ".join(f" {n}:{d:.3f}" for n, d in zip(grid, flo)))
