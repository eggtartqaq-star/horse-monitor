#!/usr/bin/env python3
"""META FCFF DCF -- 2026-12-11 -- 𢦀鳩仔 (Dept 2), phase 2 of 2.

Rules R1-R9: reports/equity/2026-12-11-meta-valuation-rules.md, committed alone in 9991a1e
before any value was computed. Applied as written. Where the rules are silent, the gap-fill is
marked GAP and was fixed in this script before the first run (listed in the report, section 2).

Run:  python3 -I reports/equity/models/2026-12-11-meta/val_model.py
Data: webull/META_{is_q,is_a,cf_q,cf_a,bs_q}.json [W]. META_targets.json / META_rating.json are
      NOT opened (R9). Other inputs are cited to the firm's 2026-12-11 reports.
"""
import json
import os

HERE = os.path.dirname(os.path.abspath(__file__))
WB = os.path.join(HERE, "webull")


def load(fn):
    with open(os.path.join(WB, fn), encoding="utf-8") as fh:
        return json.load(fh)


def b(x):  # Webull strings in USD -> $B
    return float(x) / 1e9 if x not in (None, "") else 0.0


is_q, is_a, cf_q, cf_a, bs_q = (load(f"META_{k}.json") for k in ("is_q", "is_a", "cf_q", "cf_a", "bs_q"))
assert is_q[0]["end_date"] == "2026-09-30" and bs_q[0]["end_date"] == "2026-09-30"

# ---------------------------------------------------------------- inputs [W] and firm reports
PRICE = {"11 Dec intraday": 664.00, "10 Dec close": 649.34}          # datapack [W]
RATE_HOUSE = 0.120                                                     # R3, binding (CRO 10 Dec)
RATE_OWN = 0.113                                                       # R3: 5.0% + 1.32 x 4.75% (250 daily)
TAX = 0.17            # 巴爺爺 [R1]: Q3 ex-charge rate 17%; R1 floor 15%
SEVERANCE_Q2 = 1.18   # 巴爺爺 [R3]: Q2'26 ex-items add-back
RL_TTM = 6.02 + 4.03 + 4.62 + 4.13      # 巴爺爺 [R10]: Reality Labs op. loss Q4'25..Q3'26 = 18.80
Q4_REV = (73 + 76) / 2                  # Q4'26 revenue guide [R1]
FY26_EXP = (175 + 179) / 2              # FY26 total-expense guide incl. legal charges [R1]
FY26_CAPEX_GUIDE = (135 + 145) / 2      # incl. finance-lease principal [R1]
CAPEX_9M_INCL_FL = 85.83                # Peter [2-5] / 巴爺爺
LEGAL = (52 + 60) / 2                   # The dictator s.4, worst-plausible, undiscounted (ESTIMATE)
LEASES_NC = 279.0 + 68.0                # 巴爺爺 [R8]: signed, not commenced (30 Jun) + July
LEASE_KD, LEASE_TERM, LEASE_DEFER = 0.06, 15, 2   # GAP: PV basis (notes 4.55-7.50% [R2,R7])
WEIGHTS = {"bear": 0.25, "base": 0.50, "bull": 0.25}                  # R5

# ---------------------------------------------------------------- TTM base (Webull)
q4 = is_q[:4]                                       # Q4'25..Q3'26
REV_TTM = sum(b(r["revenue"]) for r in q4)
OPINC_TTM = sum(b(r["op_income"]) for r in q4)
UNUSUAL_TTM = sum(b(r.get("unusual_expense_income")) for r in q4)    # 9.89 + 2.40 legal
OPINC_EX = OPINC_TTM + UNUSUAL_TTM + SEVERANCE_Q2                    # 92.85 = 巴爺爺's ex-items
M_APPS = (OPINC_EX + RL_TTM) / REV_TTM              # Apps margin on total revenue (RL revenue not split)
DA_TTM_REP = sum(b(r["dna"]) for r in cf_q[:4])
REV_PRIOR_TTM = sum(b(r["revenue"]) for r in is_q[4:8])
G_TTM = REV_TTM / REV_PRIOR_TTM - 1                 # bull years 1-2
REV_9M26 = sum(b(r["revenue"]) for r in is_q[:3])
OPINC_9M26 = sum(b(r["op_income"]) for r in is_q[:3])
REV_Q4_25 = b(is_q[3]["revenue"])
REV0 = REV_9M26 + Q4_REV                             # FY2026E = year 0
G1_BASE = Q4_REV / REV_Q4_25 - 1                     # guidance-implied growth (Q4 y/y)

capex_q_hist = [-b(r["capex"]) for r in cf_q]       # newest first, Q4'24..Q3'26
CAPEX_9M26 = sum(capex_q_hist[:3])
FL_9M = CAPEX_9M_INCL_FL - CAPEX_9M26                # finance-lease principal, 9M
Q4_CAPEX = FY26_CAPEX_GUIDE - CAPEX_9M_INCL_FL - FL_9M / 3   # Webull basis (PP&E purchases)
C0 = (CAPEX_9M26 + Q4_CAPEX) / REV0                  # 2026E intensity, start of fade
fy25 = is_a[0]
assert fy25["end_date"] == "2025-12-31"
C_MID = -b(cf_a[0]["capex"]) / b(fy25["revenue"])    # GAP: mid-cycle = FY2025 intensity (34.7%)

bs = bs_q[0]
NET_DEBT = b(bs["total_debt"]) - b(bs["cash_st_invest"])
LT_INV = b(bs["lt_invest"])                           # non-operating (incl. Scale AI stake)
GROSS_PPE = b(bs["ppe_gross"])
SHARES = b(is_q[0]["diluted_avg_shares"])            # R1: Webull diluted
LEASE_PV = (LEASES_NC / LEASE_TERM) * (1 - (1 + LEASE_KD) ** -LEASE_TERM) / LEASE_KD / (1 + LEASE_KD) ** LEASE_DEFER

# ---------------------------------------------------------------- R2: D&A by capex vintage
# Quarterly vintages 2021Q1..2026Q3 (2021-24 annual capex split evenly), straight-line, in-service lag.
hist = []
for r in reversed(cf_a):                              # 2021..2025 annual
    y = int(r["fiscal_year"])
    if y <= 2024:
        hist += [-b(r["capex"]) / 4] * 4
hist += list(reversed(capex_q_hist[:7]))             # Q1'25..Q3'26
DA_ANN = {int(r["fiscal_year"]): b(r["dna"]) for r in cf_a}
DA_Q = list(reversed([b(r["dna"]) for r in cf_q[:7]]))   # Q1'25..Q3'26


def da_series(capex_q, life, lag, legacy0):
    n = len(capex_q)
    out = [0.0] * n
    nq = int(round(4 * life))
    for i, c in enumerate(capex_q):
        for j in range(i + lag, min(n, i + lag + nq)):
            out[j] += c / nq
    for i in range(n):                                # pre-2021 assets retire linearly
        out[i] += max(0.0, legacy0 * (1 - i / (4 * life)))
    return out


def calibrate():
    best = None
    for lag in range(0, 7):
        for l10 in range(50, 141, 5):
            life = l10 / 10
            v = da_series(hist, life, lag, 0.0)
            legacy0 = (DA_ANN[2021] - sum(v[:4])) / 4
            m = da_series(hist, life, lag, legacy0)
            err = [(sum(m[4 * k:4 * k + 4]) - DA_ANN[2021 + k]) / DA_ANN[2021 + k] for k in (1, 2, 3)]
            err += [(m[16 + k] - DA_Q[k]) / DA_Q[k] for k in range(7)]
            rmse = (sum(e * e for e in err) / len(err)) ** 0.5
            if best is None or rmse < best[0]:
                best = (rmse, life, lag, legacy0)
    return best


RMSE, LIFE, LAG, LEGACY0 = calibrate()
DA_TTM_MODEL = sum(da_series(hist, LIFE, LAG, LEGACY0)[-4:])   # model Q4'25..Q3'26
DA_REF = DA_TTM_MODEL / REV_TTM                                 # catch-up reference

# ---------------------------------------------------------------- R5 scenarios
SCN = {
    #        margin k, bear cut, capex yrs to mid, terminal g, RONIC (None = rate), bear life cut
    "bear": dict(k=1.0, cut=0.03, n=7, g=0.025, ronic=None, life_cut=1.0),
    "base": dict(k=1.0, cut=0.00, n=5, g=0.030, ronic=0.15, life_cut=0.0),
    "bull": dict(k=0.5, cut=0.00, n=3, g=0.035, ronic=0.20, life_cut=0.0),
}


def growth_path(s, gscale=1.0):
    base = [G1_BASE + (0.030 - G1_BASE) * (t - 1) / 9 for t in range(1, 11)]
    if s == "base":
        g = base
    elif s == "bear":   # half of base; one -5% year (yr 2); fades to 2.5% (floor)
        g = [0.5 * base[0], -0.05] + [max(0.025, 0.5 * x) for x in base[2:]]
    else:               # TTM growth for 2 years, linear fade to 3.5% by yr 10
        g = [G_TTM, G_TTM] + [G_TTM + (0.035 - G_TTM) * (t - 2) / 8 for t in range(3, 11)]
    return [x * gscale for x in g]


def rl_path(s, revs):
    if s == "base":
        return [RL_TTM if t <= 5 else RL_TTM * (1 - 0.5 * (t - 5) / 5) for t in range(1, 11)]
    if s == "bear":
        return [RL_TTM * rv / REV_TTM for rv in revs]
    return [RL_TTM * (1 - t / 10) for t in range(1, 11)]


def run(s, r, gscale=1.0, cscale=1.0, include_leases=True, detail=False):
    p = SCN[s]
    g = growth_path(s, gscale)
    revs, rv = [], REV0
    for x in g:
        rv *= 1 + x
        revs.append(rv)
    cap_int = [(C0 + (C_MID - C0) * min(t, p["n"]) / p["n"]) * cscale for t in range(1, 11)]
    capex = [c * rv for c, rv in zip(cap_int, revs)]
    life = LIFE - p["life_cut"]
    q_capex = hist + [Q4_CAPEX] + [c / 4 for c in capex for _ in range(4)]
    daq = da_series(q_capex, life, LAG, LEGACY0)
    i0 = len(hist)                                   # index of Q4'26
    da_q4 = daq[i0]
    da = [sum(daq[i0 + 1 + 4 * k:i0 + 5 + 4 * k]) for k in range(10)]
    rl = rl_path(s, revs)
    ebit, fcff = [], []
    for t in range(10):
        catch = da[t] / revs[t] - DA_REF
        m = M_APPS - p["k"] * catch - p["cut"]
        e = revs[t] * m - rl[t]
        ebit.append(e)
        fcff.append(e * (1 - TAX) + da[t] - capex[t])            # dWC = 0 (GAP)
    # Q4'26 stub (Oct-Dec): guide-implied EBIT, guided capex, model D&A; ~undiscounted
    ebit_q4 = Q4_REV - (FY26_EXP - (REV_9M26 - OPINC_9M26))
    stub = ebit_q4 * (1 - TAX) + da_q4 - Q4_CAPEX
    pv = sum(f / (1 + r) ** (t + 1) for t, f in enumerate(fcff))
    ronic = r if p["ronic"] is None else p["ronic"]
    nopat11 = ebit[-1] * (1 - TAX) * (1 + p["g"])
    tv = nopat11 * (1 - p["g"] / ronic) / (r - p["g"])          # R2 terminal: capex = D&A + g/RONIC x NOPAT
    pv_tv = tv / (1 + r) ** 10
    ev = pv + pv_tv + stub
    claims = NET_DEBT + LEGAL + (LEASE_PV if include_leases else 0.0) - LT_INV
    vps = (ev - claims) / SHARES
    if detail:
        return dict(vps=vps, revs=revs, g=g, capex=capex, cap_int=cap_int, da=da, ebit=ebit, fcff=fcff,
                    rl=rl, stub=stub, pv=pv, pv_tv=pv_tv, ev=ev, tv_share=pv_tv / (pv + pv_tv))
    return vps


def weighted(r, **kw):
    return sum(w * run(s, r, **kw) for s, w in WEIGHTS.items())


def rnd5(x):
    return 5 * round(x / 5)


def solve(fn, lo, hi, target):
    for _ in range(80):
        mid = (lo + hi) / 2
        if (fn(mid) - target) * (fn(lo) - target) <= 0:
            hi = mid
        else:
            lo = mid
    return (lo + hi) / 2


if __name__ == "__main__":
    print("== Inputs")
    print(f"Rev TTM {REV_TTM:.2f}  prior TTM {REV_PRIOR_TTM:.2f}  g_TTM {G_TTM:.1%}  FY26E {REV0:.2f}  g1 base {G1_BASE:.1%}")
    print(f"Op inc ex-items TTM {OPINC_EX:.2f}  RL {RL_TTM:.2f}  Apps margin {M_APPS:.1%}  D&A TTM rep {DA_TTM_REP:.2f} model {DA_TTM_MODEL:.2f} ({DA_REF:.1%} of rev)")
    print(f"Capex 9M26 {CAPEX_9M26:.2f}  FL 9M {FL_9M:.2f}  Q4 capex {Q4_CAPEX:.2f}  c0 {C0:.1%}  mid-cycle {C_MID:.1%}")
    print(f"D&A fit: life {LIFE}y lag {LAG}q RMSE {RMSE:.1%} legacy/q {LEGACY0:.2f}")
    print(f"Net debt {NET_DEBT:.2f}  LT inv {LT_INV:.2f}  Lease PV {LEASE_PV:.1f} ({LEASE_PV/LEASES_NC:.3f}x)  Legal {LEGAL}  Shares {SHARES:.4f}B")
    print(f"Maintenance capex (gross PP&E {GROSS_PPE:.1f} / life): {LIFE}y {GROSS_PPE/LIFE:.1f} (${GROSS_PPE/LIFE/SHARES:.1f}/sh); 5.5y servers-only {GROSS_PPE/5.5:.1f} (${GROSS_PPE/5.5/SHARES:.1f}/sh)")
    for s in SCN:
        d = run(s, RATE_HOUSE, detail=True)
        print(f"\n== {s} @12%: ${d['vps']:.0f}/sh  EV {d['ev']:.0f}  PV explicit {d['pv']:.0f}  PV TV {d['pv_tv']:.0f}  TV share {d['tv_share']:.0%}  stub {d['stub']:.1f}")
        for t in (0, 1, 4, 9):
            print(f"  yr{t+1} {2027+t}: rev {d['revs'][t]:.0f} g {d['g'][t]:+.1%} capex {d['capex'][t]:.0f} ({d['cap_int'][t]:.1%}) "
                  f"D&A {d['da'][t]:.0f} ({d['da'][t]/d['revs'][t]:.1%}) RL {d['rl'][t]:.1f} EBIT {d['ebit'][t]:.0f} ({d['ebit'][t]/d['revs'][t]:.1%}) FCFF {d['fcff'][t]:.0f}")
    print("\n== Central (R4: P/E leg dropped, <3 valid peers -> central = weighted DCF)")
    out = {}
    for name, r in (("12.0% (binding)", RATE_HOUSE), ("11.3% (information)", RATE_OWN)):
        c = weighted(r)
        lo, hi = weighted(r + 0.01), weighted(r - 0.01)
        out[name] = c
        print(f"{name}: bear {run('bear', r):.0f} base {run('base', r):.0f} bull {run('bull', r):.0f} -> central {c:.1f}; range ${rnd5(lo)}-{rnd5(hi)} (raw {lo:.1f}-{hi:.1f})")
    c12 = out["12.0% (binding)"]
    print("\n== R6 / R8")
    for k, px in PRICE.items():
        print(f"{k} {px}: MoS@12% {(c12-px)/c12:.0%}  MoS@11.3% {(out['11.3% (information)']-px)/out['11.3% (information)']:.0%}  score {min(100, 50*c12/px):.1f}  price/central {px/c12:.2f}x")
    print(f"Buy-below 30%: {c12*0.70:.1f}   (35%: {c12*0.65:.1f})")
    print("\n== R7 sensitivity: rate x growth scale (weighted $/sh)")
    for r in (0.113, 0.115, 0.120, 0.126, 0.130):
        print(f"{r:.1%}  " + "  ".join(f"{weighted(r, gscale=s):6.0f}" for s in (0.7, 0.85, 1.0, 1.15, 1.3)))
    print("== R7 sensitivity: rate x capex intensity (whole path)")
    for r in (0.113, 0.115, 0.120, 0.126, 0.130):
        print(f"{r:.1%}  " + "  ".join(f"{weighted(r, cscale=s):6.0f}" for s in (0.8, 0.9, 1.0, 1.1, 1.2)))
    print("\n== Information only (not in central)")
    print(f"Without signed-not-commenced leases @12%: {weighted(RATE_HOUSE, include_leases=False):.0f}; per $10B legal: {10/SHARES:.1f}/sh")
    for px in PRICE.values():
        rr = solve(lambda x: run('base', x), 0.05, 0.12, px)
        cc = solve(lambda x: weighted(RATE_HOUSE, cscale=x), 0.2, 1.5, px)
        print(f"Reverse @ {px}: base-case rate {rr:.2%}; capex scale at 12% {cc:.2f}x (mid-cycle {C_MID*cc:.1%})")
    print(f"Forward sale 40M @ $625 settled: {(c12*SHARES+24.9)/(SHARES+0.040):.1f}/sh vs {c12:.1f}")
    print(f"Class C (1 per A/B share, if C = A): {c12/2:.1f} per post-distribution share")
