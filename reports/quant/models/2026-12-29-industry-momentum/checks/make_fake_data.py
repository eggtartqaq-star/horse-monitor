# made-up monthly bars in the shared file format, for comparing the two versions
import numpy as np, pandas as pd, sys
POOL="XLB XLE XLF XLI XLK XLP XLU XLV XLY".split()
def make(seed,path,edge=0.0):
    rng=np.random.default_rng(seed); idx=pd.period_range('1998-12','2026-12',freq='M'); n=len(idx)
    mkt=rng.standard_t(5,n)*0.032+0.007; slow=np.zeros((n,9))
    for i in range(1,n): slow[i]=0.9*slow[i-1]+rng.normal(0,0.004,9)
    rows=[]
    def add(s,r,start):
        c=100*np.cumprod(1+r); o=np.r_[100,c[:-1]]*(1+rng.normal(0,0.004,n))
        for k,m in enumerate(idx):
            if m>=pd.Period(start,'M'): rows.append((s,str(m),round(o[k],6),round(max(o[k],c[k])*1.01,6),round(min(o[k],c[k])*.99,6),round(c[k],6),1000))
    for j,s in enumerate(POOL): add(s,mkt*rng.uniform(.6,1.3)+rng.normal(0,.03,n)+edge*slow[:,j],'1998-12')
    add('SPY',mkt+rng.normal(0,.005,n),'1993-02' if False else '1998-12'); add('QQQ',mkt*1.3+rng.normal(0,.03,n),'1999-03')
    b=np.abs(rng.normal(.002,.0002,n)); b[[150,200]]-=.003; add('BIL',b,'2007-05')
    pd.DataFrame(rows,columns='symbol month open high low close volume'.split()).to_csv(path,index=False)
for i,e in ((1,0.0),(2,0.6),(3,1.5)): make(i,f'/tmp/claude-0/s/864821482521/scratchpad/fake{i}.csv',e)
