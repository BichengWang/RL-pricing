"""P0-P2: account check, market share of return variance, gradient quality at fixed policies. Training sessions only."""
import json, os, sys, time
import numpy as np, torch
from lib import Actor, LOOKBACK, Market, check_account, flat_grad, group_advantage, planted, rollout
from rl.bench.data import load_task_data
from rl.bench.tasks import get_task

out = {}
def train_panel(tid):
    task = get_task(tid); d = load_task_data(task, cache_dir=os.environ["RL_PRICING_DATA"])
    return d.rows(0, d.index_of(task.validation_start)), task
panels = {t: train_panel(t) for t in ("us-sectors", "us-multi-asset")}
for t, (d, task) in panels.items():
    out[t] = {"train": [str(d.dates[0]), str(d.dates[-1])], "sessions": len(d), "account_error": check_account(d, task.transaction_cost)}
pl = planted(panels["us-sectors"][0], 0.05, 0)
out["planted_account_error"] = check_account(pl, 0.0005)
print(json.dumps(out, indent=1), flush=True)

def share(market, actor, T, windows=300, G=8):
    rng = np.random.default_rng(0); torch.manual_seed(0)
    s = np.repeat(rng.choice(market.starts(T), windows), G)
    r = rollout(market, actor, s, T)["rew"].sum(1).reshape(windows, G)
    within, total = r.var(1, unbiased=True).mean().item(), r.var(unbiased=True).item()
    return 1 - within / total
for t, (d, task) in panels.items():
    m = Market(d, task.transaction_cost); torch.manual_seed(1); a = Actor(m.obs_size, m.n)
    out[t]["market_share"] = {T: round(share(m, a, T), 4) for T in (1, 21, 63, 252)}
    print(t, "market share of return variance by horizon", out[t]["market_share"], flush=True)

def policies(market, T):
    """An untrained policy and one after 300 exact-gradient steps on the training windows."""
    torch.manual_seed(1); a0 = Actor(market.obs_size, market.n, value=False)
    import copy; a1 = copy.deepcopy(a0); opt = torch.optim.Adam(a1.net.parameters(), 1e-3); rng = np.random.default_rng(5)
    for _ in range(300):
        opt.zero_grad(); (-rollout(market, a1, rng.choice(market.starts(T), 32), T, grad=True)["rew"].sum(1).mean()).backward(); opt.step()
    return {"initial": a0, "trained": a1}

def reference(market, actor, T, reps=4):
    """Pathwise gradient of the stochastic objective averaged over every training window."""
    total, n = 0, 0
    starts = np.tile(market.starts(T), reps)
    for chunk in np.array_split(starts, max(1, len(starts) // 512)):
        actor.zero_grad(); rollout(market, actor, chunk, T, grad=True)["rew"].sum(1).sum().backward()
        total, n = total + flat_grad(actor), n + len(chunk)
    return total / n

def critic(market, actor, T, rounds=150):
    """Best case for a critic: a value network fitted to the reward-to-go of this very policy on 150k fresh steps."""
    v = Actor(market.obs_size, market.n, value=True).value; opt = torch.optim.Adam(v.parameters(), 1e-3); rng = np.random.default_rng(9)
    for i in range(rounds):
        ro = rollout(market, actor, rng.choice(market.starts(T), max(1, 1000 // T)), T)
        togo = ro["rew"].flip(1).cumsum(1).flip(1) * 100
        for _ in range(8):
            loss = ((v(ro["obs"]).squeeze(-1) - togo) ** 2).mean(); opt.zero_grad(); loss.backward(); opt.step()
    ro = rollout(market, actor, rng.choice(market.starts(T), 400), T); togo = ro["rew"].flip(1).cumsum(1).flip(1) * 100
    with torch.no_grad(): ev = 1 - ((v(ro["obs"]).squeeze(-1) - togo).var() / togo.var()).item()
    return v, ev

def estimate(market, actor, v, T, kind, rng, traj=16, G=8):
    B = traj
    if kind == "pathwise": s = rng.choice(market.starts(T), B)
    elif kind in ("raw", "pooled", "gae"): s = rng.choice(market.starts(T), B)
    else: s = np.repeat(rng.choice(market.starts(T), B // G), G)
    actor.zero_grad()
    if kind == "pathwise":
        rollout(market, actor, s, T, grad=True)["rew"].sum(1).mean().backward(); return flat_grad(actor)
    ro = rollout(market, actor, s, T)
    if kind == "gae":
        with torch.no_grad(): val = v(ro["obs"]).squeeze(-1) / 100
        nxt = torch.cat([val[:, 1:], torch.zeros(B, 1)], 1); delta = ro["rew"] + nxt - val; adv = torch.zeros_like(delta); g = 0
        for k in reversed(range(T)): g = delta[:, k] + 0.95 * g; adv[:, k] = g
    elif kind in ("raw", "pooled"): adv = group_advantage(ro["rew"], 1, B, kind)
    else: adv = group_advantage(ro["rew"], B // G, G, kind)
    (actor.dist(ro["obs"]).log_prob(ro["act"]) * adv).sum(1).mean().backward(); return flat_grad(actor)

KINDS = ("raw", "pooled", "gae", "loo", "zscore", "rtg", "pathwise")
out["gradients"] = {}
for t, (d, task) in list(panels.items())[:1]:
    m = Market(d, task.transaction_cost)
    for T in (1, 21, 63):
        for name, a in policies(m, T).items():
            t0 = time.time(); ref = reference(m, a, T); check = reference(m, a, T, 1); torch.manual_seed(3); v, ev = critic(m, a, T)
            row = {"critic_explained_variance": round(ev, 3), "reference_cos_check": round(torch.cosine_similarity(ref, check, 0).item(), 4)}
            for k in KINDS:
                torch.manual_seed(7); rng = np.random.default_rng(7)
                g = torch.stack([estimate(m, a, v, T, k, rng) for _ in range(200)])
                cos = torch.nn.functional.cosine_similarity(g, ref[None], 1); mean = g.mean(0)
                noise = ((g - mean) ** 2).sum(1).mean().item(); signal = (mean @ ref / ref.norm()).item() ** 2
                row[k] = {"cos": round(cos.mean().item(), 3), "noise_to_signal": float("%.3g" % (noise / max(signal, 1e-30))), "cos_of_mean": round(torch.cosine_similarity(mean, ref, 0).item(), 3)}
            out["gradients"][f"{t}|T={T}|{name}"] = row
            print(f"T={T} {name} ({time.time()-t0:.0f}s) critic EV {ev:.3f} ref-check {row['reference_cos_check']}", {k: (row[k]["cos"], row[k]["noise_to_signal"]) for k in KINDS}, flush=True)
json.dump(out, open("p1.json", "w"), indent=1)
