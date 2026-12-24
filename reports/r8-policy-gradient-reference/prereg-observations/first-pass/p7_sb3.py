"""P7: the repository's shipped PPO entrant (Stable-Baselines3, submissions/ppo) on the planted markets."""
import json, sys, time, logging
import numpy as np, torch
from p3_learning import base, evaluate, equal, FEE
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
train, test = Market(h.rows(0, n), FEE), Market(planted(base, ic, 5000, sessions=20000), FEE)
a, b, c, d = (evaluate(m, f, 400) for m, f in ((train, act), (train, equal), (test, act), (test, equal)))
print(json.dumps({"arm": "sb3-" + algo, "ic": ic, "seed": seed, "sessions": n, "seconds": round(sec), "best_step": pol.best_step, "train_excess": a["growth"] - b["growth"], "test_excess": c["growth"] - d["growth"], "turnover": c["turnover"]}))
