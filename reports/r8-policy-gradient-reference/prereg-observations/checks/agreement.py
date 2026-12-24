"""The agreement gate of the registration, run in planning with other random streams: do the unbiased score estimates average to the computed gradient?

us-sectors training sessions, H = 21, starting policies of seed 1. In each batch of 2,000 rollouts: (score estimate - separate computed estimate from 2,000
windows) projected on a reference g, over |g|^2. Its mean is zero for a correct implementation whatever the error of g. `independent` is the leave-one-out form.
Also: the gradient of the mean-action return against central finite differences. usage: agreement.py <flat|shared> <batches>
"""
import json, os, sys, time
import numpy as np, torch
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import runs
from lib import Actor, Market, flat_grad, group_advantage, rollout
from p1_gradients_fn import reference
net, n = sys.argv[1], int(sys.argv[2]); m = Market(runs.base, runs.FEE); T, B = 21, 2000; out = {}
torch.manual_seed(1); a = Actor(m.obs_size, m.n)
if net == "shared": torch.manual_seed(1); a.net = runs.Shared(m.n)
torch.manual_seed(5); g = reference(m, a, T, 8); sq = (g @ g).item()
def computed(rng): a.zero_grad(); rollout(m, a, rng.choice(m.starts(T), B), T, grad=True)["rew"].sum(1).mean().backward(); return flat_grad(a)
def score(kind, rng):
    s = rng.choice(m.starts(T), B) if kind == "independent" else np.repeat(rng.choice(m.starts(T), B // 8), 8)
    ro = rollout(m, a, s, T); adv = group_advantage(ro["rew"], *((1, B, "loo") if kind == "independent" else (B // 8, 8, "loo" if kind == "rloo" else "rtg")))
    a.zero_grad(); (a.dist(ro["obs"]).log_prob(ro["act"]) * adv).sum(1).mean().backward(); return flat_grad(a)
for kind in ("independent", "rloo", "rtg"):
    torch.manual_seed(31); rng = np.random.default_rng(31); t0 = time.process_time(); z = np.array([((score(kind, rng) - computed(rng)) @ g).item() / sq for _ in range(n)])
    out[kind] = {"batches": n, "mean": round(float(z.mean()), 4), "se": round(float(z.std(ddof=1) / n ** .5), 4), "passes": bool(abs(z.mean()) <= 3 * z.std(ddof=1) / n ** .5 and z.std(ddof=1) / n ** .5 <= .1), "cpu_seconds": round(time.process_time() - t0)}; print(net, kind, out[kind], flush=True)
s = m.starts(T)[::200]; a.zero_grad(); rollout(m, a, s, T, mode="mean", grad=True)["rew"].sum(1).mean().backward(); v = flat_grad(a); d = torch.randn(len(v), generator=torch.Generator().manual_seed(1)); d /= d.norm(); ps = list(a.net.parameters()); w = torch.nn.utils.parameters_to_vector(ps).detach().clone(); val = []
for sign in (1, -1): torch.nn.utils.vector_to_parameters(w + sign * 1e-5 * d, ps); val.append(rollout(m, a, s, T, mode="mean")["rew"].sum(1).mean().item())
fd = (val[0] - val[1]) / 2e-5; out["finite difference, relative error"] = float("%.2g" % abs(fd / (v @ d).item() - 1)); print(net, out["finite difference, relative error"], flush=True)
json.dump(out, open(os.path.join(os.path.dirname(os.path.abspath(__file__)), f"agreement_{net}.json"), "w"), indent=1)
