"""Theory check 3 (exploratory, on pilots run before the idea): training growth against passes over the history divided by the noise multiple.
x = steps / sessions / multiple(arm), the multiple measured at the start policy common to all arms (GRPO, GSPO: RLOO's); y = growth over 1/N on the arm's own training sessions."""
import json, collections, numpy as np
L=lambda f:[json.loads(l) for l in open(f)]
N=L("theory/planted_noise.jsonl"); R=[r for r in L("runs.jsonl") if r["arm"]!="rule"]+[dict(r,ten=1) for r in L("runs10x.jsonl")]
def mult(net,ic,arm,stage="start"):
    v=[r for r in N if r["net"]==net and r["ic"]==ic and r["stage"]==stage]; k={"grpo":"rloo","gspo":"rloo"}.get(arm,arm); return float(np.exp(np.mean([np.log(r[k]/r["path"]) for r in v])))
rank=lambda a: np.argsort(np.argsort(a))
for net in ("mlp","shared"):
    for ic in (0.0,0.1):
        P=collections.defaultdict(list)
        for r in R:
            if r["net"]==net and r["ic"]==ic and r["sessions"]==4025 and not r["arm"].startswith("path"): P[(r["arm"],r.get("ten",0))].append(r)
        rows=sorted((np.mean([r["steps"] for r in v])/4025/mult(net,ic,a),a,t,100*np.mean([r["train"] for r in v]),100*np.mean([r["test"] for r in v]),len(v)) for (a,t),v in P.items())
        path=[r for r in R if r["net"]==net and r["ic"]==ic and r["sessions"]==4025 and r["arm"]=="path"]
        print(net,ic,"computed gradient train %.1f new %.1f"%(100*np.mean([r["train"] for r in path]),100*np.mean([r["test"] for r in path])))
        for x,a,t,y,z,n in rows: print("   x %6.3f %-7s %s train %+6.1f new %+5.1f  (n=%d)"%(x,a,"10x" if t else "   ",y,z,n))
        X=np.array([r[0] for r in rows]); Y=np.array([r[3] for r in rows]); print("   rank correlation %.2f"%np.corrcoef(rank(X),rank(Y))[0,1])
# longer histories: same steps, fewer passes
print("sessions 16000 and 64000, ic 0.1")
for net in ("mlp","shared"):
    for n in (4025,16000,64000):
        for a in ("ppo","grpo","rtg","path"):
            v=[r for r in R if r["net"]==net and r["ic"]==.1 and r["sessions"]==n and r["arm"]==a and not r.get("ten")]
            if v: print("  ",net,n,a,"x %.3f"%(np.mean([r["steps"] for r in v])/n/(mult(net,.1,a) if a!="path" else 1)),"train %+.1f new %+.1f"%(100*np.mean([r["train"] for r in v]),100*np.mean([r["test"] for r in v])))
