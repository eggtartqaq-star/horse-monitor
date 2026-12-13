#!/usr/bin/env python3
"""
Valuation-rules review, Part 2 (per-name results of options A-D). Author: 𢦀鳩仔 (Valuation), 2026-12-13.

DESCRIPTIVE ONLY. The CIO's ranking was committed first (4b161f5) and is not changed by anything here.
Governing files: pre-registration 089ff3c, erratum 58d363c (2-year beta window governs),
ranking 4b161f5 (defines C's central value), Part 1 5d00fff, CRO ruling de7dbaf.

Read-only. Imports the three SAVED models unchanged (no edits, no new inputs) and Part 1's beta code.
No network calls and no broker calls.
Run:  python3 -I reports/committee/models/2026-12-12-rules-review/part2.py

Before this script was written, the saved models were run unchanged to confirm that they reproduce
their filed outputs (META: byte-identical to val_model_run_reissue.txt). The method below was fixed
before this script's first run.

FIXED METHOD
 1. Names: the six with a saved model (AMD, MRVL, INTU, MDT, WFC, META). KLAC, MU, INTC, BE have no
    saved model: every cell NOT COMPUTABLE. MRVL is valued post-Lumentum only (菲比斯: "Do not value
    MRVL standalone", 2026-12-04 moat; the binding trigger is post-deal).
 2. Review price = the close in the decision record (prereg, "Prices"): AMD 451.14, MRVL 151.91
    (2026-12-06 record L8); INTU 279.31, MDT 89.86, WFC 76.81 (2026-12-11 value-scan record L15);
    META 649.34 (2026-12-11 META record L22).
 3. Central value V(r) = each saved model's own central rule at discount rate r, nothing else changed:
      AMD   2/3 x weighted DCF(r) + 1/3 x multiples midpoint (xcheck.py; rate-independent)
      MRVL  [2/3 x standalone DCF(r) + 1/3 x multiples midpoint] x post-deal DCF(r) / standalone DCF(r)
      INTU, WFC  2/3 x weighted model(r) + 1/3 x peer P/E point (R6); MDT model-only (R5 fails)
      META  2/3 x weighted DCF(r) + 1/3 x P/E leg (re-issue, R4)
 4. Buy-below = V x (1 - m). Pass = review price <= buy-below (same as MoS >= m). Unrounded.
 5. Options (prereg table; ranking for C):
      A  r = 12%; m = 菲比斯's applied call, add-ons included (the current rule).
      B  r = rf + beta x 4.75; m = wide 20 / narrow 30 / none or eroding 40, + add-ons met in the model.
      C  r = max(higher Q1 reading + 2/3/4 by moat, 10y + 3); V = saved base-case DCF at the higher
         Q1 reading (ranking). Needs Q1 and the 10y.
      D  r as B; m = 25-60%, unmapped: shown at the range ends 25% and 60%, labelled as such.
    rf (10y), Q1 and every 2-year beta except META's are NOT COMPUTABLE (Part 1; erratum). Any cell
    needing one is NOT COMPUTABLE. Nothing is substituted.
 6. Reproduction check (A): |computed - filed| <= $1 for central and buy-below, against the figures
    in force: AMD $115 / $74.75 (val L101); MRVL ~$61 / $36 (val correction L142); INTU $289 / $188,
    MDT $55 / $39, WFC $66 / $43 (10 Dec val correction L135-137, the 12% column); META $381.2 /
    $247.77 (re-issue run L11, L15). Own-beta headline figures (10 Dec) are printed for comparison.
 7. Context, not a result (prereg work split: "reverse DCF on saved base cases"): break-even rate
    r*(m) at which V(r*) x (1 - m) = review price, by bisection on (highest terminal g + 0.1 pt, 30%).
    Under B or D a name passes iff rf + 4.75 x beta <= r*. For META only (2-year beta computable),
    the rf break-even = r* - 4.75 x beta is printed. If V at the lower bound is still short, "none".
"""
import contextlib
import importlib.util
import io
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[3]
MODELS = ROOT / "reports/equity/models"


def load(name, path, extra_path=None):
    if extra_path is not None:
        sys.path.insert(0, str(extra_path))
    spec = importlib.util.spec_from_file_location(name, path)
    mod = importlib.util.module_from_spec(spec)
    sys.modules[name] = mod
    with contextlib.redirect_stdout(io.StringIO()):
        spec.loader.exec_module(mod)
    if extra_path is not None:
        sys.path.remove(str(extra_path))
    return mod


# --- saved models, unchanged -------------------------------------------------------------------
MA = load("val_model", MODELS / "2026-12-04-mrvl-amd/val_model.py")          # xcheck imports this name
XC = load("xcheck_ma", MODELS / "2026-12-04-mrvl-amd/xcheck.py")              # multiples midpoints
del sys.modules["val_model"]
VAL = load("val_value", MODELS / "2026-12-10-value/val_model.py")
META = load("val_meta", MODELS / "2026-12-11-meta/val_model.py")
P1 = load("part1", HERE / "part1.py")

AMD_MULT = (XC.ape + XC.aev) / 2
MRVL_MULT = (XC.mpe + XC.mev) / 2
ERP = 4.75


def v_amd(r):
    return 2 / 3 * MA.run(wacc=r)["AMD"]["wtd"] + 1 / 3 * AMD_MULT


def v_mrvl(r):
    m = MA.run(wacc=r)["MRVL"]
    return (2 / 3 * m["wtd"] + 1 / 3 * MRVL_MULT) * m["wtd_post"] / m["wtd"]


def v_val(name):
    c = VAL.comps(name)

    def f(r):
        w = VAL.weighted(name, r)[0]
        return 2 / 3 * w + 1 / 3 * c["point"] if c["use"] else w
    return f


def v_meta(r):
    return META.central(r)


# name: (V(r), review price, price source, A margin + source, moat (width, trajectory), add-on met,
#        highest terminal g in the model, filed central / buy-below in force, own-beta headline)
NAMES = {
    "AMD": (v_amd, 451.14, "2026-12-06 record L8", 0.35, "30% +5 (Q4 run-rate as mid-cycle; moat L69)",
            ("narrow", "widening"), 0.05, 0.04, (115.0, 74.75), None),
    "MRVL": (v_mrvl, 151.91, "2026-12-06 record L8", 0.40, "35% +5 (deal pending; moat L70)",
             ("narrow", "stable"), 0.05, 0.04, (61.0, 36.0), None),
    "INTU": (v_val("INTU"), 279.31, "2026-12-11 value-scan record L15", 0.35, "35% (40% add-on not met; moat L60)",
             ("narrow", "eroding"), 0.0, 0.035, (289.0, 188.0), (355.7, 231.2)),
    "MDT": (v_val("MDT"), 89.86, "2026-12-11 value-scan record L15", 0.30, "30% (35% add-on not met; moat L61)",
            ("narrow", "stable"), 0.0, 0.035, (55.0, 39.0), (84.5, 59.15)),
    "WFC": (v_val("WFC"), 76.81, "2026-12-11 value-scan record L15", 0.35, "35% 'leverage' (40% add-on not met; moat L62)",
            ("narrow", "stable"), 0.0, 0.04, (66.0, 43.0), (83.7, 54.4)),
    "META": (v_meta, 649.34, "2026-12-11 META record L22", 0.35, "30% +5 (ruled; moat L105)",
             ("wide", "stable"), 0.05, 0.035, (381.2, 247.77), None),
}
B_BASE = {"wide": 0.20, "narrow": 0.30, "none": 0.40}
NC = "NOT COMPUTABLE"


def b_margin(width, traj, addon):
    base = 0.40 if (width == "none" or traj in ("eroding", "narrowing")) else B_BASE[width]
    return base + addon


def breakeven(f, price, m, g_max):
    lo, hi = g_max + 0.001, 0.30
    target = price / (1 - m)
    if f(lo) < target:
        return None
    for _ in range(80):
        mid = (lo + hi) / 2
        lo, hi = (mid, hi) if f(mid) > target else (lo, mid)
    return (lo + hi) / 2


def meta_beta():
    rows = {r["name"]: r for r in P1.q2()}
    m = rows["META"]
    assert m["used"] == 104 and m["fixed"], m
    return m["final"]


def main():
    beta_meta = meta_beta()
    print(f"Inputs: AMD multiples mid {AMD_MULT:.2f}; MRVL multiples mid {MRVL_MULT:.2f}; "
          f"META 2-year beta {beta_meta:.4f} (rate = rf + {ERP * beta_meta:.3f}); rf {NC}; Q1 {NC}")

    print("\n== Option A (12%, applied margin) and reproduction check ==")
    ok_all = True
    for n, (f, px, psrc, mA, msrc, moat, addon, gmax, filed, own) in NAMES.items():
        v = f(0.12)
        bb = v * (1 - mA)
        mos = (v - px) / v
        ok = abs(v - filed[0]) <= 1.0 and abs(bb - filed[1]) <= 1.0
        ok_all &= ok
        a25 = px <= v * 0.75
        print(f"  {n:4} price {px:7.2f} [{psrc}]  V {v:7.2f}  m {mA:.0%} [{msrc}]  buy-below {bb:7.2f}  "
              f"MoS {mos:+7.1%}  PASS {'YES' if px <= bb else 'NO'}  | filed {filed[0]} / {filed[1]}: "
              f"{'REPRODUCED' if ok else 'DIFFERS'} | at m=25% pass {'YES' if a25 else 'NO'}"
              + (f" | own-beta headline {own[0]} / {own[1]} (not option A)" if own else ""))
    print(f"  Option A reproduces every figure in force: {ok_all}")

    print("\n== Options B, C, D ==")
    for n, (f, px, psrc, mA, msrc, moat, addon, gmax, filed, own) in NAMES.items():
        mB = b_margin(*moat, addon)
        beta = f"2-year beta {beta_meta:.2f}" if n == "META" else "2-year beta " + NC
        print(f"  {n:4} moat {moat[0]}/{moat[1]}  B margin {mB:.0%}  | B: V, buy-below, pass {NC} (rf; {beta})"
              f"  | C: {NC} (Q1, 10y)  | D@25% and D@60% (range ends): {NC} (rf; {beta})")

    print("\n== Context, not a result: break-even rate r*(m), V(r*) x (1-m) = review price ==")
    for n, (f, px, psrc, mA, msrc, moat, addon, gmax, filed, own) in NAMES.items():
        mB = b_margin(*moat, addon)
        out = []
        for lab, m in (("m=0", 0.0), (f"B {mB:.0%}", mB), ("D 25%", 0.25), ("D 60%", 0.60)):
            r = breakeven(f, px, m, gmax)
            s = f"{lab}: {'none above ' + format(gmax + 0.001, '.1%') if r is None else format(r, '.2%')}"
            if n == "META" and r is not None:
                s += f" (rf <= {100 * r - ERP * beta_meta:.2f}%)"
            out.append(s)
        print(f"  {n:4} " + "  |  ".join(out))
    print(f"  META, CRO s.5 cushion: 12% exceeds META's CAPM rate iff rf < {12 - ERP * beta_meta:.2f}%")
    print("\nJuly names KLAC, MU, INTC, BE: no saved model; every cell of A-D NOT COMPUTABLE.")


if __name__ == "__main__":
    main()
