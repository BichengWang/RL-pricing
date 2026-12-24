"""Summary of the planning runs for the paper draft: everything docs/paper-algorithms/ prints, with the SHA-256 of each raw file it came from."""
import hashlib, json, sys
import numpy as np
L = lambda f: [json.loads(l) for l in open(f)]; J = lambda f: json.load(open(f)); r = lambda v, k=4: round(float(v), k)
RAW = ["export_pilots.py", "lib.py", "runs.py", "rules.json", "p1_gradients.py", "p1_gradients_fn.py", "p1.json", "p4_power.py", "p4.json", "p5_noise.py", "p5.json", "p7_sb3.py", "p7.jsonl", "runs.jsonl", "runs10x.jsonl",
       *(f"theory/{f}" for f in ("account.py", "account.json", "check_closed_form.py", "check_networks.py", "planted_noise.py", "closed_us-sectors.json", "closed_us-multi-asset.json", "divisor_us-sectors.json", "divisor_us-multi-asset.json", "networks.json", "planted_noise.jsonl")),
       "first-pass/lib.py", "first-pass/p6_regimes.py", "first-pass/p6.jsonl"]
runs = L("runs.jsonl"); ten = L("runs10x.jsonl"); p5 = J("p5.json"); net = J("theory/networks.json"); noise = L("theory/planted_noise.jsonl")
out = {"about": "Planning runs of 2026-12-22 and 2026-12-23 on RL-pricing efabee1. Training sessions and planted markets only.", "raw_sha256": {f: hashlib.sha256(open(f, "rb").read()).hexdigest() for f in RAW}}
out["closed_form"] = {t: [{"concentration": x["a0"], "sessions": x["H"], "assets": x["K"], "variance_ratio": r(x["variance_ratio"], 3), "s2_over_v2": r(x["s2_over_v2"], 3), "c": r(x["c"], 4), "eta": r(x["eta"], 4), "zeta": r(x["zeta"], 4), "variance_vs_linear": r(x["unit"] / x["general"]["unit"], 3), **{k: {"measured": r(x["measured"][k], 1), "se": r(x["measured"][k + "_se"], 1), "formula": r(x["closed"][k], 1)} for k in ("shared", "rtg", "independent")}, "computed": r(x["measured"]["path"], 3)} for x in J(f"theory/closed_{t}.json")] for t in ("us-sectors", "us-multi-asset")}
out["divisor"] = {t: J(f"theory/divisor_{t}.json") for t in ("us-sectors", "us-multi-asset")}
out["networks"] = [{"panel": k.split("|")[0], "sessions": int(k.split("=")[1].split("|")[0]), "stage": k.split("|")[2], "independent": {"measured": r(v["meas_pooled"], 1), "se": r(v["meas_pooled_se"], 1), "formula": r(v["pred_pooled"], 1)}, "shared": {"measured": r(v["meas_loo"], 1), "se": r(v["meas_loo_se"], 1), "formula": r(v["pred_loo"], 1)}, "critic": r(p5[k]["multiplier_vs_pathwise"]["critic"], 1), "rtg": r(p5[k]["multiplier_vs_pathwise"]["rtg"], 1), "critic_ev": p5[k]["critic_ev"], "limit_cos": p5[k]["limit_cos_rtg_vs_exact"], "limit_projection": p5[k]["limit_projection"], "between_over_within": r(v["between_over_within"], 1), "action_share": r(v["path_within_share"], 3)} for k, v in net.items()]
cells = {}
for x in runs + [dict(y, ten=True) for y in ten]:
    if x["arm"] != "rule": cells.setdefault((x["net"], x["sessions"], x["ic"], x["arm"], bool(x.get("ten"))), []).append(x)
out["learning"] = [{"network": {"mlp": "flat", "shared": "shared"}[k[0]], "sessions": k[1], "signal": k[2], "arm": k[3], "samples": 10 if k[4] else 1, "steps": v[0]["steps"], "seeds": [y["seed"] for y in sorted(v, key=lambda y: y["seed"])], "train": [r(100 * y["train"], 2) for y in sorted(v, key=lambda y: y["seed"])], "test": [r(100 * y["test"], 2) for y in sorted(v, key=lambda y: y["seed"])]} for k, v in cells.items()]
rule = {(x["ic"], x["seed"]): x for x in runs if x["arm"] == "rule"}; out["rule"] = {str(ic): [r(100 * rule[(ic, s)]["test"], 2) for s in (0, 1, 2)] for ic in (0.05, 0.1)}
out["shipped_ppo"] = [{"sessions": x["sessions"], "seed": x["seed"], "test": r(100 * x["test_excess"], 2)} for x in L("p7.jsonl")]
gm = lambda v: float(np.exp(np.mean(np.log(v))))
out["planted_noise"] = [{"network": {"mlp": "flat", "shared": "shared"}[n], "signal": ic, "stage": st, "concentration": r(np.median([x["concentration"] for x in v]), 0), **{k: r(gm([x[k] / x["path"] for x in v]), 0) for k in ("rtg", "rloo", "ppo", "pooled")}} for n in ("mlp", "shared") for ic in (0.0, 0.1) for st in ("start", "rtg", "path") for v in [[x for x in noise if (x["net"], x["ic"], x["stage"]) == (n, ic, st)]]]
first = [x for x in L("first-pass/p6.jsonl") if (x["net"], x["sessions"], x["ic"]) == ("shared", 4025, 0.1)]
out["first_pass"] = {a: [r(100 * x["final"]["test_excess"], 2) for x in sorted(first, key=lambda x: x["seed"]) if x["arm"] == a and x["budget"] == 200000 and x["lr"] == 0.001] for a in ("ppo", "grpo")}
out["account_error"] = J("theory/account.json")
out["earlier_study"] = {"agent": "PPO, setup C (task paper-2021)", "steps": 200000, "sessions": 4277, "assets": 21, "source": "reports/r0-wang-zhang-2026/report.md, setup C; NYSE sessions 2000-01-01 to 2016-12-31; 20 stocks and cash"}
def lines(v, depth=1):
    """JSON with one record per line."""
    pad = " " * depth
    if isinstance(v, dict) and any(isinstance(x, (dict, list)) and len(json.dumps(x)) > 160 for x in v.values()) or isinstance(v, dict) and depth == 1:
        return "{\n" + ",\n".join(f"{pad}{json.dumps(k)}: {lines(x, depth + 1)}" for k, x in v.items()) + "\n" + pad[1:] + "}"
    if isinstance(v, dict) and all(isinstance(x, str) for x in v.values()) and len(v) > 4: return "{\n" + ",\n".join(f"{pad}{json.dumps(k)}: {json.dumps(x)}" for k, x in v.items()) + "\n" + pad[1:] + "}"
    if isinstance(v, list) and v and isinstance(v[0], dict): return "[\n" + ",\n".join(pad + json.dumps(x) for x in v) + "\n" + pad[1:] + "]"
    return json.dumps(v)
open(sys.argv[1], "w").write(lines(out) + "\n"); assert json.load(open(sys.argv[1])) == json.loads(json.dumps(out)); print(len(json.dumps(out)), "characters;", len(out["learning"]), "learning cells")
