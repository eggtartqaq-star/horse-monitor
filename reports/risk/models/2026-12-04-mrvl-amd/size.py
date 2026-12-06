from math import sqrt
cases = {
 'MRVL swing':  dict(S=130.0, w=0.167367, E=[145,154.03,155], FV=60, vol=[0.89,1.31]),
 'AMD swing':   dict(S=400.0, w=0.173144, E=[440,453.60,460], FV=115, vol=[0.76,1.30]),
 'MRVL LT':     dict(S=120.0, w=0.2811,   E=[154.03], FV=60, vol=[0.89,1.31]),
 'AMD LT':      dict(S=365.0, w=0.2054,   E=[453.60], FV=115, vol=[0.76,1.30]),
}
for k,c in cases.items():
    T = c['S']*(1-c['w'])
    print(f"{k}: tail exit T={T:.2f}")
    for E in c['E']:
        loss = 1-T/E; cap = 0.01/loss
        print(f"  E={E}: stopdist={1-c['S']/E:.2%} tailloss={loss:.2%} cap={cap:.3%} minLNW={100*(E-T):,.0f} | 10%:{10*E:,.0f} 20%band:{5*E:,.0f}")
        hl = 1-c['FV']/E
        print(f"    held-through to FV {c['FV']}: loss {hl:.2%} cap {0.01/hl:.3%} minLNW {100*(E-c['FV']):,.0f}")
        for v in c['vol']:
            var = 1.645*v/sqrt(252)
            print(f"    vol {v:.0%}: 95% 1d VaR {var:.2%} of position -> {var*cap:.2%} of LNW at cap")
