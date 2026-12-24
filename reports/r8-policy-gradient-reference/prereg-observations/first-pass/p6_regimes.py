"""P3: learning on planted markets with a known signal, scored on a fresh long draw of the same generator.

usage: p3_learning.py <ic> <seed> <out.jsonl>     every arm x learning rate at one signal strength and seed
Ten checkpoints per fit; "selected" is the one with the best net Sharpe on a 756-session validation draw (the lab's rule).
"""
import copy, json, os, sys, time
import numpy as np, torch
from lib import Actor, Market, check_account, group_advantage, planted, rollout, step
from rl.bench.data import load_task_data
from rl.bench.tasks import get_task

FEE, T, G, GROUPS, EPOCHS, CHECKS = 0.0005, 21, 8, int(os.environ.get("GROUPS_N", "2")), 4, 10
BUDGET = 100_000 * GROUPS
NET, SESSIONS = os.environ.get("NET", "mlp"), int(os.environ.get("SESSIONS", "4025"))
ARMS = os.environ.get("ARMS", "ppo pooled rloo grpo gspo rtg path path_mean").split()
LRS = [float(x) for x in os.environ.get("LRS", "3e-4 1e-3 3e-3").split()]
task = get_task("us-sectors"); d = load_task_data(task, cache_dir=os.environ["RL_PRICING_DATA"]); base = d.rows(0, d.index_of(task.validation_start))

@torch.no_grad()
def evaluate(market, policy, chunk):
    """Annualised log growth, Sharpe and turnover, the panel cut into parallel chunks that each start in cash."""
    s0 = np.arange(market.first, len(market.data) - chunk + 1, chunk); t = torch.as_tensor(s0); held = torch.zeros(len(s0), market.n); rs, turn = [], 0.0
    for k in range(chunk):
        obs = torch.cat([market.features[t - 1 + k], held, 1 - held.sum(1, keepdim=True)], 1); w = policy(obs, t - 1 + k, held)
        turn += (w - held).abs().sum(1).mean().item(); r, held = step(market, t + k, held, w); rs.append(r)
    r = torch.cat(rs); return {"growth": 252 * r.mean().item(), "sharpe": (252 ** .5 * r.mean() / r.std()).item(), "turnover": 252 * turn / chunk}

equal = lambda obs, t, held: torch.full_like(held, 1 / held.shape[1])
def z_of(market):
    c = torch.log(torch.from_numpy(market.data.close.copy())); past = torch.zeros_like(c); past[5:] = c[5:] - c[:-5]
    return -(past - past.mean(1, keepdim=True)) / past.std(1, unbiased=False, keepdim=True).clamp_min(1e-12)
def rule(z, tau, speed):
    def f(obs, t, held):
        w = torch.softmax(z[t] * tau, 1); return torch.where(held.sum(1, keepdim=True) > 0, held + speed * (w - held), w)
    return f
def oracle(ic, test):
    tune = Market(planted(base, ic, 7000, sessions=12000), FEE); zt = z_of(tune)
    grid = [(tau, sp) for tau in (0, .25, .5, 1, 2, 4, 8) for sp in (.05, .1, .2, .4, .7, 1.0)]
    best = max(grid, key=lambda p: evaluate(tune, rule(zt, *p), 400)["growth"]); return best, evaluate(test, rule(z_of(test), *best), 400)

class Shared(torch.nn.Module):
    """One scorer applied to every asset (its own features, their cross-sectional means, its weight, cash) and one for cash."""
    def __init__(self, n, hidden=64):
        super().__init__(); self.n = n; mk = lambda i: torch.nn.Sequential(torch.nn.Linear(i, hidden), torch.nn.Tanh(), torch.nn.Linear(hidden, hidden), torch.nn.Tanh(), torch.nn.Linear(hidden, 1))
        self.asset, self.cash = mk(24), mk(12)
    def forward(self, obs):
        n = self.n; f = obs[..., :11 * n].reshape(*obs.shape[:-1], n, 11); w = obs[..., 11 * n:11 * n + n, None]; c = obs[..., -1:]
        m = f.mean(-2); mm = m[..., None, :].expand_as(f); cc = c[..., None, :].expand(*f.shape[:-1], 1)
        return torch.cat([self.asset(torch.cat([f, mm, w, cc], -1)).squeeze(-1), self.cash(torch.cat([m, c], -1))], -1)

def fit(arm, lr, seed, train, val):
    torch.manual_seed(seed); a = Actor(train.obs_size, train.n, value=arm == "ppo"); a.net = Shared(train.n) if NET == "shared" else a.net; params = list(a.net.parameters()); opt = torch.optim.Adam(params, lr)
    vopt = torch.optim.Adam(a.value.parameters(), 1e-3) if arm == "ppo" else None
    rng = np.random.default_rng(seed); used, B, best, curve, nxt_check = 0, G * GROUPS, (-9, None, 0), [], BUDGET / CHECKS
    pol = lambda obs, t, held: a.mean(obs)[:, :-1]
    while used < BUDGET:
        s = rng.choice(train.starts(T), B) if arm in ("ppo", "pooled", "path", "path_mean") else np.repeat(rng.choice(train.starts(T), GROUPS), G)
        used += B * T
        if arm.startswith("path"):
            loss = -rollout(train, a, s, T, mode="mean" if arm == "path_mean" else "sample", grad=True)["rew"].sum(1).mean() * 100
            opt.zero_grad(); loss.backward(); torch.nn.utils.clip_grad_norm_(params, 0.5); opt.step()
        else:
            ro = rollout(train, a, s, T)
            if arm == "ppo":
                with torch.no_grad(): v = a.value(ro["obs"]).squeeze(-1)
                rew = ro["rew"] * 100; nv = torch.cat([v[:, 1:], torch.zeros(B, 1)], 1); delta = rew + nv - v; adv = torch.zeros_like(delta); g = 0
                for k in reversed(range(T)): g = delta[:, k] + 0.95 * g; adv[:, k] = g
                target = adv + v; adv = (adv - adv.mean()) / (adv.std() + 1e-8)
            else:
                adv = group_advantage(ro["rew"], GROUPS, G, {"pooled": "pooled", "rloo": "loo", "grpo": "zscore", "gspo": "zscore", "rtg": "rtg"}[arm])
                if arm not in ("grpo", "gspo"): adv = adv / (adv.std() + 1e-12)     # one global scale, no per-group reweighting
            with torch.no_grad(): old = a.dist(ro["obs"]).log_prob(ro["act"])
            for _ in range(EPOCHS):
                dl = a.dist(ro["obs"]).log_prob(ro["act"]) - old
                r, A = (dl.mean(1).exp(), adv[:, 0]) if arm == "gspo" else (dl.exp(), adv)
                loss = -torch.min(r * A, r.clamp(0.8, 1.2) * A).mean()
                opt.zero_grad(); loss.backward(); torch.nn.utils.clip_grad_norm_(params, 0.5); opt.step()
                if arm == "ppo":
                    vl = ((a.value(ro["obs"]).squeeze(-1) - target) ** 2).mean(); vopt.zero_grad(); vl.backward(); vopt.step()
        if used >= nxt_check:
            nxt_check += BUDGET / CHECKS; q = evaluate(val, pol, 189)["sharpe"]
            if q > best[0]: best = (q, copy.deepcopy(a.state_dict()), used)
    return a, best

if __name__ == "__main__":
    ic, seed, path = float(sys.argv[1]), int(sys.argv[2]), sys.argv[3]
    train, val, test = Market(planted(base, ic, 1000 + seed, sessions=SESSIONS), FEE), Market(planted(base, ic, 3000 + seed, sessions=956), FEE), Market(planted(base, ic, 5000, sessions=20000), FEE)
    e_tr, e_te = evaluate(train, equal, 400), evaluate(test, equal, 400)
    with open(path, "a") as f:
        if seed == 0 and os.environ.get("ORACLE"):
            b, o = oracle(ic, test); f.write(json.dumps({"ic": ic, "arm": "oracle", "best": b, "test": o, "equal": e_te, "excess": o["growth"] - e_te["growth"]}) + "\n"); f.flush()
        for arm in ARMS:
            for lr in LRS:
                t0 = time.time(); a, best = fit(arm, lr, seed, train, val); sec = time.time() - t0; pol = lambda obs, t, held: a.mean(obs)[:, :-1]
                row = {"ic": ic, "seed": seed, "arm": arm, "lr": lr, "seconds": round(sec, 1), "net": NET, "sessions": SESSIONS, "budget": BUDGET}
                for tag in ("final", "selected"):
                    if tag == "selected": a.load_state_dict(best[1])
                    tr, te = evaluate(train, pol, 400), evaluate(test, pol, 400)
                    row[tag] = {"train_excess": tr["growth"] - e_tr["growth"], "test_excess": te["growth"] - e_te["growth"], "test_turnover": te["turnover"], "test_sharpe_diff": te["sharpe"] - e_te["sharpe"]}
                row["selected"]["step"] = best[2]; f.write(json.dumps(row) + "\n"); f.flush()
