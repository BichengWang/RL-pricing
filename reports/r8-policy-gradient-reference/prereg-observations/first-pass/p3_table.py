import json, collections, numpy as np
R=[json.loads(l) for l in open("p3.jsonl")]; print(len(R),"rows")
O={r["ic"]:r for r in R if r["arm"]=="oracle"}
for ic,o in sorted(O.items()): print("ic",ic,"oracle rule",o["best"],"excess %.3f turnover %.0f sharpe %.2f equal %.3f"%(o["excess"],o["test"]["turnover"],o["test"]["sharpe"],o["equal"]["growth"]))
G=collections.defaultdict(list)
for r in R:
    if r["arm"]!="oracle": G[(r["ic"],r["arm"],r["lr"])].append(r)
f=lambda x:"%+.3f±%.3f"%(np.mean(x),np.std(x,ddof=1))
for ic in sorted(O):
    print(f"\n== ic {ic}: annual log-growth over 1/N | final: train, test | validation-selected: test, turnover, dSharpe")
    for arm in "ppo pooled rloo grpo gspo rtg path path_mean".split():
        for lr in (3e-4,1e-3,3e-3):
            v=G[(ic,arm,lr)]
            if v: print("%-9s lr %.0e  %s  %s | %s  to %4.0f dS %s  n=%d %.1fs"%(arm,lr,f([r["final"]["train_excess"] for r in v]),f([r["final"]["test_excess"] for r in v]),f([r["selected"]["test_excess"] for r in v]),np.mean([r["selected"]["test_turnover"] for r in v]),f([r["selected"]["test_sharpe_diff"] for r in v]),len(v),np.mean([r["seconds"] for r in v])))
