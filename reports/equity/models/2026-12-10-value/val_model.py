"""INTU / MDT / WFC valuation model, 2026-12-10 (𢦀鳩仔, Dept 2).

RULES - FIXED BEFORE THE FIRST RUN. Do not tune to a target; change only to fix a bug, and log it.
R1 Discount rate. CoE = 10Y 5.0% + beta x ERP 4.75% (the 4 Dec convention, MU file 2026-11-17).
   beta = Blume-adjusted 5-year monthly beta (0.67 x raw + 0.33), floored at 0.80, capped at 1.50 (house).
   Raw betas: Yahoo 5Y monthly, search extract 2026-12-10, page not opened (finance.yahoo.com unreachable).
   Floor reason: the Owner's book is concentrated (idiosyncratic risk is borne), and low betas are
   poorly measured (MDT: 0.13 daily/14m [T], 0.38 weekly/250w [S], 0.57 monthly/5y [S]).
   FCF used is after interest (levered), so it is discounted at CoE and net debt is NOT deducted again.
   No rounding of the rate. The house 12% is shown in every sensitivity table.
R2 INTU, MDT: 10-year FCF-to-equity DCF, mid-year timing (first flow at t=0.4), Gordon terminal on FCF
   (FCF is already net of capex and working capital). INTU FCF = book-tax FCF after SBC (巴爺爺).
   MDT FCF = FY26 FCF/share $4.21 (巴爺爺), held per share through the MiniMed split-off
   (assumed value-neutral per share: 4.3% of shares retired for the business). MDT SBC NOT OBTAINED
   (sec.gov unreachable); shown as a per-$100M sensitivity, not deducted.
R3 WFC: excess-return model on tangible book. Value = TBVPS x (ROTCE - g) / (CoE - g), i.e. residual
   income with constant ROTCE. Base uses DELIVERED ROTCE, not the 17-18% target.
R4 Scenarios bear/base/bull with weights below; weighted value = probability-weighted.
R5 Comps leg (P/E). Peer set from the firm's own files, not chosen by me: INTU = 老詹's software basket
   (ADBE, CRM, NOW); WFC = value-picks bank set (JPM, BAC, C); MDT = device peers in the Webull
   snapshot (ABT, ISRG). Multiple = median peer Webull TTM P/E (10 Dec intraday). EPS = the name's
   normalised EPS from 巴爺爺 on a GAAP basis (MDT: $3.64 ex-gain, charges charged).
   Comps are used only if >= 3 same-industry peers (MDT has 2 -> reported, not averaged).
R6 Central = 2/3 model + 1/3 comps point (the 4 Dec rule); model-only where R5 fails.
   Range low/high = same blend of (model at CoE+1pt, comps low) and (model at CoE-1pt, comps high);
   comps band = median P/E x [normalised EPS, forward/run-rate EPS on the same basis]. Rounded to $5.
R7 Margin of safety = (central - price) / central. Buy-below = central x (1 - required).
   Required (菲比斯): INTU 35% (40% if the BASE case assumes TurboTax/Credit Karma re-acceleration:
   it does not); MDT 30% (35% if non-GAAP EPS without charges is used: it is not); WFC 35% (40% if
   the base capitalises the target ROTCE: it does not). Gate = MoS at today's price >= required.
R8 Price-attractiveness score = min(100, 50 x central / price): 50 = price at central. Check against
   4 Dec: AMD 50x115/453.60 = 12.7 (filed 12); MRVL 50x61/154.03 = 19.8 (filed 22, flagged 2-4 high).
   MoS score (6 Dec rule) = min(100, 50 x buy-below / price).
Prices: Webull snapshot_102.json, 10 Dec intraday ~13:06 ET (NOT closes); 9 Dec closes shown too.
"""
import statistics as st

ERP, RF = 0.0475, 0.05
RAW_BETA = {'INTU': 0.98, 'MDT': 0.57, 'WFC': 0.92}           # Yahoo 5Y monthly, search extract [S]

def coe(raw):
    b = min(1.50, max(0.80, 0.67 * raw + 0.33))
    return b, RF + b * ERP

PRICE = {'INTU': 274.01, 'MDT': 90.32, 'WFC': 77.07}           # 10 Dec intraday, snapshot_102.json
CLOSE_9DEC = {'INTU': 284.44, 'MDT': 93.00, 'WFC': 79.37}      # pre_close in the same snapshot
REQ = {'INTU': 0.35, 'MDT': 0.30, 'WFC': 0.35}
STOP = {'INTU': 265.0, 'MDT': 88.0, 'WFC': 75.0}               # 老詹, close basis

# ---- peers (Webull snapshot_102.json pe_ratio, 10 Dec intraday) ----
PEERS = {'INTU': {'ADBE': 10.954, 'CRM': 14.975, 'NOW': 58.062},
         'WFC': {'JPM': 12.778, 'BAC': 10.935, 'C': 10.974},    # C: eps_ttm field reads 0, P/E basis unclear
         'MDT': {'ABT': 38.117, 'ISRG': 47.943}}
EPS = {'INTU': (18.27, 20.24),   # normalised; FY27 GAAP guidance midpoint (巴爺爺)
       'WFC': (6.83, 7.48),      # normalised; Q3 x4 run-rate (巴爺爺)
       'MDT': (3.64, 3.64)}      # ex-gain GAAP, charges charged (巴爺爺)

# ---- INTU inputs (US$M) ----
INTU_REV0 = 4651 + 8558 + 4354 + 4354          # TTM to 31 Oct 2026 = 21,917 [W]
INTU_FCF0 = 5712                               # book-tax FCF after ~2,020 SBC (巴爺爺)
INTU_M0 = INTU_FCF0 / INTU_REV0                # 26.1%
INTU_SH = 268.0                                # Q1 FY27 diluted, M [W]
INTU = {  # g = explicit revenue growth y1-y5 (then linear fade to gt by y10); m = FCF margin target, ramp yrs
  'bear': dict(w=0.30, g=[0.03, -0.02, -0.03, -0.01, 0.02], gt=0.020, m=0.19, ramp=4),
  'base': dict(w=0.50, g=[0.08, 0.07, 0.065, 0.06, 0.055], gt=0.030, m=0.28, ramp=3),
  'bull': dict(w=0.20, g=[0.09, 0.10, 0.10, 0.09, 0.08], gt=0.035, m=0.31, ramp=4),
}
# ---- MDT inputs (per share) ----
MDT_FCF0 = 4.21                                # FY26 FCF 5,427 / 1,288.1M (巴爺爺)
MDT_SH = 1225.4                                # post split-off [W]
MDT = {   # g = FCF/share growth y1-y5, then fade to gt by y10
  'bear': dict(w=0.25, g=[-0.03, 0.02, 0.02, 0.02, 0.02], gt=0.020),
  'base': dict(w=0.50, g=[0.055, 0.055, 0.05, 0.05, 0.045], gt=0.030),
  'bull': dict(w=0.25, g=[0.08, 0.08, 0.075, 0.07, 0.065], gt=0.035),
}
# ---- WFC inputs ----
WFC_TBVPS = 44.46                              # 30 Sep 2026, secondary; 巴爺爺 own est. 44.54
WFC = {
  'bear': dict(w=0.25, rotce=0.125, g=0.030),
  'base': dict(w=0.50, rotce=0.155, g=0.035),  # delivered: 6.83/44.46 = 15.4%; FY25 15%; Q3 16.3%
  'bull': dict(w=0.25, rotce=0.175, g=0.040),  # the 17-18% target
}

T0 = 0.4   # first flow ~ mid-NTM (Nov-26 to Oct-27) from 10 Dec

def fade(first, gt, n=10):
    rest = n - len(first)
    return first + [first[-1] + (gt - first[-1]) * (i + 1) / rest for i in range(rest)]

def pv_stream(flows, gt, r):
    pv = sum(f / (1 + r) ** (T0 + k) for k, f in enumerate(flows))
    tv = flows[-1] * (1 + gt) / (r - gt)
    pv_tv = tv / (1 + r) ** (T0 + len(flows) - 1 + 0.5)
    return pv + pv_tv, pv_tv / (pv + pv_tv)

def intu_val(s, r, scale=1.0, mshift=0.0):
    p = INTU[s]; gs = [g * scale for g in fade(p['g'], p['gt'])]
    rev, flows = INTU_REV0, []
    for k, g in enumerate(gs):
        rev *= 1 + g
        m = INTU_M0 + (p['m'] + mshift - INTU_M0) * min(k + 1, p['ramp']) / p['ramp']
        flows.append(rev * m)
    eq, tvs = pv_stream(flows, p['gt'], r)
    return eq / INTU_SH, tvs, flows

def mdt_val(s, r, scale=1.0, fcf0=MDT_FCF0):
    p = MDT[s]; gs = [g * scale for g in fade(p['g'], p['gt'])]
    f, flows = fcf0, []
    for g in gs:
        f *= 1 + g; flows.append(f)
    v, tvs = pv_stream(flows, p['gt'], r)
    return v, tvs, flows

def wfc_val(s, r, rotce=None):
    p = WFC[s]; ro = p['rotce'] if rotce is None else rotce
    return WFC_TBVPS * (ro - p['g']) / (r - p['g'])

def weighted(name, r, **kw):
    sc = {'INTU': INTU, 'MDT': MDT, 'WFC': WFC}[name]
    f = {'INTU': lambda s: intu_val(s, r, **kw)[0], 'MDT': lambda s: mdt_val(s, r, **kw)[0],
         'WFC': lambda s: wfc_val(s, r, **kw)}[name]
    vals = {s: f(s) for s in sc}
    return sum(sc[s]['w'] * vals[s] for s in sc), vals

def comps(name):
    pes = list(PEERS[name].values()); med = st.median(pes)
    lo_eps, hi_eps = EPS[name]
    return dict(n=len(pes), med=med, point=med * lo_eps, lo=med * min(lo_eps, hi_eps), hi=med * max(lo_eps, hi_eps),
                use=len(pes) >= 3)

def implied_r(name, price, s='base'):
    lo, hi = 0.03, 0.30
    f = {'INTU': lambda r: intu_val(s, r)[0], 'MDT': lambda r: mdt_val(s, r)[0], 'WFC': lambda r: wfc_val(s, r)}[name]
    for _ in range(100):
        mid = (lo + hi) / 2
        lo, hi = (mid, hi) if f(mid) > price else (lo, mid)
    return mid

def r5(x):
    return 5 * round(x / 5)

def run():
    out = {}
    for n in ['INTU', 'MDT', 'WFC']:
        beta, r = coe(RAW_BETA[n])
        wv, vals = weighted(n, r)
        w_lo, _ = weighted(n, r + 0.01)
        w_hi, _ = weighted(n, r - 0.01)
        c = comps(n)
        if c['use']:
            central = 2 / 3 * wv + 1 / 3 * c['point']
            lo = 2 / 3 * w_lo + 1 / 3 * c['lo']; hi = 2 / 3 * w_hi + 1 / 3 * c['hi']
        else:
            central, lo, hi = wv, w_lo, w_hi
        px = PRICE[n]; bb = central * (1 - REQ[n])
        out[n] = dict(beta=beta, r=r, vals=vals, wv=wv, w_lo=w_lo, w_hi=w_hi, comps=c, central=central,
                      lo=lo, hi=hi, rng=(r5(lo), r5(hi)), mos=(central - px) / central,
                      mos_close=(central - CLOSE_9DEC[n]) / central, bb=bb,
                      score=min(100, 50 * central / px), mos_score=min(100, 50 * bb / px),
                      gate=(central - px) / central >= REQ[n], r_impl=implied_r(n, px),
                      v12=weighted(n, 0.12)[0])
    return out

if __name__ == '__main__':
    o = run()
    for n, d in o.items():
        c = d['comps']
        print(f"\n===== {n}  price {PRICE[n]}  (9 Dec close {CLOSE_9DEC[n]}) =====")
        print(f"beta raw {RAW_BETA[n]} -> used {d['beta']:.3f}; CoE {d['r']:.4%}; house-12% weighted {d['v12']:.1f}")
        print("scenarios: " + ", ".join(f"{s} {v:.1f}" for s, v in d['vals'].items()) + f" | weighted {d['wv']:.1f}"
              f" (CoE+1pt {d['w_lo']:.1f}, CoE-1pt {d['w_hi']:.1f})")
        print(f"comps: peers {PEERS[n]} median P/E {c['med']:.2f} x EPS {EPS[n]} -> point {c['point']:.1f}, band {c['lo']:.1f}-{c['hi']:.1f}; used={c['use']}")
        print(f"CENTRAL {d['central']:.1f}; range raw {d['lo']:.1f}-{d['hi']:.1f} -> ${d['rng'][0]}-{d['rng'][1]}")
        print(f"MoS today {d['mos']:.1%} (9 Dec close {d['mos_close']:.1%}); required {REQ[n]:.0%}; buy-below {d['bb']:.2f}; "
              f"GATE {'YES' if d['gate'] else 'NO'}; price/central {PRICE[n]/d['central']:.3f}")
        print(f"price score {d['score']:.1f}; MoS score {d['mos_score']:.1f}; implied base CoE at price {d['r_impl']:.2%}; stop {STOP[n]}")
    # detail
    print("\n--- INTU scenario detail (TV share; FCF y1, y5, y10 $M; FCF/share y1) ---")
    r = o['INTU']['r']
    for s in INTU:
        v, tvs, fl = intu_val(s, r)
        print(f"{s}: {v:.1f}  TV {tvs:.0%}  FCF y1 {fl[0]:.0f} y5 {fl[4]:.0f} y10 {fl[9]:.0f}  ps y1 {fl[0]/INTU_SH:.2f}")
    print(f"INTU base FCF margin TTM {INTU_M0:.2%}; TTM rev {INTU_REV0}")
    print("--- MDT scenario detail ---")
    r = o['MDT']['r']
    for s in MDT:
        v, tvs, fl = mdt_val(s, r)
        print(f"{s}: {v:.1f}  TV {tvs:.0%}  FCF/sh y1 {fl[0]:.2f} y5 {fl[4]:.2f} y10 {fl[9]:.2f}")
    d100 = 100 / MDT_SH
    print(f"MDT SBC sensitivity: each $100M = ${d100:.3f}/share FCF -> weighted value change "
          f"{weighted('MDT', o['MDT']['r'])[0] - weighted('MDT', o['MDT']['r'], fcf0=MDT_FCF0 - d100)[0]:.2f}")
    print(f"MDT unfloored beta {0.67*0.57+0.33:.3f} -> CoE {RF+(0.67*0.57+0.33)*ERP:.4%} -> weighted {weighted('MDT', RF+(0.67*0.57+0.33)*ERP)[0]:.1f}")
    print("--- WFC P/TBV by scenario ---")
    r = o['WFC']['r']
    for s, p in WFC.items():
        print(f"{s}: P/TBV {(p['rotce']-p['g'])/(r-p['g']):.3f} -> {wfc_val(s, r):.1f}; P/E on 6.83 {wfc_val(s, r)/6.83:.1f}x")
    print(f"WFC price P/TBV {PRICE['WFC']/WFC_TBVPS:.3f}; base P/E implied {o['WFC']['vals']['base']/6.83:.1f}x")
    # sensitivity
    print("\n=== Sensitivity: weighted $/share; rows CoE, cols growth scale x0.7 x0.85 x1 x1.15 x1.3 ===")
    for n in ['INTU', 'MDT']:
        r = o[n]['r']; print(n)
        for rr in [r - 0.01, r, r + 0.01, r + 0.02, 0.12]:
            print(f"  {rr:.2%}: " + "  ".join(f"{weighted(n, rr, scale=sc)[0]:6.0f}" for sc in [0.7, 0.85, 1.0, 1.15, 1.3]))
    print("INTU FCF-margin shift (weighted, at CoE): " + "  ".join(
        f"{d:+.0%}: {sum(INTU[s]['w']*intu_val(s, o['INTU']['r'], mshift=d)[0] for s in INTU):.0f}" for d in [-0.04, -0.02, 0, 0.02, 0.04]))
    print("WFC base scenario $/share (g 3.5%); rows CoE, cols ROTCE 12.5 14.0 15.5 16.3 17.5")
    r = o['WFC']['r']
    for rr in [r - 0.01, r, r + 0.01, r + 0.02, 0.12]:
        print(f"  {rr:.2%}: " + "  ".join(f"{wfc_val('base', rr, rotce=x):6.1f}" for x in [0.125, 0.14, 0.155, 0.163, 0.175]))
    # 4 Dec score check
    print(f"\nR8 check: AMD {50*115/453.60:.1f} (filed 12); MRVL {50*61/154.03:.1f} (filed 22)")
