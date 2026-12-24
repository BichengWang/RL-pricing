"""P5: per-trajectory noise of each estimator against the exact gradient, on training sessions only.

noise = B * E||g - grad J||^2 / ||grad J||^2 for a batch of B trajectories: how many trajectories one estimate needs before its
error is as large as the gradient itself. Ratios of it are sample multipliers. Also: do the score-function and the
exact gradient agree in the limit, and does the within-group standard deviation GRPO divides by track window volatility?
"""
import copy, json, os
import numpy as np, torch
from lib import Actor, Market, flat_grad, group_advantage, rollout
from p1_gradients_fn import critic, reference     # reference: every training window, eight action draws each
from rl.bench.data import load_task_data
from rl.bench.tasks import get_task

out = {}
def batch(m, a, v, T, kind, rng, B, G=8):
    s = rng.choice(m.starts(T), B) if kind in ("pathwise", "pooled", "critic") else np.repeat(rng.choice(m.starts(T), B // G), G)
    a.zero_grad()
    if kind == "pathwise": rollout(m, a, s, T, grad=True)["rew"].sum(1).mean().backward(); return flat_grad(a)
    ro = rollout(m, a, s, T)
    if kind == "critic":     # reward-to-go minus a value network fitted to this policy: unbiased, lambda = 1
        with torch.no_grad(): val = v(ro["obs"]).squeeze(-1) / 100
        adv = ro["rew"].flip(1).cumsum(1).flip(1) - val
    elif kind == "pooled": adv = group_advantage(ro["rew"], 1, B, "loo")
    else: adv = group_advantage(ro["rew"], B // G, G, kind)
    (a.dist(ro["obs"]).log_prob(ro["act"]) * adv).sum(1).mean().backward(); return flat_grad(a)

for tid in ("us-sectors", "us-multi-asset"):
    task = get_task(tid); d = load_task_data(task, cache_dir=os.environ["RL_PRICING_DATA"]); d = d.rows(0, d.index_of(task.validation_start)); m = Market(d, task.transaction_cost)
    for T in (21, 63):
        torch.manual_seed(1); a0 = Actor(m.obs_size, m.n); a1 = copy.deepcopy(a0); opt = torch.optim.Adam(a1.net.parameters(), 1e-3); rng = np.random.default_rng(5)
        for _ in range(300): opt.zero_grad(); (-rollout(m, a1, rng.choice(m.starts(T), 32), T, grad=True)["rew"].sum(1).mean()).backward(); opt.step()
        for name, a in (("untrained", a0), ("trained", a1)):
            ref = reference(m, a, T, 8); torch.manual_seed(3); v, ev = critic(m, a, T); row = {"critic_ev": round(ev, 3)}; B = 16
            for k in ("pooled", "critic", "loo", "rtg", "pathwise"):
                torch.manual_seed(11); rng = np.random.default_rng(11); n = 400
                e = torch.stack([((batch(m, a, v, T, k, rng, B) - ref) ** 2).sum() for _ in range(n)]) * B / (ref @ ref)
                row[k] = {"noise": float("%.4g" % e.mean()), "se": float("%.2g" % (e.std() / n ** .5))}
            row["multiplier_vs_pathwise"] = {k: round(row[k]["noise"] / row["pathwise"]["noise"], 1) for k in ("pooled", "critic", "loo", "rtg")}
            row["pooled_over_same_path"] = round(row["pooled"]["noise"] / row["loo"]["noise"], 2)
            # agreement in the limit: 120k same-path trajectories
            torch.manual_seed(21); rng = np.random.default_rng(21); g = sum(batch(m, a, v, T, "rtg", rng, 2000) for _ in range(60)) / 60
            row["limit_cos_rtg_vs_exact"] = round(torch.cosine_similarity(g, ref, 0).item(), 3); row["limit_projection"] = round((g @ ref / (ref @ ref)).item(), 3); row["limit_norm_ratio"] = round((g.norm() / ref.norm()).item(), 3)
            row["reference_relative_error"] = float("%.2g" % (row["pathwise"]["noise"] / (8 * len(m.starts(T)))))     # squared error of the reference over its squared length, an upper bound
            # GRPO's divisor against the window's cross-sectional volatility
            s = rng.choice(m.starts(T), 400); r = rollout(m, a, np.repeat(s, 32), T)["rew"].sum(1).reshape(400, 32).std(1).numpy()
            lr = np.diff(np.log(d.close), axis=0); xs = lr - lr.mean(1, keepdims=True); vol = np.array([xs[i - 1:i - 1 + T].std() for i in s])
            row["corr_group_sd_vs_cross_sectional_vol"] = round(float(np.corrcoef(r, vol)[0, 1]), 3); row["group_sd_p90_over_p10"] = round(float(np.quantile(r, .9) / np.quantile(r, .1)), 2)
            out[f"{tid}|T={T}|{name}"] = row; print(tid, T, name, json.dumps(row), flush=True)
json.dump(out, open("p5.json", "w"), indent=1)
