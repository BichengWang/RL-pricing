"""Every number the plan prints, from the corrected pilot outputs."""
import json, collections, math, numpy as np
L=lambda f:[json.loads(l) for l in open(f)]
R,X,P7=L("runs.jsonl"),L("runs10x.jsonl"),L("p7.jsonl"); rules=[r for r in R if r["arm"]=="rule"]; R=[r for r in R if r["arm"]!="rule"]
ARMS="ppo pooled rloo grpo gspo rtg path path_mean".split()
g=lambda net,n,ic,arm,k="test":np.array([r[k] for r in sorted(R,key=lambda r:r["seed"]) if (r["net"],r["sessions"],r["ic"],r["arm"])==(net,n,ic,arm)])
f=lambda v:"%+5.1f (%s)"%(100*v.mean()," ".join("%+.1f"%(100*x) for x in v)) if len(v) else "-"
starts=collections.defaultdict(set); [starts[(r["net"],r["seed"])].add(round(r["start"],9)) for r in R]; print("one starting actor per seed:",all(len(v)==1 for v in starts.values()))
for ic in (.05,.1):
    v=list({(r["ic"],r["seed"]):r for r in rules if r["ic"]==ic}.values()); print("rule ic",ic,"points over buy and hold",[round(100*r["test"],1) for r in v],"mean %.1f"%(100*np.mean([r["test"] for r in v])),"vs daily 1/N %.1f"%(100*np.mean([r["test_vs_daily"] for r in v])),"turnover %.0f"%np.mean([r["turnover"] for r in v]))
print("== strong signal, new data, points a year over 1/N buy and hold: mean (seeds)")
for net in ("mlp","shared"):
    for arm in ARMS: print("%-6s %-9s"%(net,arm)," | ".join(f(g(net,n,.1,arm)) for n in (4025,16000,64000)))
print("== medium, new data"); 
for net in ("mlp","shared"):
    for arm in ARMS: print("%-6s %-9s"%(net,arm),f(g(net,4025,.05,arm)))
print("== no signal: training | new data")
for net in ("mlp","shared"):
    for arm in ARMS: print("%-6s %-9s"%(net,arm),f(g(net,4025,0,arm,"train")),"|",f(g(net,4025,0,arm)))
print("== ten times the samples, seed 0: training 200k -> 2M | new data 200k -> 2M")
for r in X:
    a=[q for q in R if (q["net"],q["sessions"],q["ic"],q["arm"],q["seed"])==(r["net"],4025,r["ic"],r["arm"],0)][0]; print(r["net"],r["ic"],r["arm"],"%+.1f -> %+.1f | %+.1f -> %+.1f"%(100*a["train"],100*r["train"],100*a["test"],100*r["test"]),"%.0fs"%r["seconds"])
print("== shipped PPO, strong signal"); print([(r["sessions"],r["seed"],round(100*r["test_excess"],1),round(r["turnover"])) for r in P7])
C=(("grpo","ppo"),("rloo","pooled"),("gspo","grpo"),("path","ppo"),("path","grpo"),("grpo","rloo")); sds=[]
print("== contrasts, strong signal, 4,025 sessions: mean difference and spread over 3 seeds")
for net in ("mlp","shared"):
    for a,b in C:
        x=g(net,4025,.1,a)-g(net,4025,.1,b); sds.append(x.std(ddof=1)); print(net,a,"-",b,"%+.1f sd %.1f"%(100*x.mean(),100*sds[-1]))
for n in (20,40): print(n,"seeds detect (two-sided 5%%, 80%%): %.1f to %.1f, median %.1f; first Holm step of ten: %.1f to %.1f"%tuple(100*k*s/n**.5 for k,s in ((2.80,min(sds)),(2.80,max(sds)),(2.80,np.median(sds)),(3.65,min(sds)),(3.65,max(sds)))))
T=collections.defaultdict(list); [T[(r["net"],"exact" if r["arm"].startswith("path") else "rl")].append(r["seconds"]) for r in R]; sec={k:float(np.mean(v)) for k,v in T.items()}; tb={n:float(np.mean([r["seconds"] for r in X if r["net"]==n])) for n in ("mlp","shared")}
print("seconds",{k:round(v,1) for k,v in sec.items()},"ten times",{k:round(v) for k,v in tb.items()},"shipped",np.mean([r["seconds"] for r in P7]))
avg={n:(6*sec[(n,"rl")]+2*sec[(n,"exact")])/8 for n in ("mlp","shared")}; both=(avg["mlp"]+avg["shared"])/2; h=3600
I={"planted 8 arms: 2 primary cells x 40 seeds, 10 other cells x 20":(2240,2240*both/h),"slow signal 8x2x20":(320,320*both/h),"placebo 2x20":(40,40*both/h),"tuning planted 8x9x2x5":(720,720*both/h),"ten times 3x2x2x10":(120,60*(tb["mlp"]+tb["shared"])/h),"shipped 3x2x10":(60,60*np.mean([r["seconds"] for r in P7])/h),"industry tuning 8x9x2x5":(720,720*both*12/9/h),"industry walk-forward 8x13x10":(1040,1040*avg["shared"]*12/9/h),"ranked and v2 window 8x4x5":(160,160*avg["shared"]*1.3/h)}
for k,(n,x) in I.items(): print("  %-55s %5d %.1f"%(k,n,x))
print("fits",sum(n for n,_ in I.values()),"CPU-hours %.1f plus Q1 1.0"%sum(x for _,x in I.values()))
