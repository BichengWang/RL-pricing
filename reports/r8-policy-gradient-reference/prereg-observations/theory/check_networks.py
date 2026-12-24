"""Theory check 2: the sample-covariance formula on the eight network policies of p5_noise.py, against the noise measured there.

Given a price path x, the leave-one-out estimate of a group is the sample covariance of score S and return R. If (S, R) is jointly
normal given x, its variance is (E||S||^2 Var(R|x) + ||g(x)||^2) / (G-1), g the window gradient. Independent windows replace
Var(R|x) by Var(R|x) + (E[R|x] - J)^2, averaged over windows together with E||S||^2, which varies from window to window. Nothing is fitted; the inputs are measured on other windows and draws than p5's.
"""
import copy, json, os, sys
import numpy as np, torch
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from lib import Actor, Market, flat_grad, rollout
from p1_gradients_fn import reference
from rl.bench.data import load_task_data
from rl.bench.tasks import get_task

p5 = json.load(open("p5.json")); out = {}; G, B, W, R_, S_, WG = 8, 16, 1500, 32, 2, 500
for tid in ("us-sectors", "us-multi-asset"):
    task = get_task(tid); d = load_task_data(task, cache_dir=os.environ["RL_PRICING_DATA"]); d = d.rows(0, d.index_of(task.validation_start)); m = Market(d, task.transaction_cost)
    for T in (21, 63):
        torch.manual_seed(1); a0 = Actor(m.obs_size, m.n); a1 = copy.deepcopy(a0); opt = torch.optim.Adam(a1.net.parameters(), 1e-3); rng = np.random.default_rng(5)
        for _ in range(300): opt.zero_grad(); (-rollout(m, a1, rng.choice(m.starts(T), 32), T, grad=True)["rew"].sum(1).mean()).backward(); opt.step()
        for name, a in (("untrained", a0), ("trained", a1)):
            ref = reference(m, a, T, 4); torch.manual_seed(77); rng = np.random.default_rng(77); s = rng.choice(m.starts(T), W, replace=False)
            r = rollout(m, a, np.repeat(s, R_), T)["rew"].sum(1).reshape(W, R_); vr, mx = r.var(1), r.mean(1); J = mx.mean(); vb = (mx - J) ** 2 - vr / R_
            s2, half, within = torch.zeros(W), [], []
            for i, w in enumerate(s):
                ro = rollout(m, a, np.repeat(w, S_), T); lp = a.dist(ro["obs"]).log_prob(ro["act"]).sum(1)
                for k in range(S_): a.zero_grad(); lp[k].backward(retain_graph=k < S_ - 1); s2[i] += (flat_grad(a) ** 2).sum() / S_
                if i >= WG: continue
                h = []
                for _ in range(2): a.zero_grad(); rollout(m, a, np.repeat(w, 4), T, grad=True)["rew"].sum(1).mean().backward(); h.append(flat_grad(a))
                half.append((h[0] @ h[1]).item()); within.append(4 * ((h[0] - h[1]) ** 2).sum().item() / 2)
            g2, vpw = float(np.mean(half)), float(np.mean(within)); vg = g2 - (ref @ ref).item(); den = vg + vpw
            ind = float((s2 * (vr + vb)).mean()); allv = float(s2.mean() * (vr + vb).mean()); sh = float((s2 * vr).mean()); c = p5[f"{tid}|T={T}|{name}"]
            row = {"pred_loo": (G * vg + G / (G - 1) * (sh + g2)) / den, "pred_pooled": (ind + allv / (B - 1) + 2 * g2 - (B - 2) / (B - 1) * (ref @ ref).item()) / den, "meas_loo": c["loo"]["noise"] / c["pathwise"]["noise"], "meas_pooled": c["pooled"]["noise"] / c["pathwise"]["noise"],
                   "meas_loo_se": c["loo"]["se"] / c["pathwise"]["noise"], "meas_pooled_se": c["pooled"]["se"] / c["pathwise"]["noise"],
                   "pred_ratio": ind / sh, "between_over_within": float(vb.mean() / vr.mean()), "score2": float(s2.mean()), "sd_return_given_path": float(vr.mean() ** .5), "sd_path_mean": float(vb.mean() ** .5), "path_within_share": vpw / den}
            out[f"{tid}|T={T}|{name}"] = row
            print("%-32s loo: pred %7.1f measured %7.1f (%.1f) | pooled: pred %8.1f measured %8.1f (%.1f) | 1+between/within %.1f | sd(R|x) %.4f sd(mean) %.4f | action share of pathwise noise %.2f" % (f"{tid}|T={T}|{name}", row["pred_loo"], row["meas_loo"], row["meas_loo_se"], row["pred_pooled"], row["meas_pooled"], row["meas_pooled_se"], 1 + row["between_over_within"], row["sd_return_given_path"], row["sd_path_mean"], row["path_within_share"]), flush=True)
json.dump(out, open("theory/networks.json", "w"), indent=1)
