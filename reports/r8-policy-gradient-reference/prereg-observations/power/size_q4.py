"""Why does the test of power_q4_auto.py reject too often when nothing is true? Distribution of its t statistic under the null, by block length, without the bootstrap,
and for calmer source data. usage: size_q4.py <first> <count>"""
import json, math, os, sys
import numpy as np
sys.argv, args = [sys.argv[0], os.devnull], sys.argv[1:]
src = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "power_q4_auto.py")).read().split("rng = np.random.default_rng(0); a, b = pair")[0]; exec(src)
from scipy.signal import lfilter
FULL = X
def fast_panel(rng, n, X):
    new = rng.random(n) < 1 / 63; new[0] = True; jump = rng.integers(len(X), size=n); start = np.maximum.accumulate(np.where(new, np.arange(n), 0)); return X[(jump[start] + np.arange(n) - start) % len(X)]
def fast_tilt(rng, x):
    e = rng.standard_normal(x.shape); e[0] /= math.sqrt(1 - .98 ** 2); h = lfilter([1], [1, -.98], e, axis=0); h -= h.mean(1, keepdims=True); return (h * x).sum(1)
def tstat(a, b, k):
    y = np.column_stack((a, b, a * a, b * b)); d, g = moments(y); L = T // k; z = (y[:L * k].reshape(L, k, 4).mean(1) - y.mean(0)) * k ** .5; return d / math.sqrt(g @ (z.T @ z / L) @ g / T)
first, count = map(int, args); out = {}
for name, X in (("1926-1962", FULL), ("1946-1962", FULL[-4360:])):
    for rho in (.95, .99):
        big = np.random.default_rng(99); x = fast_panel(big, 400_000, X); m = x.mean(1); u, w = fast_tilt(big, x), fast_tilt(big, x); lo, hi = 0., 1.
        for _ in range(40): mid = (lo + hi) / 2; lo, hi = (mid, hi) if np.corrcoef(m + mid * u, m + mid * w)[0, 1] > rho else (lo, mid)
        t = {k: [] for k in (1, 5, 21, 63, "auto")}; auto = []
        for i in range(first, first + count):
            r = np.random.default_rng([11, i, int(1000 * rho)]); x = fast_panel(r, T, X); m = x.mean(1); a, b = m + lo * fast_tilt(r, x), m + lo * fast_tilt(r, x)
            for k in (1, 5, 21, 63): t[k].append(tstat(a, b, k))
            y = np.column_stack((a, b, a * a, b * b)); _, g = moments(y); k = pw_block_length(g @ (y - y.mean(0)).T)[1]; auto.append(k); t["auto"].append(tstat(a, b, k))
        for k, v in t.items(): v = np.array(v); print(name, rho, "block", k, "sd of t %.3f  P(|t|>1.96) %.3f  P(|t|>2.58) %.3f" % (v.std(), (abs(v) > 1.96).mean(), (abs(v) > 2.576).mean()), ("median auto block %d" % np.median(auto)) if k == "auto" else "", flush=True)
