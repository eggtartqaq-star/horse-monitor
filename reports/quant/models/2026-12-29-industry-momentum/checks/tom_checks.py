import sys, json, math, hashlib, copy
sys.dont_write_bytecode = True
sys.path.insert(0, "/home/user/horse-monitor/reports/quant/models/2026-12-29-industry-momentum")
import numpy as np, pandas as pd, tom_check as T
S="/tmp/claude-0/s/864821482521/scratchpad/"
def trunc(data,k):
    return {s:{"start":d["start"],"open":d["open"][:len(d["open"])-k],"close":d["close"][:len(d["close"])-k]} for s,d in data.items()}
STR=dict(T.PORTFOLIOS); 
for k in T.HOLDS:
    for l in T.LOOKBACKS: STR[f"top{k} / {l}"]=T.momentum(l,k)
rng=np.random.default_rng(1)
for i in (1,2,3):
    data=T.load(S+f"fake{i}.csv"); mk=T.Market(data); n=mk.n
    # A. weights: remove everything after t / replace everything after t with noise
    bad=cnt=0
    full={k:[w(mk,t) for t in range(12,n)] for k,w in STR.items()}
    for t in range(12,n):
        mt=T.Market(trunc(data,n-1-t)); assert mt.n==t+1
        noisy=copy.deepcopy(mk)
        for s in noisy.close:
            noisy.close[s]=noisy.close[s].copy(); noisy.open[s]=noisy.open[s].copy()
            noisy.close[s][t+1:]*=rng.lognormal(0,1,n-1-t); noisy.open[s][t+1:]*=rng.lognormal(0,1,n-1-t)
        for k,w in STR.items():
            cnt+=1; bad+= (w(mt,t)!=full[k][t-12]) or (w(noisy,t)!=full[k][t-12])
    # sensitivity: does the check catch a planted peek? 
    peek=0
    for t in range(12,n-1):
        def cheat(m,t): 
            u=min(t+1,m.n-1); sc={s:m.close[s][u]/m.close[s][t-12] for s in T.FUNDS}; return sorted(T.FUNDS,key=lambda s:(-sc[s],s))[:3]
        peek+= cheat(T.Market(trunc(data,n-1-t)),t)!=cheat(mk,t)
    # B. values: path on truncated data equals the first part of full path (BIL repair may move last 3 months)
    cr,_=T.bil_returns(data["BIL"]); worst=worst3=0
    for cut in (1,2,3,4,10,60,150,250):
        dt=trunc(data,cut) if len(data["BIL"]["close"])>cut+1 else None
        if dt is None: continue
        crt,_=T.bil_returns(dt["BIL"]); mt=T.Market(dt)
        for k,w in T.PORTFOLIOS.items():
            a=T.simulate(mk,w,cr,T.RATE); b=T.simulate(mt,w,crt,T.RATE)
            d=np.abs(a[:len(b)]/b-1); worst=max(worst,d[:-3].max()); worst3=max(worst3,d.max())
    print(f"fake{i}: weight checks {cnt}, changed {bad}; planted peek caught {peek} of {n-13}; value diff older months {worst:.1e}, last 3 months {worst3:.1e}")
    # C. independent vectorised re-simulation (pandas returns-based accounting)
    df=pd.read_csv(S+f"fake{i}.csv"); df=df[df.month<="2026-11"]
    C=df.pivot(index="month",columns="symbol",values="close"); O=df.pivot(index="month",columns="symbol",values="open")
    b=C.BIL.pct_change(fill_method=None); r=b.dropna(); med=r.rolling(7,center=True,min_periods=1).median(); fix=r.where(~(med-r>.0015),med)
    out=json.load(open(S+f"tom{i}.json")); assert list(r.index[med-r>.0015])==out["bil_repaired"]
    b=fix.reindex(C.index).fillna(0.)
    F=T.FUNDS
    mom=(C[F].shift(1)/C[F].shift(12)-1); rank=mom.rank(axis=1,ascending=False,method="first")
    gate=~(C.SPY<C.SPY.rolling(10).mean())
    W={"M1":(rank<=3)*.3,"C":mom.notna()*.1}; W["M2"]=W["M1"].mul(gate,axis=0); W["Cgate"]=W["C"].mul(gate,axis=0)
    W["SPY90"]=pd.DataFrame({"SPY":0.9*mom.notna().all(axis=1)})
    for k,w in W.items():
      for rate,key in ((.00108,None),(.002,"20")):
        if key and k=="SPY90": continue
        idx=C.index[12:]; v=1.; wo=None; path=[1.]
        for a_,b_ in zip(idx[:-1],idx[1:]):
            wt=w.loc[a_].to_numpy(float); c=list(w.columns)
            gap=(O.loc[b_,c]/C.loc[a_,c]).to_numpy(float); intr=(C.loc[b_,c]/O.loc[b_,c]).to_numpy(float)
            we=np.zeros(len(c)) if wo is None else wo         # end-of-month actual weights
            vo=v*(we@gap+1-we.sum()); now=v*we*gap/vo
            fee=rate*np.abs(wt-now).sum()
            hold=wt*intr; csh=(1-wt.sum()-fee)*(1+b[b_]); v=vo*(hold.sum()+csh); wo=hold/(hold.sum()+csh); path.append(v)
        p=np.array(path); N=len(p)-1; cg=p[-1]**(12/N)-1
        tgt=out["cagr_20bp"][k] if key else out[k]["cagr"]
        assert abs(cg-tgt)<1e-12,(k,cg,tgt)
        if not key:
            j=list(idx[1:]).index("2013-06")+1
            assert abs(p[j]**(12/j)-1-out[k]["cagr_h1"])<1e-12 and abs((p[-1]/p[j])**(12/(N-j))-1-out[k]["cagr_h2"])<1e-12
            assert abs((pd.Series(p)/pd.Series(p).cummax()-1).min()-out[k]["worst_drop"])<1e-12; W[k]=p
    for k in("M1","M2"):
        x=np.diff(W[k])/W[k][:-1]-np.diff(W["C"])/W["C"][:-1]; N=len(x); m=sum(x)/N
        s=sum((x[a]-m)*(x[q]-m)*(1-abs(a-q)/4) for a in range(N) for q in range(max(0,a-3),min(N,a+4)))/N
        assert abs(m/math.sqrt(s/N)-out[k]["nw_t"])<1e-9
    assert abs(out["variants"]["top3 / 12-1m"]-(out["M1"]["cagr"]-out["C"]["cagr"]))<1e-15 and len(out["variants"])==20
    print("  second accounting method agrees; repaired",out["bil_repaired"],"N",out["months"],out["first_trade"])
# D. t distribution: critical values and numerical integral
f=lambda x,d: math.exp(math.lgamma((d+1)/2)-math.lgamma(d/2))/math.sqrt(d*math.pi)*(1+x*x/d)**(-(d+1)/2)
for t in (-2.2,-.3,0,.5,1.650,1.967,3.5):
    g=np.linspace(0,abs(t),200001); y=np.array([f(z,322) for z in g]); a=.5-np.trapezoid(y,g); a=a if t>=0 else 1-a
    assert abs(a-T.t_upper(t,322))<1e-10,(t,a,T.t_upper(t,322))
print("p at 1.967 and 1.650:",T.t_upper(1.967,322),T.t_upper(1.650,322))
assert T.holm(.02,.04)==(True,True) and T.holm(.04,.02)==(True,True) and T.holm(.03,.04)==(False,False) and T.holm(.06,.01)==(False,True)
# E. inputs: December junk, row order, missing month, tie
d=pd.read_csv(S+"fake1.csv"); d.loc[d.month=="2026-12",["open","close"]]=1e6; d.sample(frac=1,random_state=1).to_csv(S+"tom_test/shuf.csv",index=False)
assert T.run(T.load(S+"tom_test/shuf.csv"))==T.run(T.load(S+"fake1.csv")); print("December junk and row order: no effect")
d[~((d.symbol=="XLK")&(d.month=="2010-03"))].to_csv(S+"tom_test/miss.csv",index=False)
try: T.load(S+"tom_test/miss.csv"); print("BAD: missing month accepted")
except SystemExit: pass
x=T.load(S+"fake1.csv")
for s in T.FUNDS+["SPY"]: x[s]=dict(x[s],close=np.full_like(x[s]["close"],7.),open=np.full_like(x[s]["open"],7.))
m=T.Market(x); print("tie ->",m.top(20,"12m",4),"gate on tie open:",m.gate_open(20))
p=T.simulate(m,T.PORTFOLIOS["C"],{},T.RATE); print("flat prices, first month value", p[1], "expected", 1-.9*.00108)
