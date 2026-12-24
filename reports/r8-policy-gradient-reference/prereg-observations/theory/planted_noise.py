"""Noise multiples of the arms on the pilots' own training markets and networks: at the start, after the returns-to-go arm and after the computed
gradient. usage: planted_noise.py <net> <ic> <seed>. One JSON line per policy."""
import json, os, sys
import numpy as np, torch
from torch import nn
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from lib import Actor, Market, flat_grad, group_advantage, planted, rollout
from p1_gradients_fn import reference
import runs
net, ic, seed = sys.argv[1], float(sys.argv[2]), int(sys.argv[3]); T, G, B = 21, 8, 16
m = Market(planted(runs.base, ic, 1000 + seed, sessions=4025), runs.FEE)
def start():
    torch.manual_seed(seed); a = Actor(m.obs_size, m.n)
    if net == "shared": torch.manual_seed(seed); a.net = runs.Shared(m.n)
    return a
def fit_critic(a):
    v = Actor(m.obs_size, m.n, value=True).value; opt = torch.optim.Adam(v.parameters(), 1e-3); rng = np.random.default_rng(9)
    for _ in range(150):
        ro = rollout(m, a, rng.choice(m.starts(T), 48), T); y = ro["rew"].flip(1).cumsum(1).flip(1) * 100
        for _ in range(8): loss = ((v(ro["obs"]).squeeze(-1) - y) ** 2).mean(); opt.zero_grad(); loss.backward(); opt.step()
    return v
def grad(a, v, kind, rng):
    s = rng.choice(m.starts(T), B) if kind in ("path", "pooled", "ppo") else np.repeat(rng.choice(m.starts(T), B // G), G); a.zero_grad()
    if kind == "path": rollout(m, a, s, T, grad=True)["rew"].sum(1).mean().backward(); return flat_grad(a)
    ro = rollout(m, a, s, T)
    if kind == "ppo":
        with torch.no_grad(): val = v(ro["obs"]).squeeze(-1) / 100
        nv = torch.cat([val[:, 1:], torch.zeros(B, 1)], 1); delta = ro["rew"] + nv - val; adv = torch.zeros_like(delta); g = 0
        for k in reversed(range(T)): g = delta[:, k] + 0.95 * g; adv[:, k] = g
    else: adv = group_advantage(ro["rew"], *((1, B, "loo") if kind == "pooled" else (B // G, G, {"rloo": "loo", "rtg": "rtg"}[kind])))
    (a.dist(ro["obs"]).log_prob(ro["act"]) * adv).sum(1).mean().backward(); return flat_grad(a)
for stage, a in (("start", start()), ("rtg", runs.fit("rtg", net, 2, seed, m)[0]), ("path", runs.fit("path", net, 2, seed, m)[0])):
    ref = reference(m, a, T, 8); torch.manual_seed(3); v = fit_critic(a); row = {"net": net, "ic": ic, "seed": seed, "stage": stage}
    for k in ("path", "rtg", "rloo", "ppo", "pooled"):
        torch.manual_seed(11); rng = np.random.default_rng(11); e = torch.stack([((grad(a, v, k, rng) - ref) ** 2).sum() for _ in range(300)]) * B; row[k] = float(e.mean()); row[k + "_se"] = float(e.std() / 300 ** .5)
    al = a.alpha(rollout(m, a, m.starts(T)[::40], T)["obs"]); row["concentration"] = float(al.sum(-1).median()); print(json.dumps(row), flush=True)
