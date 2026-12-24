"""Theory check 1: closed-form noise of the estimators against Monte Carlo, on the real account and real training returns.

Policy: Dirichlet(a0 * softmax(theta)) at theta = 0, the same at every session. K assets including cash, H sessions, groups of G,
batches of B, L = (a0+1) s2/v2, A = c (K-1) H / VR. Exact for linear rewards:
  shared path (RLOO)    G + G/(G-1) * (A + 1 + eta) - zeta
  returns-to-go         G + G/(G-1) * (c (K-1) (H+1)/2 + 1) / VR - zeta        (same mean squared deviation in every session)
  independent windows   B/(B-1) * (A (1 + L) + eta) + 2 - zeta
in units of V, the variance of the window gradient in the linear model, which is also the unit of the measured errors. c = a0^2 trigamma(a0/K) / (K (a0+1)); VR = V over the sum of the sessions' mean
squared gradients, the (centred) variance ratio of cross-sectional deviations; eta = |grad J|^2 / V; zeta = 2 / (VR (a0+1)), the
Dirichlet's departure from the normal fourth moment; s2: variance of the mean portfolio's window return per session; v2: mean squared
cross-sectional deviation per asset and session. Nothing is fitted. "general" sums the main terms window by window over the windows drawn.
usage: check_closed_form.py <task> <out.json>
"""
import json, os, sys
import numpy as np, torch
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from lib import Market, step
from rl.bench.data import load_task_data
from rl.bench.tasks import get_task

G, B = 8, 16
def rollouts(m, theta, a0, s, H):
    """Per-rollout return, score and pathwise gradient; theta is (rollouts, K) with one copy per rollout."""
    b = len(s); held = torch.zeros(b, m.n); t = torch.as_tensor(s); R = torch.zeros(b); score, rews = [], []
    p = torch.softmax(theta, 1); al = a0 * p
    for k in range(H):
        w = torch.distributions.Dirichlet(al, validate_args=False).rsample().clamp_min(1e-300)
        with torch.no_grad():
            u = al.detach() * (torch.log(w) - torch.digamma(al) + torch.digamma(al.sum(1, keepdim=True))); score.append(u - p.detach() * u.sum(1, keepdim=True))
        r, held = step(m, t + k, held, w[:, :-1]); R = R + r; rews.append(r.detach())
    R.sum().backward(); g = theta.grad.clone(); theta.grad = None
    return torch.stack(rews, 1), torch.stack(score, 1), g

def cell(m, x, last, a0, H, seed=0, n=48000):
    torch.manual_seed(seed); rng = np.random.default_rng(seed); K = m.n + 1; st = m.starts(H)
    mk = lambda b: torch.zeros(b, K, requires_grad=True)
    ref, V = [], []
    for c in np.array_split(np.tile(st, max(1, 40000 // len(st))), 12): ref.append(rollouts(m, mk(len(c)), a0, c, H)[2])
    ref = torch.cat(ref); J = ref.mean(0)
    s = np.repeat(rng.choice(st, n // G), G); rew, sc_t, g = rollouts(m, mk(n), a0, s, H); R, S = rew.sum(1), sc_t.sum(1)
    r, sc = R.reshape(-1, G), S.reshape(-1, G, K); shared = ((r - r.mean(1, keepdim=True))[..., None] * sc).sum(1) / (G - 1)
    togo = rew.flip(1).cumsum(1).flip(1).reshape(-1, G, H); rtg = ((togo - togo.mean(1, keepdim=True))[..., None] * sc_t.reshape(-1, G, H, K)).sum((1, 2)) / (G - 1); del sc_t
    s2 = rng.choice(st, n); rew2, sc2_t, g2 = rollouts(m, mk(n), a0, s2, H); R2, S2 = rew2.sum(1), sc2_t.sum(1); del sc2_t
    r2, sc2 = R2.reshape(-1, B), S2.reshape(-1, B, K); ind = ((r2 - r2.mean(1, keepdim=True))[..., None] * sc2).sum(1) / (B - 1)
    sq = lambda e: ((e - J) ** 2).sum(1)
    path = sq(g2); gg = g.reshape(-1, G, K); between = ((gg.sum(1) ** 2 - (gg ** 2).sum(1)).sum(1) / (G * (G - 1))).mean() - (J @ J)      # variance of the window gradient
    # linear-Gaussian model from the returns alone: w = 1/K everywhere
    c = float(a0 ** 2 * torch.polygamma(1, torch.tensor(a0 / K)) / (K * (a0 + 1)))      # exact Fisher information of the Dirichlet over its large-a0 limit
    dev, dl = x - x.mean(1, keepdims=True), last - last.mean(1, keepdims=True); d2, l2 = (dev ** 2).sum(1), (dl ** 2).sum(1)
    z = np.zeros((1, K)); cs, cx, cp, cw = np.concatenate([[0], np.cumsum(d2)]), np.vstack([z, np.cumsum(dev, 0)]), np.concatenate([[0], np.cumsum(x.mean(1))]), np.concatenate([[0], np.cumsum(d2 * np.arange(len(d2)))])
    i, e = s[::G], s[::G] + H - 1; win2 = cs[e] - cs[i] + l2[e]; X = cx[e] - cx[i] + dl[e]; later = (cw[e] - cw[i]) - (i - 1) * (cs[e] - cs[i]) + H * l2[e]
    e2 = s2 + H - 1; mp = cp[e2] - cp[s2] + last.mean(1)[e2]
    g2x = (X ** 2).sum(1) / K ** 2; A = c * (K - 1) * H * win2 / K ** 2; Ar = c * (K - 1) * later / K ** 2; Jm = X.mean(0) / K; Vm = g2x.mean() - (Jm ** 2).sum(); extra = c * H * (a0 + 1) * (K - 1) / K * mp.var()
    s2v2 = mp.var() / win2.mean() * K; VR = float((((X - X.mean(0)) ** 2).sum(1)).mean() / win2.mean()); eta = float((Jm ** 2).sum() / Vm); zeta = 2 / (VR * (a0 + 1)); a_ = c * (K - 1) * H / VR; L = (a0 + 1) * s2v2
    out = {"K": K, "H": H, "a0": a0, "unit": float(between), "measured": {"shared": float(G * sq(shared).mean() / Vm), "shared_se": float(G * sq(shared).std() / len(shared) ** .5 / Vm), "rtg": float(G * sq(rtg).mean() / Vm), "rtg_se": float(G * sq(rtg).std() / len(rtg) ** .5 / Vm), "independent": float(B * sq(ind).mean() / Vm), "independent_se": float(B * sq(ind).std() / len(ind) ** .5 / Vm), "path": float(path.mean() / Vm)},
           "general": {"shared": float((G * Vm + G / (G - 1) * (A + g2x).mean()) / Vm) - zeta, "rtg": float((G * Vm + G / (G - 1) * (Ar.mean() + win2.mean() / K ** 2)) / Vm) - zeta, "independent": float((B / (B - 1) * (A.mean() + extra) + 2 * g2x.mean() - (B - 2) / (B - 1) * (Jm ** 2).sum()) / Vm) - zeta, "unit": float(Vm)},
           "closed": {"shared": G + G / (G - 1) * (a_ + 1 + eta) - zeta, "rtg": G + G / (G - 1) * (c * (K - 1) * (H + 1) / 2 + 1) / VR - zeta, "independent": B / (B - 1) * (a_ * (1 + L) + eta) + 2 - zeta},
           "c": c, "eta": eta, "zeta": zeta, "s2_over_v2": float(s2v2), "variance_ratio": VR}
    return out

tid, path = sys.argv[1], sys.argv[2]
task = get_task(tid); d = load_task_data(task, cache_dir=os.environ["RL_PRICING_DATA"]); d = d.rows(0, d.index_of(task.validation_start)); m = Market(d, task.transaction_cost)
day = m.day.numpy(); oo = day.copy(); oo[:-1] *= m.night.numpy()[1:]; pad = np.zeros((len(day), 1))
x, last = np.hstack([oo - 1, pad]), np.hstack([day - 1, pad])      # what the weights of session t earn: open to next open; open to close on the last session
rows = []
for a0, H in [(a, 21) for a in (10, 30, 100, 300, 1000, 3000)] + [(30, h) for h in (5, 10, 42, 63, 126)]:
    rows.append(cell(m, x, last, a0, H)); r = rows[-1]
    M, P, C = r["measured"], r["general"], r["closed"]
    print("%s a0 %5d H %3d VR %.2f s2/v2 %.2f | shared %7.1f (%.1f) pred %7.1f closed %7.1f | rtg %7.1f (%.1f) pred %7.1f closed %7.1f | indep %9.1f (%.1f) pred %9.1f closed %9.1f | path %.3f unit %.3f" % (tid, a0, H, r["variance_ratio"], r["s2_over_v2"], M["shared"], M["shared_se"], P["shared"], C["shared"], M["rtg"], M["rtg_se"], P["rtg"], C["rtg"], M["independent"], M["independent_se"], P["independent"], C["independent"], M["path"], r["unit"] / r["general"]["unit"]), flush=True)
json.dump(rows, open(path, "w"), indent=1)
# GRPO's divisor: standard deviation of the return across a group against sqrt(sum of squared cross-sectional deviations / (K (a0+1)))
a0, H, n = 30, 21, 64; K = m.n + 1; torch.manual_seed(5); rng = np.random.default_rng(5); s = rng.choice(m.starts(H), 600, replace=False)
R = rollouts(m, torch.zeros(600 * n, K, requires_grad=True), a0, np.repeat(s, n), H)[0].sum(1).reshape(600, n); sd = R.std(1).numpy()
dev = lambda y: ((y - y.mean(1, keepdims=True)) ** 2).sum(1); w2 = np.array([dev(x)[i:i + H - 1].sum() + dev(last)[i + H - 1] for i in s]); pred = np.sqrt(w2 / (K * (a0 + 1)))
div = {"a0": a0, "H": H, "group": n, "windows": 600, "corr": float(np.corrcoef(sd, pred)[0, 1]), "slope": float((sd @ pred) / (pred @ pred)), "p90_over_p10": float(np.quantile(pred, .9) / np.quantile(pred, .1)), "vol": [round(float(v), 6) for v in np.sqrt(w2 / H / K)[:150]], "sd": [round(float(v), 6) for v in sd[:150]]}
json.dump(div, open(path.replace("closed_", "divisor_"), "w")); print(tid, "divisor: corr %.3f slope %.3f p90/p10 %.2f" % (div["corr"], div["slope"], div["p90_over_p10"]))
