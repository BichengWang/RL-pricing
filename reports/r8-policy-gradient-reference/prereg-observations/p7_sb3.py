"""P7: the repository's shipped PPO entrant (Stable-Baselines3, submissions/ppo) on the planted markets."""
import json, sys, time, logging
import numpy as np, torch
from runs import base, evaluate, hold, FEE
from lib import Market, planted
from rl.bench.policies.sb3 import SB3Policy
torch.set_default_dtype(torch.float32)
ic, seed, n = float(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3]); algo = sys.argv[4] if len(sys.argv) > 4 else "ppo"
p = json.load(open("repo/submissions/%s/submission.json" % algo))["params"]
h = planted(base, ic, 1000 + seed, sessions=n + 756); t0 = time.time()
pol = SB3Policy(**p, transaction_cost=FEE); pol.fit(h, h.dates[n], seed); sec = time.time() - t0
torch.set_default_dtype(torch.float64); torch.set_num_threads(1)
def act(obs, t, held):
    x = obs
    for layer in pol.actor.layers:
        x = torch.tanh(x) if layer == "tanh" else torch.relu(x) if layer == "relu" else x @ torch.from_numpy(layer[0].T.copy()) + torch.from_numpy(layer[1].copy())
    return torch.softmax(x.clamp(-5, 5), 1)[:, :-1]
train, test = Market(h.rows(0, n), FEE), Market(planted(base, ic, 5000 + seed, sessions=20000), FEE)
a, b, c, d = (evaluate(m, f) for m, f in ((train, act), (train, hold), (test, act), (test, hold)))
print(json.dumps({"arm": "sb3-" + algo, "ic": ic, "seed": seed, "sessions": n, "seconds": round(sec), "best_step": pol.best_step, "train_excess": a[0] - b[0], "test_excess": c[0] - d[0], "turnover": c[1]}))
