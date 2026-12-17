#!/usr/bin/env python3
"""GOOGL + NVDA valuation, phase 2 (𢦀鳩仔, 2026-12-17). Research only; no buy price exists.

Rules: reports/equity/2026-12-16-googl-nvda-valuation-rules.md, S1-S9, G1-G5, N1-N5 (ef780b0),
amended B1-B4 (14d8e79): option B binds; output = central by rate + break-even 10-year yield.
Inputs: webull/*.json (read-only pull 16 Dec), betas.json, 巴爺爺 §5 corrections, 菲比斯 margins.
*_targets.json and *_rating.json are never opened.

Gap-fills [A] where the rules are silent, fixed before the first run:
  G-a  Year 1 = the 12 months after the TTM end; discount year t at t years (the META model's convention).
  G-b  GOOGL capex: year 1 at the Q3-26 intensity (2027 guided to "increase significantly"), linear to
       FY2025's 22.7% by the scenario year (G2).
  G-c  GOOGL Other Bets loss = Q3-26 loss x 4 ($2.04B, industry extract [S8]).
  G-d  GOOGL D&A fit window FY2023 on: reported D&A fell 25% in FY2023 while capex rose (series break).
  G-e  Holdings (S3) at 30 Sep / 25 Oct carrying value less 21% tax on the TTM equity gains (巴爺爺 [S]).
  G-f  GOOGL $18.02B preferred deducted at face (its cash sits in the cash balance).
  G-g  NVDA base year-2 growth = half of year 1 (N2 silent; mirrors the bull's "then half of it").
  G-h  NVDA bear year-1 margins = midpoint of TTM and span-worst (N2 silent on year 1).
  G-i  GOOGL dWC = 0 (as META); NVDA dWC modelled (N1).
  G-j  Growth scale multiplies every year's growth (META R7); margin scale multiplies the mid-cycle
       EBIT margin (GM_mid - opex_mid) by moving GM_mid.
Departures (logged in the report): P/E leg not obtained (S4); G1 run consolidated; NVDA NWC ratio from
cash flows (no annual balance sheets); leases/RVGs not obtained; NVDA $44.2B unverified items excluded.

Run: python3 -I val_model.py [webull_dir]
"""
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
D = sys.argv[1] if len(sys.argv) > 1 else os.path.join(HERE, "webull")


def load(t, s):
    return json.load(open(os.path.join(D, f"{t}_{s}.json")))


def b(x):
    return float(x) / 1e9 if x not in (None, "") else 0.0


ERP = 0.0475                                   # B1: unsourced convention, flagged
BETAS = json.load(open(os.path.join(HERE, "betas.json")))
RATES = [0.08 + 0.01 * i for i in range(8)]    # B3 grid, 8-15%
WEIGHTS = {"bear": 0.25, "base": 0.50, "bull": 0.25}   # S7


def last_close(t):
    bars = load(t, "bars")["result"][0]["result"]
    last = max(bars, key=lambda x: x["time"])
    return last["time"][:10], float(last["close"])


def da_series(capex_q, life, lag, legacy0):
    """S2: straight-line D&A by quarterly capex vintage; pre-window assets retire linearly."""
    n, nq = len(capex_q), int(round(4 * life))
    out = [0.0] * n
    for i, c in enumerate(capex_q):
        for j in range(i + lag, min(n, i + lag + nq)):
            out[j] += c / nq
    for i in range(n):
        out[i] += max(0.0, legacy0 * (1 - i / (4 * life)))
    return out


def fit_life(hist, da_ann, cal_year_idx, fit_ann_idx, da_q):
    """One blended life + in-service lag (S2 fallback). Legacy pool calibrated to one fiscal year."""
    fits = []
    for lag in range(0, 7):
        for l10 in range(40, 141, 5):
            life = l10 / 10
            base = da_series(hist, life, lag, 0.0)
            k = cal_year_idx
            wsum = sum(max(0.0, 1 - i / (4 * life)) for i in range(4 * k, 4 * k + 4))
            if wsum == 0:
                continue
            legacy0 = max(0.0, (da_ann[k] - sum(base[4 * k:4 * k + 4])) / wsum)
            m = da_series(hist, life, lag, legacy0)
            err = [(sum(m[4 * j:4 * j + 4]) - da_ann[j]) / da_ann[j] for j in fit_ann_idx]
            q0 = len(hist) - len(da_q)
            err += [(m[q0 + j] - da_q[j]) / da_q[j] for j in range(len(da_q))]
            fits.append(((sum(e * e for e in err) / len(err)) ** 0.5, life, lag, legacy0))
    fits.sort()
    return fits


def terminal(ebit10, tax, g, ronic, r):
    return ebit10 * (1 - tax) * (1 + g) * (1 - g / ronic) / (r - g)


def solve(fn, lo, hi, target):
    """fn decreasing in r. Returns r with fn(r) = target, or None if outside [lo, hi]."""
    if fn(lo) < target:
        return None
    if fn(hi) > target:
        return float("inf")
    for _ in range(70):
        mid = (lo + hi) / 2
        if fn(mid) > target:
            lo = mid
        else:
            hi = mid
    return (lo + hi) / 2


# ================================================================= GOOGL
class Googl:
    t = "GOOGL"
    SCN = {"bear": dict(k=1.0, cut=0.03, n=7, g=0.025, ronic=None, life_cut=1.0),
           "base": dict(k=1.0, cut=0.00, n=5, g=0.030, ronic=0.15, life_cut=0.0),
           "bull": dict(k=0.5, cut=0.00, n=3, g=0.035, ronic=0.20, life_cut=0.0)}

    def __init__(self):
        isq, isa, cfq, cfa, bsq = (load(self.t, s) for s in ("is_q", "is_a", "cf_q", "cf_a", "bs_q"))
        assert isq[0]["end_date"] == "2026-09-30" and isa[0]["end_date"] == "2025-12-31"
        self.rev_ttm = sum(b(r["total_revenue"]) for r in isq[:4])
        self.rev_prior = sum(b(r["total_revenue"]) for r in isq[4:8])
        self.g_ttm = self.rev_ttm / self.rev_prior - 1
        self.ebit_ttm = sum(b(r["op_income"]) for r in isq[:4])          # GAAP, after SBC (巴爺爺 156,395)
        self.m_ttm = self.ebit_ttm / self.rev_ttm
        self.tax = b(isa[0]["income_tax"]) / b(isa[0]["ebt"])             # FY25 ETR 16.8% (巴爺爺), >= 15%
        self.c0 = -b(cfq[0]["capex"]) / b(isq[0]["total_revenue"])        # G-b: Q3-26 intensity
        self.c_mid = -b(cfa[0]["capex"]) / b(isa[0]["total_revenue"])     # G2: FY2025 intensity
        self.capex_ttm = -sum(b(r["capex"]) for r in cfq[:4])
        self.ob = 2.04 * 4                                                # G-c
        bs = bsq[0]
        self.cash, self.debt = b(bs["cash_st_invest"]), b(bs["total_debt"])
        self.lt_inv, self.pref = b(bs["lt_invest"]), b(bs["non_redeemable_preferred_stock"])
        self.ppe_gross = b(bs["ppe_gross"])
        self.gains_ttm = 129.546                                          # 巴爺爺 §5 [S], pre-tax
        self.shares = b(isq[0]["diluted_avg_shares"])                     # 12,368M (巴爺爺 §5)
        self.eps_pe = 10.94 + sum(b(r["unusual_expense_income"]) for r in isq[:4]) * (1 - self.tax) / self.shares
        # S2 history: FY21-FY24 annual /4, then Q1'25..Q3'26
        hist = []
        for r in reversed(cfa):
            if r["end_date"] <= "2024-12-31":
                hist += [-b(r["capex"]) / 4] * 4
        hist += list(reversed([-b(r["capex"]) for r in cfq[:7]]))
        self.hist = hist
        da_ann = [b(r["dna"]) for r in reversed(cfa)]                     # FY21..FY25
        da_q = list(reversed([b(r["dna"]) for r in cfq[:7]]))
        self.da_ttm = sum(b(r["dna"]) for r in cfq[:4])
        self.fits = fit_life(hist, da_ann, 2, [3], da_q)                  # G-d: calibrate FY23, fit FY24 + 7q
        self.rmse, self.life, self.lag, self.legacy0 = self.fits[0]
        self.default = dict(gscale=1.0, cscale=1.0, life=self.life, lag=self.lag, legacy0=self.legacy0,
                            holdings=True, lease_nc=0.0, bear_cut=1.0)

    def growth(self, s, gs):
        G = self.g_ttm
        base = [G + (0.030 - G) * (t - 1) / 9 for t in range(1, 11)]
        if s == "base":
            g = base
        elif s == "bear":
            g = [0.5 * base[0], -0.05] + [max(0.025, 0.5 * x) for x in base[2:]]
        else:
            g = [G, G] + [G + (0.035 - G) * (t - 2) / 8 for t in range(3, 11)]
        return [x * gs for x in g]

    def ob_path(self, s, revs):
        if s == "base":
            return [self.ob if t <= 5 else self.ob * (1 - 0.5 * (t - 5) / 5) for t in range(1, 11)]
        if s == "bear":
            return [self.ob * rv / self.rev_ttm for rv in revs]
        return [self.ob * (1 - t / 10) for t in range(1, 11)]

    def run(self, s, r, detail=False, **kw):
        o = dict(self.default, **kw)
        p = self.SCN[s]
        revs, rv = [], self.rev_ttm
        for x in self.growth(s, o["gscale"]):
            rv *= 1 + x
            revs.append(rv)
        n = p["n"]
        cap_int = [(self.c0 + (self.c_mid - self.c0) * min(t - 1, n - 1) / (n - 1)) * o["cscale"]
                   for t in range(1, 11)]
        capex = [c * v for c, v in zip(cap_int, revs)]
        life = o["life"] - (o["bear_cut"] if s == "bear" else 0.0)
        da_ref = sum(da_series(self.hist, o["life"], o["lag"], o["legacy0"])[-4:]) / self.rev_ttm
        qc = self.hist + [c / 4 for c in capex for _ in range(4)]
        daq = da_series(qc, life, o["lag"], o["legacy0"])
        i0 = len(self.hist)
        da = [sum(daq[i0 + 4 * k:i0 + 4 * k + 4]) for k in range(10)]
        obl = self.ob_path(s, revs)
        m_ex_ob = self.m_ttm + self.ob / self.rev_ttm
        ebit, fcff, margins = [], [], []
        for t in range(10):
            m = m_ex_ob - p["k"] * (da[t] / revs[t] - da_ref) - p["cut"]
            e = revs[t] * m - obl[t]
            ebit.append(e)
            margins.append(e / revs[t])
            fcff.append(e * (1 - self.tax) + da[t] - capex[t])          # G-i: dWC = 0
        pv = sum(f / (1 + r) ** (t + 1) for t, f in enumerate(fcff))
        ronic = r if p["ronic"] is None else p["ronic"]
        pv_tv = terminal(ebit[-1], self.tax, p["g"], ronic, r) / (1 + r) ** 10
        hold = (self.lt_inv - 0.21 * self.gains_ttm) if o["holdings"] else 0.0   # G-e
        lease_pv = lease_pv6(o["lease_nc"])
        eq = pv + pv_tv + (self.cash - self.debt) + hold - self.pref - lease_pv  # G-f
        vps = eq / self.shares
        if detail:
            return dict(vps=vps, revs=revs, cap_int=cap_int, margins=margins, fcff=fcff, da=da,
                        tv_share=pv_tv / (pv + pv_tv), pv=pv, pv_tv=pv_tv)
        return vps

    def addon(self):
        """菲比斯: 45% if capex < 20% of revenue within five years, or 2026 gains counted as earnings power."""
        low = min(self.run(s, 0.12, detail=True)["cap_int"][t] for s in WEIGHTS for t in range(5))
        return low < 0.20, f"lowest capex/revenue in years 1-5, any scenario: {low:.1%}; gains excluded (S3)"


def lease_pv6(total):
    """S1: leases signed, not commenced: undiscounted total over 15 years at 6%, starting in year 2."""
    if not total:
        return 0.0
    pay = total / 15
    return sum(pay / 1.06 ** (2 + k) for k in range(15))


# ================================================================= NVDA
class Nvda:
    t = "NVDA"
    SCN = {"bear": dict(g=0.020, ronic=None, life_cut=1.0),
           "base": dict(g=0.030, ronic=0.15, life_cut=0.0),
           "bull": dict(g=0.035, ronic=0.20, life_cut=0.0)}

    def __init__(self):
        isq, isa, cfq, cfa, bsq = (load(self.t, s) for s in ("is_q", "is_a", "cf_q", "cf_a", "bs_q"))
        assert isq[0]["end_date"] == "2026-10-25" and isa[0]["end_date"] == "2026-01-25"
        q4 = isq[:4]
        self.rev_ttm = sum(b(r["total_revenue"]) for r in q4)
        self.g_ttm = self.rev_ttm / sum(b(r["total_revenue"]) for r in isq[4:8]) - 1
        self.gm_ttm = sum(b(r["gross_profit"]) for r in q4) / self.rev_ttm
        self.ox_ttm = sum(b(r["sga_exp"]) + b(r["rnd_exp"]) for r in q4) / self.rev_ttm
        self.ebit_ttm = (self.gm_ttm - self.ox_ttm) * self.rev_ttm   # 巴爺爺 GAAP 239,089 (Webull Q3 corrected)
        self.tax = (sum(b(r["income_tax"]) for r in q4) / sum(b(r["ebt"]) for r in q4))   # TTM ETR ~16.5%
        # N1 span = every fiscal year in Webull annual data (FY22..FY26)
        span = list(reversed(isa))
        revs = [b(r["total_revenue"]) for r in span]
        self.span_growth = [revs[i] / revs[i - 1] - 1 for i in range(1, len(revs))]
        assert min(self.span_growth) < 0.01, "N1: span needs a flat or falling year"
        gm = [b(r["gross_profit"]) / b(r["total_revenue"]) for r in span]       # Webull GP excludes one-offs
        ox = [(b(r["sga_exp"]) + b(r["rnd_exp"])) / b(r["total_revenue"]) for r in span]
        self.span = dict(years=[r["end_date"][:4] for r in span], gm=gm, ox=ox)
        self.gm_mid, self.ox_mid = (max(gm) + min(gm)) / 2, (max(ox) + min(ox)) / 2
        self.gm_worst, self.ox_worst = min(gm), max(ox)
        cspan = list(reversed(cfa))
        self.capex_mid = sum(-b(c["capex"]) / b(r["total_revenue"]) for c, r in zip(cspan, span)) / len(span)
        wc = sum(-b(c["wc_change"]) for c in cspan[1:])                        # FY23..FY26 absorption
        self.wc_ratio = wc / (revs[-1] - revs[0])                               # departure: no annual BS
        bs = bsq[0]
        self.cash_verified, self.debt = 53.5, b(bs["total_debt"])               # 巴爺爺 N3C [S]
        self.unverified = b(bs["cash_st_invest"]) - self.cash_verified           # $44.2B, excluded
        self.lt_inv, self.gains_ttm = b(bs["lt_invest"]), 30.965                 # 巴爺爺 §5 [S]
        self.shares = b(isq[0]["diluted_avg_shares"])
        hist = []
        for r in cspan[:-1]:                                                     # FY22..FY25 annual /4
            hist += [-b(r["capex"]) / 4] * 4
        hist += list(reversed([-b(r["capex"]) for r in cfq[:7]]))               # Q1FY26..Q3FY27
        self.hist = hist
        da_ann = [b(r["dna"]) for r in cspan]
        da_q = list(reversed([b(r["dna"]) for r in cfq[:7]]))
        self.fits = fit_life(hist, da_ann, 0, [1, 2, 3], da_q)
        self.rmse, self.life, self.lag, self.legacy0 = self.fits[0]
        self.default = dict(gscale=1.0, mscale=1.0, life=self.life, lag=self.lag, legacy0=self.legacy0,
                            holdings=True, unverified=False, ox_mid=None, lease_nc=0.0, bear_cut=1.0)

    def growth(self, s, gs):
        G = self.g_ttm
        base = [G / 2, G / 4, -0.15] + [0.10 + (0.03 - 0.10) * (t - 4) / 6 for t in range(4, 11)]  # G-g
        if s == "base":
            g = base
        elif s == "bear":
            g = [0.0, -0.30, -0.10] + [max(0.02, 0.5 * x) for x in base[3:]]
        else:
            g = [G, G / 2] + [0.15 + (0.035 - 0.15) * (t - 3) / 7 for t in range(3, 11)]
        return [x * gs for x in g]

    def margins(self, s, o):
        ox_mid = self.ox_mid if o["ox_mid"] is None else o["ox_mid"]
        gm_mid = self.ox_mid + o["mscale"] * (self.gm_mid - self.ox_mid)     # G-j (fix after run 1: the
        # opex override no longer moves GM; it affected only the information line, not any central)
        gm0, ox0 = self.gm_ttm, self.ox_ttm
        out = []
        for t in range(1, 11):
            if s == "base":
                f = min(t, 3) / 3
                out.append((gm0 + (gm_mid - gm0) * f, ox0 + (ox_mid - ox0) * f))
            elif s == "bull":
                f = min(t, 5) / 5
                out.append((gm0 + ((gm0 + gm_mid) / 2 - gm0) * f, ox0 + ((ox0 + ox_mid) / 2 - ox0) * f))
            else:
                wg, wo = self.gm_worst, self.ox_worst
                if t == 1:                                                     # G-h
                    out.append(((gm0 + wg) / 2, (ox0 + wo) / 2))
                elif t <= 3:
                    out.append((wg, wo))
                else:
                    out.append((wg + 0.5 * (gm_mid - wg), wo + 0.5 * (ox_mid - wo)))
        return out

    def run(self, s, r, detail=False, **kw):
        o = dict(self.default, **kw)
        p = self.SCN[s]
        revs, rv = [], self.rev_ttm
        for x in self.growth(s, o["gscale"]):
            rv *= 1 + x
            revs.append(rv)
        mg = self.margins(s, o)
        capex = [self.capex_mid * v for v in revs]
        qc = self.hist + [c / 4 for c in capex for _ in range(4)]
        daq = da_series(qc, o["life"] - (o["bear_cut"] if s == "bear" else 0.0), o["lag"], o["legacy0"])
        i0 = len(self.hist)
        da = [sum(daq[i0 + 4 * k:i0 + 4 * k + 4]) for k in range(10)]
        ebit, fcff, prev = [], [], self.rev_ttm
        for t in range(10):
            e = revs[t] * (mg[t][0] - mg[t][1])
            dwc = self.wc_ratio * (revs[t] - prev)
            if s == "bear" and dwc < 0:
                dwc = 0.0                                                      # N2: none released
            prev = revs[t]
            ebit.append(e)
            fcff.append(e * (1 - self.tax) + da[t] - capex[t] - dwc)
        pv = sum(f / (1 + r) ** (t + 1) for t, f in enumerate(fcff))
        ronic = r if p["ronic"] is None else p["ronic"]
        pv_tv = terminal(ebit[-1], self.tax, p["g"], ronic, r) / (1 + r) ** 10
        hold = (self.lt_inv - 0.21 * self.gains_ttm) if o["holdings"] else 0.0
        cash = self.cash_verified + (self.unverified if o["unverified"] else 0.0)
        eq = pv + pv_tv + cash - self.debt + hold - lease_pv6(o["lease_nc"])
        vps = eq / self.shares
        if detail:
            eps = [e * (1 - self.tax) / self.shares for e in ebit]
            return dict(vps=vps, revs=revs, mg=mg, fcff=fcff, eps=eps, tv_share=pv_tv / (pv + pv_tv))
        return vps

    def addon(self):
        """菲比斯: 45% if run-rate treated as mid-cycle, or gross margin > 72% after FY2029.
        Year t spans Nov(2025+t)-Oct(2026+t): three of its four quarters fall in FY(2027+t), so year 3 ~ FY2030."""
        hi = max((self.margins(s, self.default)[t - 1][0], s, t) for s in WEIGHTS for t in range(3, 11))
        return hi[0] > 0.72, f"highest GM in years 3-10: {hi[0]:.1%} ({hi[1]}, year {hi[2]})"


# ================================================================= common output
def central(m, r, **kw):
    return sum(w * m.run(s, r, **kw) for s, w in WEIGHTS.items())       # S4 P/E leg dropped (not obtained)


def breakeven(m, margin, close, **kw):
    beta = BETAS[m.t]["beta_blume"]
    rstar = solve(lambda r: central(m, r, **kw) * (1 - margin), 0.040, 0.60, close)
    if rstar is None:
        return None, None
    return rstar, rstar - beta * ERP


def fmt_y(y):
    return "n/a" if y is None else f"{y:.2%}"


def report(m, add_names):
    date, close = last_close(m.t)
    beta = BETAS[m.t]["beta_blume"]
    trig, why = m.addon()
    margin = 0.45 if trig else 0.40
    print(f"\n==================== {m.t}  close {close} ({date})  Blume beta {beta}  beta x ERP {beta * ERP:.2%}")
    for k in add_names:
        v = getattr(m, k)
        print(f"  {k}: " + (f"{v:.4f}" if isinstance(v, float) else str(v)))
    print(f"  D&A fit: life {m.life}y lag {m.lag}q RMSE {m.rmse:.1%} legacy0 {m.legacy0:.2f}; next: "
          + "; ".join(f"{l}y/{q}q {e:.1%}" for e, l, q, _ in m.fits[1:3]))
    print(f"  菲比斯 add-on: {why} -> margin {margin:.0%}")
    rstar, ystar = breakeven(m, margin, close)
    print(f"  BREAK-EVEN: r* {rstar:.2%}  y* {ystar:.2%}  (margin {margin:.0%})")
    for alt in (0.40, 0.45):
        if alt != margin:
            r2, y2 = breakeven(m, alt, close)
            print(f"  break-even at {alt:.0%}: r* {r2:.2%} y* {y2:.2%}")
    r_eq, _ = breakeven(m, 0.0, close)
    print(f"  S9: rate at which central = close: {r_eq:.2%}")
    print("  rate  y_impl   central  MoS@close  bear   base   bull")
    for r in RATES + [rstar]:
        c = central(m, r)
        sc = [m.run(s, r) for s in ("bear", "base", "bull")]
        y = r - beta * ERP
        print(f"  {r:5.2%} {y:6.2%}{'*' if y <= 0 else ' '} {c:8.1f} {1 - close / c:8.0%}  "
              + "  ".join(f"{x:6.1f}" for x in sc))
    d = m.run("base", rstar, detail=True)
    print(f"  base @r*: TV share {d['tv_share']:.0%}; rev y1 {d['revs'][0]:.0f} y10 {d['revs'][-1]:.0f}; "
          f"FCFF y1 {d['fcff'][0]:.0f} y5 {d['fcff'][4]:.0f} y10 {d['fcff'][-1]:.0f}")
    return dict(close=close, margin=margin, rstar=rstar, ystar=ystar, beta=beta)


def grid(m, key, scales, label):
    print(f"  grid rate x {label}: " + " ".join(f"x{s}" for s in scales))
    for r in RATES:
        print(f"   {r:5.2%} " + " ".join(f"{central(m, r, **{key: s}):7.1f}" for s in scales))


def eff(m, res, label, **kw):
    r2, y2 = breakeven(m, res["margin"], res["close"], **kw)
    print(f"  effect {label}: y* {fmt_y(y2)} ({(y2 - res['ystar']) * 100:+.2f} pts)" if y2 is not None
          else f"  effect {label}: n/a")


if __name__ == "__main__":
    g = Googl()
    rg = report(g, ["rev_ttm", "g_ttm", "m_ttm", "tax", "c0", "c_mid", "capex_ttm", "da_ttm", "eps_pe",
                    "lt_inv", "pref", "shares"])
    print(f"  S2 maintenance capex (value-neutral): gross PP&E {g.ppe_gross:.1f} / {g.life}y = "
          f"{g.ppe_gross / g.life:.1f}B; growth = TTM capex {g.capex_ttm:.1f} - that")
    d = g.run("base", rg["rstar"], detail=True)
    print("  base margins y1..y10: " + " ".join(f"{x:.1%}" for x in d["margins"]))
    print("  base capex/rev y1..y10: " + " ".join(f"{x:.1%}" for x in d["cap_int"]))
    grid(g, "gscale", (0.7, 0.85, 1.0, 1.15, 1.3), "growth")
    grid(g, "cscale", (0.8, 0.9, 1.0, 1.1, 1.2), "capex intensity")
    for e, l, q, lg in g.fits[1:3]:
        eff(g, rg, f"next fit {l}y/{q}q", life=l, lag=q, legacy0=lg)
    eff(g, rg, "no bear life cut", bear_cut=0.0)
    eff(g, rg, "holdings excluded (Anthropic care)", holdings=False)
    eff(g, rg, "leases not commenced $10B undiscounted", lease_nc=10.0)
    print(f"  per $10B leases: {lease_pv6(10.0) / g.shares:.2f}/share; holdings net {g.lt_inv - 0.21 * g.gains_ttm:.1f}B"
          f" = {(g.lt_inv - 0.21 * g.gains_ttm) / g.shares:.2f}/share")
    print(f"  capex x0.8 mid-cycle {g.c_mid * 0.8:.1%} (<20% -> 45% in that cell)")

    n = Nvda()
    rn = report(n, ["rev_ttm", "g_ttm", "gm_ttm", "ox_ttm", "ebit_ttm", "tax", "gm_mid", "ox_mid", "gm_worst",
                    "ox_worst", "capex_mid", "wc_ratio", "unverified", "lt_inv", "shares", "span", "span_growth"])
    print(f"  mid-cycle EBIT margin {n.gm_mid - n.ox_mid:.1%}; TTM {n.gm_ttm - n.ox_ttm:.1%}")
    for s in ("bear", "base", "bull"):
        mg = n.margins(s, n.default)
        print(f"  {s} GM/opex y1..y10: " + " ".join(f"{a:.1%}/{c:.1%}" for a, c in mg))
        print(f"  {s} growth: " + " ".join(f"{x:.1%}" for x in n.growth(s, 1.0)))
    d = n.run("base", rn["rstar"], detail=True)
    print(f"  N3 P/E-leg EPS (base avg y1-5): {sum(d['eps'][:5]) / 5:.2f}")
    grid(n, "mscale", (0.8, 0.9, 1.0, 1.1, 1.2), "mid-cycle EBIT margin")
    grid(n, "gscale", (0.7, 0.85, 1.0, 1.15, 1.3), "growth")
    for e, l, q, lg in n.fits[1:3]:
        eff(n, rn, f"next fit {l}y/{q}q", life=l, lag=q, legacy0=lg)
    eff(n, rn, "$44.2B unverified included", unverified=True)
    eff(n, rn, "holdings excluded", holdings=False)
    eff(n, rn, "INFO opex ratio at TTM instead of midpoint", ox_mid=n.ox_ttm)
    print(f"  per $10B fine or lease claim: {10 / n.shares:.2f}/share")
    # S4 departure: the P/E leg raises y* only if median peer P/E x EPS exceeds the central at r*
    for m, res, eps in ((g, rg, g.eps_pe), (n, rn, sum(d["eps"][:5]) / 5)):
        need = res["close"] / (1 - res["margin"])
        print(f"  {m.t} P/E leg: central needed at r* {need:.1f}; leg raises y* only if median P/E > {need / eps:.1f}x (EPS {eps:.2f})")
