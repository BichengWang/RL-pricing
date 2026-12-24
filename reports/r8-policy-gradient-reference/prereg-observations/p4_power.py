"""P4: paired standard errors of the annualised Sharpe difference, from committed records, and what more years buy."""
import json, glob, math, sys, io, re
import numpy as np
from statistics import NormalDist
Z=NormalDist().inv_cdf
def sdiff(a,b,q): return math.sqrt(q)*(a.mean()/a.std(ddof=1)-b.mean()/b.std(ddof=1))
def boot(a,b,q,B=2000,block=21,seed=0):
    rng=np.random.default_rng(seed); n=len(a); k=math.ceil(n/block); s=rng.integers(0,n,(B,k)); i=((s[...,None]+np.arange(block))%n).reshape(B,-1)[:,:n]
    A,Bb=a[i],b[i]; return (math.sqrt(q)*(A.mean(1)/A.std(1,ddof=1)-Bb.mean(1)/Bb.std(1,ddof=1))).std(ddof=1)
mde=lambda se,alpha=.05: (Z(1-alpha)+Z(.8))*se
out={}
for t in ("us-sectors","us-multi-asset","crypto-majors","paper-2021"):
    rows={}; ser={}
    for f in sorted(glob.glob(f"repo/leaderboard/historical/{t}/*.json")):
        d=json.load(open(f)); 
        if d["submission"] not in ("ppo","a2c","sac","cvar-ppo","ppo-tuned","iql"): continue
        q=d["periods_per_year"]; e=np.array([r["equity"] for r in d["runs"]]); r=(e[:,1:]/e[:,:-1]-1); b=np.array(d["benchmark"]["equity"]); b=b[1:]/b[:-1]-1
        ser[d["submission"]]=r.mean(0); rows[d["submission"]]={"corr_1N":round(np.corrcoef(r.mean(0),b)[0,1],3),"se_vs_1N":round(boot(r.mean(0),b,q),3),"seed_sd_sharpe":round(float(np.std([math.sqrt(q)*x.mean()/x.std(ddof=1) for x in r],ddof=1)),3)}
    yrs=len(b)/q
    pp=[(k,round(boot(ser[k],ser["ppo"],q),3)) for k in ser if k!="ppo"]
    se=np.median([v["se_vs_1N"] for v in rows.values()]); out[t]={"years":round(yrs,2),"median_se_vs_1N":round(float(se),3),"mde80_one_sided_5pct":round(mde(se),3),"arms":rows,"se_vs_ppo":pp}
    print(t,json.dumps(out[t]))
# industry portfolios: monthly-rebalanced inverse volatility (a stand-in, not a study arm) against 1/N, 1927-1962 only
txt=open("french/12_Industry_Portfolios_Daily.csv").read().splitlines(); i=[k for k,l in enumerate(txt) if "Average Value Weighted Returns -- Daily" in l][0]; hdr=txt[i+1].split(",")[1:]; X=[];D=[]
for l in txt[i+2:]:
    p=l.split(","); 
    if not re.match(r"^\s*\d{8}\s*$",p[0]): break
    D.append(int(p[0])); X.append([float(v)/100 for v in p[1:]])
X=np.array(X); D=np.array(D); print("12 industries",hdr,D[0],D[-1],X.shape,"missing",int((X<-.99).sum()))
m=D<19630101; R=X[m]; n=len(R)
w=np.full(12,1/12.); eq=[];iv=[]; we=w.copy(); wi=w.copy(); months=D[m]//100
for t in range(63,n):
    if months[t]!=months[t-1]: s=R[t-63:t].std(0); wi=(1/s)/(1/s).sum(); we=w.copy()
    a=we@R[t]; b=wi@R[t]; eq.append(a); iv.append(b); we=we*(1+R[t])/(1+a); wi=wi*(1+R[t])/(1+b)
eq,iv=np.array(eq),np.array(iv); q=n/ ((D[m][-1]//10000)-1926.5+.99); print("sessions/yr before 1963 %.0f"%q)
se=boot(iv,eq,252); y=len(eq)/252; print("stand-in corr %.3f se over %.1f 252-session years %.3f"%(np.corrcoef(eq,iv)[0,1],y,se)); out["industries"]={"sessions":int(len(X)),"first":int(D[0]),"last":int(D[-1]),"sessions_from_1963":int((~m).sum()),"standin_se":round(float(se),3),"standin_years":round(y,1)}
yt=(~m).sum()/252
for t in ("us-sectors","us-multi-asset"):
    s=out[t]["median_se_vs_1N"]*math.sqrt(out[t]["years"]/yt); print(f"{t} arm-like SE rescaled to {yt:.1f} years: {s:.3f}, MDE80 {mde(s):.3f}")
json.dump(out,open("p4.json","w"),indent=1)
