import json, collections, numpy as np, os
O={0.0:0.001,0.05:0.073,0.1:0.259}
def show(path, sel=None):
    if not os.path.exists(path): return
    G=collections.defaultdict(list)
    for l in open(path):
        r=json.loads(l); G[(r["net"],r["sessions"],r["ic"],r["arm"],r["lr"],r["budget"])].append(r)
    for k in sorted(G):
        v=G[k]; print("%-6s n=%5d ic=%.2f %-9s lr %.0e steps %7d | train %+.3f new data %+.3f | selected %+.3f | share of oracle %s | seeds %d %.0fs"%(*k,np.mean([r["final"]["train_excess"] for r in v]),np.mean([r["final"]["test_excess"] for r in v]),np.mean([r["selected"]["test_excess"] for r in v]),"%.0f%%"%(100*np.mean([r["final"]["test_excess"] for r in v])/O[k[2]]) if k[2] else "-",len(v),np.mean([r["seconds"] for r in v])))
show("p6.jsonl"); show("p6b.jsonl")
