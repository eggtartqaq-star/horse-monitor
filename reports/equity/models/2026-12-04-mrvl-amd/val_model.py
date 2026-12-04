"""MRVL / AMD valuation model, 2026-12-04 (𢦀鳩仔).
FCFF DCF on normalised mid-cycle economics. US$ billions, shares in millions.
Assumptions fixed BEFORE first run; do not tune to a target.
EBIT margin = operating margin AFTER stock comp, BEFORE amortisation of acquired intangibles.
"""
TAX = 0.15          # long-run cash tax (July MRVL convention; Pillar-2 floor)
S2C = 2.0           # sales-to-capital on incremental revenue (fabless, estimate)
WACC = 0.12         # rf 5.0% (Peterson) + beta 1.5 x ERP 4.75% (firm MU convention) = 12.1%

def path(base_rev, growth):
    revs, r = [], base_rev
    for g in growth:
        r *= (1 + g); revs.append(r)
    return revs

def fade(first, start_g, end_g, n_total=10):
    """explicit growth list 'first', then linear fade from start_g to end_g over remaining years"""
    rest = n_total - len(first)
    return first + [start_g + (end_g - start_g) * (i + 1) / rest for i in range(rest)]

def dcf(base_rev, growth, margins, g_term, ronic, t0, wacc=WACC, rev_scale=1.0):
    growth = [g * rev_scale for g in growth]
    revs = path(base_rev, growth)
    prev = base_rev; pv = 0.0; rows = []
    for k, (rev, m) in enumerate(zip(revs, margins)):
        nopat = rev * m * (1 - TAX)
        reinv = max(rev - prev, 0) / S2C
        fcff = nopat - reinv
        t = t0 + k
        pv += fcff / (1 + wacc) ** t
        rows.append((rev, m, nopat, fcff)); prev = rev
    nopat_next = rows[-1][2] * (1 + g_term)
    tv = nopat_next * (1 - g_term / ronic) / (wacc - g_term)
    pv_tv = tv / (1 + wacc) ** (t0 + len(revs) - 1 + 0.5)
    return pv + pv_tv, pv_tv / (pv + pv_tv), rows

def marg(start, end, ramp_years, n=10):
    return [start + (end - start) * min(k, ramp_years) / ramp_years for k in range(n)]

# ---------------- AMD (calendar FY; base = CY2026E) ----------------
AMD_BASE_REV = 10.253 + 11.536 + 13.377 + 17.0   # 3 reported qtrs + Q4 guide midpoint (estimate)
AMD_NETCASH = 8.697
AMD_SH = 1661 + 16          # Q3'26 diluted + ~16M World Labs stock (estimate: ~$8.2B / ~$500)
AMD = {
  'bear': dict(g=fade([0.20, -0.15, 0.05, 0.06], 0.06, 0.025), m=marg(0.19, 0.19, 1), gt=0.025, ronic=WACC, warrants=0.25*320, w=0.25),
  'base': dict(g=fade([0.38, -0.05, 0.12, 0.10, 0.08], 0.08, 0.035), m=marg(0.25, 0.26, 4), gt=0.035, ronic=0.15, warrants=0.60*320, w=0.50),
  'bull': dict(g=fade([0.70, 0.15, 0.15, 0.12, 0.10], 0.10, 0.04), m=marg(0.26, 0.31, 3), gt=0.04, ronic=0.20, warrants=1.00*320, w=0.25),
}
AMD_T0 = 0.57   # mid-2027 from 2026-12-04

# ---------------- MRVL standalone (FY ends late Jan; base = FY27E) ----------------
MRVL_BASE_REV = 2.4178 + 2.7393 + 3.1552 + 3.90   # 3 reported qtrs + FQ4 guide midpoint (estimate)
MRVL_NETDEBT = 1.043
MRVL_SH = 922.3 + 27.2      # FQ3'27 diluted + Celestial AI earnout shares (max)
MRVL = {
  'bear': dict(g=fade([16.0/MRVL_BASE_REV-1, -0.15, 0.05, 0.08], 0.08, 0.025), m=marg(0.23, 0.25, 3), gt=0.025, ronic=WACC, w=0.30),
  'base': dict(g=fade([19.0/MRVL_BASE_REV-1, 0.05, 0.14, 0.12, 0.10], 0.10, 0.035), m=marg(0.28, 0.30, 2), gt=0.035, ronic=0.15, w=0.45),
  'bull': dict(g=fade([22.0/MRVL_BASE_REV-1, 0.25, 0.18, 0.15, 0.12], 0.12, 0.04), m=marg(0.30, 0.35, 4), gt=0.04, ronic=0.20, w=0.25),
}
MRVL_T0 = 0.66  # mid-FY28 (~Aug 2027)

# ---------------- Lumentum (for post-deal MRVL; base = run-rate) ----------------
LITE_RUNRATE = 1.60 * 4     # FQ2 FY27 guide midpoint x4 (company guide)
LITE_NETDEBT = 0.0          # estimate: ~$2.7B cash (Jun-26) vs ~$2B converts; Sep-26 NOT OBTAINED
LITE = {
  'bear': dict(g=fade([5.5/LITE_RUNRATE-1, -0.20, 0.05, 0.06], 0.06, 0.025), m=marg(0.20, 0.20, 1), gt=0.025, ronic=WACC),
  'base': dict(g=fade([0.0, -0.10, 0.10, 0.10, 0.08], 0.08, 0.03), m=marg(0.28, 0.28, 1), gt=0.03, ronic=0.15),
  'bull': dict(g=fade([7.5/LITE_RUNRATE-1, 0.15, 0.15, 0.12, 0.10], 0.10, 0.04), m=marg(0.38, 0.38, 1), gt=0.04, ronic=0.20),
}
LITE_SH_ISSUED = 4.5 * 100.9   # 4.5 x LITE diluted shares (461.1/4.57, FQ1'27) = ~454M = ~49% of 922.3
SYN = {'bear': 0.5, 'base': 1.0, 'bull': 2.0}   # pre-tax run-rate cost synergies, $B (co.: ">$1B line of sight")
REVERSE_FEE = 3.2   # reported, secondary; paid by MRVL if blocked

def syn_pv(run, wacc=WACC):
    # close end-2027 (~1.1y); phase-in 33/67/100% over 3 years; costs to achieve = 1x run-rate over 2 yrs; no growth
    cf = []
    for yr in range(1, 4):
        cf.append(run * min(yr / 3, 1) * (1 - TAX) - (run / 2 if yr <= 2 else 0) * (1 - TAX))
    pv = sum(c / (1 + wacc) ** (1.1 + yr) for yr, c in enumerate(cf))
    pv += (run * (1 - TAX) / wacc) / (1 + wacc) ** (1.1 + 3)
    return pv

def run(wacc=WACC, rev_scale=1.0, mshift=0.0, verbose=False):
    out = {}
    # AMD
    amd = {}
    for s, p in AMD.items():
        ev, tvs, rows = dcf(AMD_BASE_REV, p['g'], [x + mshift for x in p['m']], p['gt'], wacc if s == 'bear' else p['ronic'], AMD_T0, wacc, rev_scale)
        eq = ev + AMD_NETCASH
        amd[s] = dict(ev=ev, tvs=tvs, ps=eq * 1000 / (AMD_SH + p['warrants']), ps0=eq * 1000 / AMD_SH, psfull=eq * 1000 / (AMD_SH + 320), rows=rows)
    amd['wtd'] = sum(AMD[s]['w'] * amd[s]['ps'] for s in AMD)
    out['AMD'] = amd
    # MRVL standalone + LITE + post-deal
    mr = {}
    for s, p in MRVL.items():
        ev, tvs, rows = dcf(MRVL_BASE_REV, p['g'], [x + mshift for x in p['m']], p['gt'], wacc if s == 'bear' else p['ronic'], MRVL_T0, wacc, rev_scale)
        eq = ev - MRVL_NETDEBT
        lp = LITE[s]
        lev, ltvs, lrows = dcf(LITE_RUNRATE, lp['g'], [x + mshift for x in lp['m']], lp['gt'], wacc if s == 'bear' else lp['ronic'], 0.57, wacc, rev_scale)
        leq = lev - LITE_NETDEBT
        spv = syn_pv(SYN[s], wacc)
        post = (eq + leq + spv) * 1000 / (MRVL_SH + LITE_SH_ISSUED)
        mr[s] = dict(ev=ev, tvs=tvs, ps=eq * 1000 / MRVL_SH, lite_eq=leq, lite_per_issued=leq * 1000 / LITE_SH_ISSUED, syn=spv, post=post,
                     blocked=(eq - REVERSE_FEE) * 1000 / MRVL_SH, rows=rows, lrows=lrows)
    mr['wtd'] = sum(MRVL[s]['w'] * mr[s]['ps'] for s in MRVL)
    mr['wtd_post'] = sum(MRVL[s]['w'] * mr[s]['post'] for s in MRVL)
    mr['wtd_blocked'] = sum(MRVL[s]['w'] * mr[s]['blocked'] for s in MRVL)
    out['MRVL'] = mr
    return out

if __name__ == '__main__':
    o = run()
    print(f"AMD base rev CY26E {AMD_BASE_REV:.2f}B; MRVL FY27E {MRVL_BASE_REV:.3f}B; LITE run-rate {LITE_RUNRATE:.1f}B; LITE shares issued {LITE_SH_ISSUED:.0f}M (+{LITE_SH_ISSUED/922.3:.1%} of 922.3)")
    print("\n== AMD ==")
    for s in ['bear', 'base', 'bull']:
        a = o['AMD'][s]; r = a['rows']
        print(f"{s}: EV {a['ev']:.0f}B TV% {a['tvs']:.0%} | $/sh scen-warrants {a['ps']:.0f} | no warrants {a['ps0']:.0f} | full 320M {a['psfull']:.0f} | rev Y1 {r[0][0]:.1f} Y2 {r[1][0]:.1f} Y10 {r[-1][0]:.1f} | FCFF Y1 {r[0][3]:.1f} Y2 {r[1][3]:.1f}")
    print(f"weighted (25/50/25): {o['AMD']['wtd']:.0f}")
    print("\n== MRVL ==")
    for s in ['bear', 'base', 'bull']:
        m = o['MRVL'][s]; r = m['rows']; lr = m['lrows']
        print(f"{s}: EV {m['ev']:.0f}B TV% {m['tvs']:.0%} | standalone $/sh {m['ps']:.0f} | blocked {m['blocked']:.0f} | LITE eq {m['lite_eq']:.1f}B (= ${m['lite_per_issued']:.0f}/issued MRVL sh) | syn PV {m['syn']:.1f}B | POST-DEAL $/sh {m['post']:.0f} | rev Y1 {r[0][0]:.1f} Y2 {r[1][0]:.1f} Y10 {r[-1][0]:.1f} | LITE rev Y1 {lr[0][0]:.1f} Y10 {lr[-1][0]:.1f}")
    print(f"weighted (30/45/25): standalone {o['MRVL']['wtd']:.0f} | post-deal {o['MRVL']['wtd_post']:.0f} | blocked {o['MRVL']['wtd_blocked']:.0f}")
    # sensitivity
    print("\n== Sensitivity: weighted value, WACC x margin shift (pts) ==")
    for name, key in [('AMD', 'wtd'), ('MRVL post', 'wtd_post'), ('MRVL standalone', 'wtd')]:
        print(name)
        for w in [0.105, 0.11, 0.12, 0.13, 0.135]:
            print(f"  {w:.1%}: " + "  ".join(f"{run(wacc=w, mshift=d)[name.split()[0]][key]:.0f}" for d in [-0.04, -0.02, 0, 0.02, 0.04]))
    print("\n== Sensitivity: weighted value, WACC x revenue-growth scale ==")
    for name, key in [('AMD', 'wtd'), ('MRVL post', 'wtd_post'), ('MRVL standalone', 'wtd')]:
        print(name)
        for w in [0.105, 0.11, 0.12, 0.13, 0.135]:
            print(f"  {w:.1%}: " + "  ".join(f"{run(wacc=w, rev_scale=sc)[name.split()[0]][key]:.0f}" for sc in [0.7, 0.85, 1.0, 1.15, 1.3]))
