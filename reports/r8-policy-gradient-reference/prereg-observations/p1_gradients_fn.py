import numpy as np, torch
from lib import Actor, flat_grad, rollout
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

