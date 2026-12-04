import val_model as V
P_M, P_A = 154.03, 453.60          # Webull intraday 4 Dec
P_M3, P_A3 = 161.45, 490.43        # 3 Dec closes
# ---- peers (company non-GAAP run-rate x4) ----
avgo_p, avgo_eps, avgo_sh, avgo_netdebt, avgo_ebit = 317.68, 3.32*4, 4887, (2.252+57.167)-23.975, 20.1*4
nvda_p, nvda_eps_ng, nvda_eps_gaap = 165.05, 2.68*4, 2.70*4
print(f"AVGO P/E {avgo_p/avgo_eps:.1f}x | EV {avgo_p*avgo_sh/1000+avgo_netdebt:.0f}B | EV/EBIT {(avgo_p*avgo_sh/1000+avgo_netdebt)/avgo_ebit:.1f}x | net debt {avgo_netdebt:.1f}")
print(f"NVDA P/E non-GAAP {nvda_p/nvda_eps_ng:.1f}x, GAAP {nvda_p/nvda_eps_gaap:.1f}x (23 Nov close)")
pe_lo, pe_hi, evebit = 15, 25, (avgo_p*avgo_sh/1000+avgo_netdebt)/avgo_ebit
# ---- subjects ----
m_ng_eps, m_norm, m_sbcadj = 1.11*4, 2.31, 3.29
a_ng_eps, a_norm, a_sbcadj = 2.09*4, 6.07, 7.26
print(f"MRVL P/E at 154.03: non-GAAP {P_M/m_ng_eps:.1f}x, SBC-adj {P_M/m_sbcadj:.1f}x, normalised {P_M/m_norm:.1f}x; Q4-guide non-GAAP x4 {P_M/(1.47*4):.1f}x")
print(f"AMD  P/E at 453.60: non-GAAP {P_A/a_ng_eps:.1f}x, SBC-adj {P_A/a_sbcadj:.1f}x, normalised {P_A/a_norm:.1f}x")
m_ev = P_M*922.3/1000 + 1.043; a_ev = P_A*1661/1000 - 8.697
m_ebit_ng = 0.375*3.1552*4; m_ebit_sbc = (0.6439+0.1935)*4
a_ebit_ng = (2.832+0.523+0.534)*4; a_ebit_sbc = (2.832+0.534)*4
print(f"MRVL EV {m_ev:.1f}B: EV/EBIT non-GAAP {m_ev/m_ebit_ng:.1f}x, SBC-charged ex-amort {m_ev/m_ebit_sbc:.1f}x (EBIT {m_ebit_ng:.2f} / {m_ebit_sbc:.2f})")
print(f"AMD  EV {a_ev:.1f}B: EV/EBIT non-GAAP(est) {a_ev/a_ebit_ng:.1f}x, SBC-charged ex-amort {a_ev/a_ebit_sbc:.1f}x (EBIT {a_ebit_ng:.2f} / {a_ebit_sbc:.2f})")
# implied values
msh, ash = V.MRVL_SH, V.AMD_SH + 0.6*320
print(f"\nMRVL implied: P/E {pe_lo}-{pe_hi}x on normalised {m_norm}: {m_norm*pe_lo:.0f}-{m_norm*pe_hi:.0f}; EV/EBIT {evebit:.1f}x: SBC-charged {(m_ebit_sbc*evebit-1.043)*1000/msh:.0f}, non-GAAP {(m_ebit_ng*evebit-1.043)*1000/msh:.0f}")
print(f"AMD  implied: P/E {pe_lo}-{pe_hi}x on normalised {a_norm}: {a_norm*pe_lo:.0f}-{a_norm*pe_hi:.0f}; EV/EBIT {evebit:.1f}x: SBC-charged {(a_ebit_sbc*evebit+8.697)*1000/ash:.0f}, non-GAAP {(a_ebit_ng*evebit+8.697)*1000/ash:.0f}  (shares {ash:.0f}M)")
mpe = (m_norm*pe_lo + m_norm*pe_hi)/2; mev = ((m_ebit_sbc*evebit-1.043)*1000/msh + (m_ebit_ng*evebit-1.043)*1000/msh)/2
ape = (a_norm*pe_lo + a_norm*pe_hi)/2; aev = ((a_ebit_sbc*evebit+8.697)*1000/ash + (a_ebit_ng*evebit+8.697)*1000/ash)/2
o = V.run()
a_c = 2/3*o['AMD']['wtd'] + 1/3*(ape+aev)/2
m_c = 2/3*o['MRVL']['wtd'] + 1/3*(mpe+mev)/2
mp_c = m_c * o['MRVL']['wtd_post']/o['MRVL']['wtd']
print(f"\nmultiples mid: AMD {(ape+aev)/2:.0f}, MRVL {(mpe+mev)/2:.0f}")
print(f"central rule (2/3 DCF + 1/3 multiples mid): AMD {a_c:.1f}, MRVL standalone {m_c:.1f}, MRVL post (ratio {o['MRVL']['wtd_post']/o['MRVL']['wtd']:.3f}) {mp_c:.1f}")
for name, c, req, p, p3 in [('AMD', 115, 0.35, P_A, P_A3), ('AMD@30%', 115, 0.30, P_A, P_A3), ('MRVL post', 60, 0.40, P_M, P_M3), ('MRVL standalone', 65, 0.35, P_M, P_M3)]:
    print(f"{name}: MoS at {p} = {(c-p)/c:.0%} (3 Dec close {(c-p3)/c:.0%}); price/central {p/c:.2f}x; buy-below {c*(1-req):.2f}")
# ---- reverse DCF: what the price needs ----
import copy
def solve(fn, target, lo, hi):
    for _ in range(60):
        mid = (lo+hi)/2
        if fn(mid) < target: lo = mid
        else: hi = mid
    return mid
# AMD: bull path, find uniform margin shift at 12% and at 10%
for w in [0.12, 0.10]:
    def f(ms, w=w):
        V.AMD['bull']['warrants'] = 320
        ev, _, _ = V.dcf(V.AMD_BASE_REV, V.AMD['bull']['g'], [x+ms for x in V.AMD['bull']['m']], 0.04, 0.20, V.AMD_T0, w)
        return (ev+8.697)*1000/(V.AMD_SH+320)
    ms = solve(f, P_A, 0, 0.6)
    print(f"AMD reverse: bull revenue path, WACC {w:.0%}: steady margin needed {0.31+ms:.0%} (bull 31%)")
    def g(sc, w=w):
        gg = [x*sc for x in V.AMD['bull']['g']]
        ev, _, rows = V.dcf(V.AMD_BASE_REV, gg, V.AMD['bull']['m'], 0.04, 0.20, V.AMD_T0, w)
        return (ev+8.697)*1000/(V.AMD_SH+320)
    sc = solve(g, P_A, 1, 4)
    gg = [x*sc for x in V.AMD['bull']['g']]; rows = V.dcf(V.AMD_BASE_REV, gg, V.AMD['bull']['m'], 0.04, 0.20, V.AMD_T0, w)[2]
    print(f"   or bull margins with growth x{sc:.2f}: 2036 revenue {rows[-1][0]:.0f}B (bull {V.dcf(V.AMD_BASE_REV, V.AMD['bull']['g'], V.AMD['bull']['m'], 0.04, 0.2, V.AMD_T0)[2][-1][0]:.0f}B)")
for w in [0.12, 0.10]:
    def h(ms, w=w):
        ev, _, _ = V.dcf(V.MRVL_BASE_REV, V.MRVL['bull']['g'], [x+ms for x in V.MRVL['bull']['m']], 0.04, 0.20, V.MRVL_T0, w)
        lev, _, _ = V.dcf(V.LITE_RUNRATE, V.LITE['bull']['g'], [x+ms for x in V.LITE['bull']['m']], 0.04, 0.20, 0.57, w)
        return (ev-1.043+lev+V.syn_pv(2.0, w))*1000/(V.MRVL_SH+V.LITE_SH_ISSUED)
    ms = solve(h, P_M, 0, 0.6)
    print(f"MRVL post reverse: bull paths, WACC {w:.0%}: margin uplift needed +{ms*100:.0f}pt (MRVL bull terminal 35% -> {35+ms*100:.0f}%)")
