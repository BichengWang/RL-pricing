"""Every number the plan prints, from the pilot outputs."""
import json, collections, itertools, numpy as np
P3=[json.loads(l) for l in open("p3.jsonl")]; P6=[json.loads(l) for l in open("p6.jsonl")]; P6B=[json.loads(l) for l in open("p6b.jsonl")]; P5=json.load(open("p5.json")); P7=[json.loads(l) for l in open("p7.jsonl")]
print("oracle", {r["ic"]:round(100*r["excess"],1) for r in P3 if r["arm"]=="oracle"})
print("== planted, strong signal, lr 1e-3, final checkpoint, points a year over 1/N (mean of 2 seeds)")
g=lambda net,n,ic,arm,k,src=P6,lr=1e-3:[r["final"][k] for r in src if (r["net"],r["sessions"],r["ic"],r["arm"],r["lr"])==(net,n,ic,arm,lr)]
for net in ("mlp","shared"):
    for arm in ("ppo","grpo","rtg","path_mean"): print(net,arm,[ "%+.1f"%(100*np.mean(g(net,n,.1,arm,"test_excess"))) for n in (4025,16000,64000)], "medium",["%+.1f"%(100*np.mean(g(net,n,.05,arm,"test_excess"))) for n in (4025,16000,64000)])
print("== no signal, 4,025 sessions: train / new"); 
for net in ("mlp","shared"):
    for arm in ("ppo","grpo","rtg","path_mean"): print(net,arm,"%+.1f / %+.1f"%(100*np.mean(g(net,4025,0,arm,"train_excess")),100*np.mean(g(net,4025,0,arm,"test_excess"))))
print("== no signal, 3 seeds p3 lr 1e-3 (flat net)")
for arm in "ppo pooled rloo grpo gspo rtg path path_mean".split():
    v=[r for r in P3 if r["arm"]==arm and r["ic"]==0 and r["lr"]==1e-3]; print(arm,"%+.1f / %+.1f"%(100*np.mean([r["final"]["train_excess"] for r in v]),100*np.mean([r["final"]["test_excess"] for r in v])))
print("== ten times the samples (lr 3e-3, 1 seed) against 200k at the same lr, same seed")
for net,ic,arm in itertools.product(("mlp","shared"),(0,.1),("ppo","grpo","rtg")):
    a=[r for r in P6 if (r["net"],r["sessions"],r["ic"],r["arm"],r["lr"],r["seed"])==(net,4025,ic,arm,3e-3,0)][0]; b=[r for r in P6B if (r["net"],r["ic"],r["arm"])==(net,ic,arm)][0]
    print(net,ic,arm,"train %+.1f -> %+.1f, new %+.1f -> %+.1f"%tuple(100*x for x in (a["final"]["train_excess"],b["final"]["train_excess"],a["final"]["test_excess"],b["final"]["test_excess"])))
print("== shipped SB3 PPO"); print([(r["ic"],r["sessions"],r["seed"],round(100*r["test_excess"],1),round(r["turnover"])) for r in P7])
print("== noise ranges"); 
for k in ("pooled","critic","loo","rtg"): v=[c["multiplier_vs_pathwise"][k] for c in P5.values()]; print(k,min(v),max(v))
for k in ("pooled_over_same_path","corr_group_sd_vs_cross_sectional_vol","limit_cos_rtg_vs_exact","limit_norm_ratio"): v=[c[k] for c in P5.values()]; print(k,min(v),max(v))
print("== seed spread of paired differences, detectable with n seeds (two-sided 5%, 80%)"); sds=[]
C=(("rloo","pooled"),("grpo","rloo"),("gspo","grpo"),("path_mean","ppo"),("path_mean","rtg"))
for ic in (.05,.1):
    for a,b in C:
        V={(r["arm"],r["seed"]):r["final"]["test_excess"] for r in P3 if r["arm"]!="oracle" and r["ic"]==ic and r["lr"]==1e-3}; d=[V[(a,s)]-V[(b,s)] for s in range(3)]; sds.append(np.std(d,ddof=1)); print("flat",ic,a,b,"%.4f"%sds[-1])
for ic in (.05,.1):
    for a,b in (("grpo","ppo"),("path_mean","ppo"),("path_mean","rtg")):
        x,y=[np.array(g("shared",4025,ic,k,"test_excess")) for k in (a,b)]; print("shared (2 seeds)",ic,a,b,"diff %.3f sd %.4f"%((x-y).mean(),np.std(x-y,ddof=1))); sds.append(np.std(x-y,ddof=1))
for n in (20,40): print(n,"seeds: %.1f to %.1f points"%(280*min(sds)/n**.5,280*max(sds)/n**.5), "median %.1f"%(280*np.median(sds)/n**.5))
T=collections.defaultdict(list)
for r in P6: T[(r["net"],"exact" if r["arm"]=="path_mean" else "rl")].append(r["seconds"])
sec={k:np.mean(v) for k,v in T.items()}; print("seconds per 200k-step fit",{k:round(v,1) for k,v in sec.items()})
tb={net:np.mean([r["seconds"] for r in P6B if r["net"]==net]) for net in ("mlp","shared")}; print("10x",tb)
avg={net:(6*sec[(net,"rl")]+2*sec[(net,"exact")])/8 for net in ("mlp","shared")}; both=(avg["mlp"]+avg["shared"])/2; h=3600
items={"planted fast 8x3x2x2x20":(1920,1920*both/h),"planted slow 8x1x1x2x20":(320,320*both/h),"placebo 2x20":(40,40*both/h),"tuning planted 8x9x2x5":(720,720*both/h),"ten times samples 3x2x2x10":(120,60*(tb["mlp"]+tb["shared"])/h),"shipped PPO 3x2x10":(60,60*52/h),"industry tuning 8x9x2x5":(720,720*both*12/9/h),"industry walk-forward 8x13x10":(1040,1040*avg["shared"]*12/9/h),"ranked and v2 window 8x4x5":(160,160*avg["shared"]*1.3/h)}
print({k:(n,round(x,1)) for k,(n,x) in items.items()}); print("fits",sum(n for n,_ in items.values()),"hours %.1f plus Q1 about 1"%sum(x for _,x in items.values()))
import math
for rho in (.99,.95): print("rho",rho,{y:(round(math.sqrt(2*(1-rho)/y),3),"mde one-sided 5%% %.2f, first Holm step of 5 %.2f"%(2.486*math.sqrt(2*(1-rho)/y),3.168*math.sqrt(2*(1-rho)/y))) for y in (2,8,63.8)})
