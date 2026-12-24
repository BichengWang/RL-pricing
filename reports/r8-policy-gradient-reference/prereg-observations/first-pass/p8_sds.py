import json, collections, numpy as np
R=[json.loads(l) for l in open("p3.jsonl")]; V={(r["ic"],r["arm"],r["lr"],r["seed"]):r["final"]["test_excess"] for r in R if r["arm"]!="oracle"}
for ic in (0.05,0.1):
    for a,b in (("path_mean","ppo"),("path","ppo"),("path_mean","rtg"),("grpo","pooled"),("gspo","grpo"),("rloo","grpo"),("rtg","rloo")):
        d=[V[(ic,a,1e-3,s)]-V[(ic,b,1e-3,s)] for s in range(3)]; print(ic,a,"-",b,"mean %+.4f sd %.4f"%(np.mean(d),np.std(d,ddof=1)),"detectable at n=40 (two-sided 5%%, 80%% power) %.4f"%(2.80*np.std(d,ddof=1)/40**.5))
