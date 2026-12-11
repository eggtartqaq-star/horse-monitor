#!/usr/bin/env python3
"""META FCFF DCF -- 2026-12-11 -- 𢦀鳩仔 (Dept 2), phase 2, RE-ISSUE.

Rules R1-R9: reports/equity/2026-12-11-meta-valuation-rules.md (final text committed alone in
9991a1e; earlier drafts auto-saved in f005294 and addd940).

Re-issue 2026-12-11 applies Ai 管理層's audit (reports/committee/2026-12-11-meta-audit.md):
  1. R4 P/E leg applied: peers fetched Webull read-only (peers_snapshot_2026-12-11.md).
  2. Legal claim includes the charged-but-unpaid settlement ($11.89B) -> $67.89B.
  3. Departures from the rules are priced (DEPARTURES block), not labelled gap-fills.
  4. Normalised EPS for the P/E leg = $30.22 (Q4'25 at $8.15, audit F5).
The original issue (v1) is reproduced by central(..., v1=True) -> $283.7 at 12%.

Run:  python3 -I reports/equity/models/2026-12-11-meta/val_model.py
Data: webull/META_{is_q,is_a,cf_q,cf_a,bs_q}.json [W]. META_targets.json / META_rating.json are
      NOT opened (R9).
"""
import json
import os
import statistics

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
LEGAL_FWD = (52 + 60) / 2               # The dictator s.4: worst-plausible, not yet charged (ESTIMATE)
LEGAL_UNPAID = 11.89                    # AG settlement charged, unpaid at 30 Sep [R] (Q3 $9.89B [F])
LEGAL_V1 = LEGAL_FWD                    # original issue omitted the unpaid accrual (audit F2)
LEASES_NC = 279.0 + 68.0                # 巴爺爺 [R8]: signed, not commenced (30 Jun) + July
LEASES_NC_ALT = 355.7                   # Elon Musk [S16], secondary (audit F7)
RVG = 13.0                              # 巴爺爺 [R8]: residual-value guarantees on July leases
HYPERION_MAX = 45.95                    # 巴爺爺 [R8]: VIE maximum exposure, Dec 2025
LEASE_KD, LEASE_TERM, LEASE_DEFER = 0.06, 15, 2   # PV basis (notes 4.55-7.50% [R2,R7])
WEIGHTS = {"bear": 0.25, "base": 0.50, "bull": 0.25}                  # R5

# R4 peers: Webull read-only, 2026-12-11 ~20:21 UTC (peers_snapshot_2026-12-11.md): (P/E, EPS TTM)
PEERS = {"GOOGL": (13.98, 19.1543), "PINS": (68.06, 0.3004), "RDDT": (19.37, 4.8987)}
RESERVE = {"SNAP": (-58.72, -0.0917)}
NORM_EPS = 8.15 + 7.31 + 7.36 + 7.40    # audit F5: Q4'25 consistent basis -> 30.22
NORM_EPS_V1 = 30.96                     # 巴爺爺's original TTM

# ---------------------------------------------------------------- TTM base (Webull)
q4 = is_q[:4]                                       # Q4'25..Q3'26
REV_TTM = sum(b(r["revenue"]) for r in q4)
OPINC_TTM = sum(b(r["op_income"]) for r in q4)
UNUSUAL_TTM = sum(b(r.get("unusual_expense_income")) for r in q4)    # 9.89 + 2.40 legal
OPINC_EX = OPINC_TTM + UNUSUAL_TTM + SEVERANCE_Q2                    # 92.85 = 巴爺爺's ex-items
M_APPS = (OPINC_EX + RL_TTM) / REV_TTM              # Apps margin on total revenue (RL revenue not split)
M_APPS_GAAP = (OPINC_TTM + RL_TTM) / REV_TTM        # draft-1 "GAAP" reading (provenance only)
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
C_MID = -b(cf_a[0]["capex"]) / b(fy25["revenue"])    # gap-fill: mid-cycle = FY2025 intensity (34.7%)

bs = bs_q[0]
NET_DEBT = b(bs["total_debt"]) - b(bs["cash_st_invest"])
LT_INV = b(bs["lt_invest"])                           # non-operating (incl. Scale AI stake)
GROSS_PPE = b(bs["ppe_gross"])
SHARES = b(is_q[0]["diluted_avg_shares"])            # R1: Webull diluted


def lease_pv(total):
    return (total / LEASE_TERM) * (1 - (1 + LEASE_KD) ** -LEASE_TERM) / LEASE_KD / (1 + LEASE_KD) ** LEASE_DEFER


LEASE_PV = lease_pv(LEASES_NC)

# ---------------------------------------------------------------- R2: D&A by capex vintage
hist = []
for r in reversed(cf_a):                              # 2021..2025 annual
    if int(r["fiscal_year"]) <= 2024:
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


def fit(life, lag):
    legacy0 = (DA_ANN[2021] - sum(da_series(hist, life, lag, 0.0)[:4])) / 4
    m = da_series(hist, life, lag, legacy0)
    err = [(sum(m[4 * k:4 * k + 4]) - DA_ANN[2021 + k]) / DA_ANN[2021 + k] for k in (1, 2, 3)]
    err += [(m[16 + k] - DA_Q[k]) / DA_Q[k] for k in range(7)]
    return (sum(e * e for e in err) / len(err)) ** 0.5, legacy0


FITS = sorted((fit(l10 / 10, lag)[0], l10 / 10, lag, fit(l10 / 10, lag)[1])
              for lag in range(0, 7) for l10 in range(50, 141, 5))
RMSE, LIFE, LAG, LEGACY0 = FITS[0]

# ---------------------------------------------------------------- R5 scenarios
SCN = {
    #        margin k, bear cut, capex yrs to mid, terminal g, RONIC (None = rate), life cut (yrs)
    "bear": dict(k=1.0, cut=0.03, n=7, g=0.025, ronic=None, life_cut=1.0),
    "base": dict(k=1.0, cut=0.00, n=5, g=0.030, ronic=0.15, life_cut=0.0),
    "bull": dict(k=0.5, cut=0.00, n=3, g=0.035, ronic=0.20, life_cut=0.0),
}


def growth_path(s, gscale=1.0, bear_draft=False):
    base = [G1_BASE + (0.030 - G1_BASE) * (t - 1) / 9 for t in range(1, 11)]
    if s == "base":
        g = base
    elif s == "bear" and bear_draft:   # drafts' wording: yr 1 half of base, -5%, fade yr-1 rate -> 2.5%
        g1 = 0.5 * base[0]
        g = [g1, -0.05] + [g1 + (0.025 - g1) * (t - 2) / 8 for t in range(3, 11)]
    elif s == "bear":                  # applied: half of base each year, -5% in yr 2, 2.5% floor
        g = [0.5 * base[0], -0.05] + [max(0.025, 0.5 * x) for x in base[2:]]
    else:                              # TTM growth for 2 years, linear fade to 3.5% by yr 10
        g = [G_TTM, G_TTM] + [G_TTM + (0.035 - G_TTM) * (t - 2) / 8 for t in range(3, 11)]
    return [x * gscale for x in g]


def rl_path(s, revs):
    if s == "base":
        return [RL_TTM if t <= 5 else RL_TTM * (1 - 0.5 * (t - 5) / 5) for t in range(1, 11)]
    if s == "bear":
        return [RL_TTM * rv / REV_TTM for rv in revs]
    return [RL_TTM * (1 - t / 10) for t in range(1, 11)]


DEFAULT = dict(gscale=1.0, cscale=1.0, mid_only=False, legal=LEGAL_FWD + LEGAL_UNPAID, lease_total=LEASES_NC,
               extra_claims=0.0, life=LIFE, lag=LAG, legacy0=LEGACY0, bear_life_cut=1.0, m_apps=M_APPS,
               tax=TAX, bear_draft=False, floor0=False)


def run(s, r, detail=False, **kw):
    o = dict(DEFAULT, **kw)
    p = SCN[s]
    g = growth_path(s, o["gscale"], o["bear_draft"])
    revs, rv = [], REV0
    for x in g:
        rv *= 1 + x
        revs.append(rv)
    if o["mid_only"]:      # draft-1 R7 reading: scale the mid-cycle level only
        cm = C_MID * o["cscale"]
        cap_int = [C0 + (cm - C0) * min(t, p["n"]) / p["n"] for t in range(1, 11)]
    else:                  # applied: scale the whole path
        cap_int = [(C0 + (C_MID - C0) * min(t, p["n"]) / p["n"]) * o["cscale"] for t in range(1, 11)]
    capex = [c * rv for c, rv in zip(cap_int, revs)]
    life = o["life"] - (o["bear_life_cut"] if s == "bear" else 0.0)
    da_ref = sum(da_series(hist, o["life"], o["lag"], o["legacy0"])[-4:]) / REV_TTM
    q_capex = hist + [Q4_CAPEX] + [c / 4 for c in capex for _ in range(4)]
    daq = da_series(q_capex, life, o["lag"], o["legacy0"])
    i0 = len(hist)                                   # index of Q4'26
    da = [sum(daq[i0 + 1 + 4 * k:i0 + 5 + 4 * k]) for k in range(10)]
    rl = rl_path(s, revs)
    tax = o["tax"]
    ebit, fcff = [], []
    for t in range(10):
        m = o["m_apps"] - p["k"] * (da[t] / revs[t] - da_ref) - p["cut"]
        e = revs[t] * m - rl[t]
        ebit.append(e)
        fcff.append(e * (1 - tax) + da[t] - capex[t])            # dWC = 0
    ebit_q4 = Q4_REV - (FY26_EXP - (REV_9M26 - OPINC_9M26))     # Q4'26 stub, ~undiscounted
    stub = ebit_q4 * (1 - tax) + daq[i0] - Q4_CAPEX
    pv = sum(f / (1 + r) ** (t + 1) for t, f in enumerate(fcff))
    ronic = r if p["ronic"] is None else p["ronic"]
    tv = ebit[-1] * (1 - tax) * (1 + p["g"]) * (1 - p["g"] / ronic) / (r - p["g"])   # R2 terminal
    pv_tv = tv / (1 + r) ** 10
    ev = pv + pv_tv + stub
    claims = NET_DEBT + o["legal"] + lease_pv(o["lease_total"]) + o["extra_claims"] - LT_INV
    vps = (ev - claims) / SHARES
    if o["floor0"]:
        vps = max(0.0, vps)
    if detail:
        return dict(vps=vps, revs=revs, g=g, capex=capex, cap_int=cap_int, da=da, ebit=ebit, fcff=fcff,
                    rl=rl, stub=stub, pv=pv, pv_tv=pv_tv, ev=ev, claims=claims, tv_share=pv_tv / (pv + pv_tv))
    return vps


def weighted(r, **kw):
    return sum(w * run(s, r, **kw) for s, w in WEIGHTS.items())


def pe_leg(eps=NORM_EPS):
    valid = {k: v for k, v in PEERS.items() if v[1] > 0}
    if len(valid) < 3:
        valid.update({k: v for k, v in RESERVE.items() if v[1] > 0})
    if len(valid) < 3:
        return None, valid
    return statistics.median(v[0] for v in valid.values()) * eps, valid


def central(r, v1=False, **kw):
    if v1:   # original issue: P/E leg dropped (peers not obtained), legal $56B
        return weighted(r, legal=LEGAL_V1, **kw)
    leg, _ = pe_leg()
    dcf = weighted(r, **kw)
    return dcf if leg is None else (2 * dcf + leg) / 3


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
    leg, valid = pe_leg()
    print("== Inputs")
    print(f"Rev TTM {REV_TTM:.2f} g_TTM {G_TTM:.1%} FY26E {REV0:.2f} g1 {G1_BASE:.1%} | Apps margin {M_APPS:.1%} (GAAP {M_APPS_GAAP:.1%})")
    print(f"c0 {C0:.1%} mid {C_MID:.1%} | D&A fit {LIFE}y/{LAG}q RMSE {RMSE:.1%}; next fits: "
          + "; ".join(f"{l}y/{q}q {e:.1%}" for e, l, q, _ in FITS[1:3]))
    print(f"Net debt {NET_DEBT:.2f} LT inv {LT_INV:.2f} Lease PV {LEASE_PV:.1f} Legal {LEGAL_FWD}+{LEGAL_UNPAID}={LEGAL_FWD+LEGAL_UNPAID:.2f} Shares {SHARES:.4f}")
    print(f"P/E leg: valid {sorted(valid)} median {statistics.median(v[0] for v in valid.values()):.2f} x EPS {NORM_EPS:.2f} = {leg:.1f}")

    print("\n== V1 (original issue, reproduced)")
    print(f"12%: {central(RATE_HOUSE, v1=True):.1f}   11.3%: {central(RATE_OWN, v1=True):.1f}")

    print("\n== RE-ISSUE")
    res = {}
    for name, r in (("12.0% (binding)", RATE_HOUSE), ("11.3% (information)", RATE_OWN)):
        sc = {s: run(s, r) for s in SCN}
        dcf = weighted(r)
        c = central(r)
        lo, hi = central(r + 0.01), central(r - 0.01)
        res[r] = c
        print(f"{name}: bear {sc['bear']:.1f} base {sc['base']:.1f} bull {sc['bull']:.1f} DCF {dcf:.1f} "
              f"-> central {c:.1f}; range ${rnd5(lo)}-{rnd5(hi)} (raw {lo:.1f}-{hi:.1f})")
    c12 = res[RATE_HOUSE]
    for k, px in PRICE.items():
        print(f"{k} {px}: MoS@12% {(c12-px)/c12:.1%}  MoS@11.3% {(res[RATE_OWN]-px)/res[RATE_OWN]:.1%}  "
              f"score {min(100, 50*c12/px):.1f}  price/central {px/c12:.2f}x")
    print(f"Buy-below 30%: {c12*0.70:.2f}   35%: {c12*0.65:.2f}   (central needed at $664 for 30%: {664/0.7:.0f})")
    d = run("base", RATE_HOUSE, detail=True)
    print(f"base: EV {d['ev']:.0f} claims {d['claims']:.1f} TV share {d['tv_share']:.0%}; bear claims > EV: {run('bear', RATE_HOUSE, detail=True)['ev']:.0f}")

    print("\n== R7 grids, CENTRAL (2/3 DCF + 1/3 P/E leg)")
    for r in (0.113, 0.115, 0.120, 0.126, 0.130):
        print(f"{r:.1%}  g " + "  ".join(f"{central(r, gscale=s):6.0f}" for s in (0.7, 0.85, 1.0, 1.15, 1.3))
              + "   | capex " + "  ".join(f"{central(r, cscale=s):6.0f}" for s in (0.8, 0.9, 1.0, 1.1, 1.2)))

    print("\n== DEPARTURES (effect on central at 12%)")
    base_c = c12

    def eff(label, **kw):
        print(f"{label:58s} {central(RATE_HOUSE, **kw):7.1f}  ({central(RATE_HOUSE, **kw)-base_c:+.1f})")
    eff("R1 RVG $13B at face", extra_claims=RVG)
    eff("R1 Hyperion max exposure $45.95B (if outside leases)", extra_claims=HYPERION_MAX)
    eff("R1 leases at $355.7B (F7)", lease_total=LEASES_NC_ALT)
    for e, l, q, lg in FITS[1:3]:
        eff(f"R2 next-best fit {l}y/{q}q (RMSE {e:.1%})", life=l, lag=q, legacy0=lg)
    eff("R2 bear life cut 0.5y (servers ~half of PP&E)", bear_life_cut=0.5)
    eff("R2 no bear life cut", bear_life_cut=0.0)
    eff("Bear floored at $0", floor0=True)
    print(f"R4 applied vs dropped: DCF-only {weighted(RATE_HOUSE):.1f} -> central {base_c:.1f} ({base_c-weighted(RATE_HOUSE):+.1f})")
    print(f"R4 EPS $30.96 instead of $30.22: {(2*weighted(RATE_HOUSE)+pe_leg(NORM_EPS_V1)[0])/3:.1f}")
    print(f"Legal: +$11.89B unpaid: {-LEGAL_UNPAID/SHARES*2/3:+.2f} on central; per $10B: {-10/SHARES*2/3:+.2f}")

    print("\n== PROVENANCE: draft wording vs final (effect on central at 12%)")
    eff("R1 tax 16% (巴爺爺 Q4 estimate) instead of 17%", tax=0.16)
    eff("R5 bear growth, drafts' 'year 1 at half' reading", bear_draft=True)
    eff("R5 margin GAAP (draft 1), legal = unpaid accrual only", m_apps=M_APPS_GAAP, legal=LEGAL_UNPAID)
    for s in (0.8, 1.2):
        print(f"R7 grid, draft-1 mid-cycle-only scaling x{s}: {central(RATE_HOUSE, cscale=s, mid_only=True):.1f} "
              f"vs whole-path {central(RATE_HOUSE, cscale=s):.1f}")

    print("\n== Information")
    print(f"Without leases: {central(RATE_HOUSE, lease_total=0.0):.1f}")
    for px in PRICE.values():
        rr = solve(lambda x: central(x), 0.04, 0.12, px)
        print(f"Reverse @ {px}: central = price at rate {rr:.2%}")
    print(f"GOOGL-only P/E x 30.22: {13.98*NORM_EPS:.1f};  META P/E on 30.22: {664/NORM_EPS:.1f}x")
    print(f"Class C halving (if C = A): central {c12/2:.1f}  buy-below {c12*0.70/2:.1f}")
