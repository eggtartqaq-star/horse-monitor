#!/usr/bin/env python3
"""
Valuation-rules review, Part 1 (Q1, Q2, Q3). Author: 𢦀鳩仔 (Valuation), 2026-12-12.

Pre-registration: reports/committee/2026-12-12-valuation-rules-review-prereg.md (commit 089ff3c).
Scope: Q1 to Q3 only. Part 2 (per-name option results) is not computed here.

Read-only. Local CSV files only. No network calls and no broker calls.
Run from anywhere:  python3 -I reports/committee/models/2026-12-12-rules-review/part1.py

FIXED METHOD (written before the first run. Q1 and Q2 unchanged since. Q3 corrected once
after the first run: the trajectory test was narrowed to the governing rule, eroding vs
not eroding, having also counted stable-vs-widening pairs; MRVL Dec was entered at its
base 35%, not 40% with the deal add-on. Verdict unchanged; Part 1 report, deviation 6.)
  Q2 beta
    1. Join each name's daily closes to SPY's on common dates (Webull bars on disk).
    2. Weekly close = the last common close in each Monday-to-Friday week. A partial
       final week is kept.
    3. Simple weekly returns: C_t / C_{t-1} - 1.
    4. Raw beta = OLS slope of name on SPY: cov / var (same denominators).
    5. Blume: 0.67 * raw + 0.33. Floor: max(0.80, Blume). (Prereg, Q2.)
    6. Fixed measure = the last 104 weekly returns (2 years). Under 104 available, the
       fixed measure is NOT COMPUTABLE. Under 52, NOT COMPUTABLE on any reading.
       Betas on 52-103 weeks are printed only as a labelled alternative reading,
       because the prereg's 52-week floor and its 2-year measure conflict.
    7. File choice: for each name, the single on-disk file with the most weekly
       returns against SPY; on a tie, the later end date. Files are never stitched.
       SPY: the SPY file from the same pull where one exists (META: 11 Dec pack);
       otherwise the 10 Dec scan SPY (600 bars).
    8. CAPM rate = rf + beta_final * 4.75 (ERP 4.75%: unsourced convention, held fixed).
       rf = 10y Treasury yield on the review date (Treasury, else FRED). If rf is not
       available, every rate is NOT COMPUTABLE. The script then prints only:
         - each rate as "rf + beta * 4.75";
         - the rf band in which a rate lands within 12% +/- 1: [11 - 4.75b, 13 - 4.75b];
         - the rf-free test: if 4.75 * (max b - min b) > 2.0 points, no single rf can
           put every rate within +/- 1 of 12%.
  Q1 (SPY implied return, no margin of safety; S&P 500 at the 10 Dec close)
    (i)  operating earnings yield + 10y breakeven inflation
    (ii) dividend yield + buyback yield + 10y yield
    Pass if >= 12%. Both fail -> "the market fails our gate"; split -> "mixed".
    Equity inputs from S&P DJI or SSGA only, otherwise NOT COMPUTABLE (prereg, Data limits).
    Operating EPS basis fixed before any fetch: trailing four quarters, actual (not estimates).
  Q3 (margin-of-safety schedule): the record of 菲比斯's calls, cited by file and line, is
    tested for (a) a source in a governing file or Owner ruling and (b) widening as the
    moat narrows (width), plus the trajectory rule in .claude/agents/valuation-analyst.md L27-28.
"""
import csv
import datetime as dt
import math
from pathlib import Path

ROOT = Path(__file__).resolve().parents[4]
SCAN = ROOT / "reports/quant/models/2026-12-10-scan/data"
META_DIR = ROOT / "reports/equity/models/2026-12-11-meta"
MA_DIR = ROOT / "reports/equity/models/2026-12-04-mrvl-amd"

ERP = 4.75             # percentage points; unsourced convention (prereg Q2), held fixed
BLUME_W, BLUME_C = 0.67, 0.33
FLOOR = 0.80
TARGET, BAND = 12.0, 1.0
FIXED_WEEKS, MIN_WEEKS = 104, 52

# rf: 10y Treasury yield on the review date (12 Dec 2026, a Saturday, so the yield in
# force is the 11 Dec close). home.treasury.gov and fred.stlouisfed.org are both outside
# this session's network (proxy 403 / DNS refusal, 12 Dec). Not substituted.
RF = None
RF_REASON = ("home.treasury.gov and fred.stlouisfed.org unreachable from this session "
             "(12 Dec 2026); on-disk 10y readings are 8-10 Dec and search-sourced, not the review date")

# Candidate files per name (all Webull read-only pulls, per their commit messages / packs).
CANDIDATES = {
    "META": [META_DIR / "META_daily_webull_2026-12-11.csv", SCAN / "META.csv"],
    "AMD":  [SCAN / "AMD.csv", MA_DIR / "AMD_daily_webull_2026-12-04.csv"],
    "MRVL": [MA_DIR / "MRVL_daily_webull_2026-12-04.csv"],
    "AVGO": [SCAN / "AVGO.csv", MA_DIR / "AVGO_daily_webull_2026-12-02.csv"],
    "INTU": [SCAN / "INTU.csv"],
    "MDT":  [SCAN / "MDT.csv"],
    "WFC":  [SCAN / "WFC.csv"],
}
SPY_FOR = {META_DIR: META_DIR / "SPY_daily_webull_2026-12-11.csv"}
SPY_DEFAULT = SCAN / "SPY.csv"


def load_closes(path):
    with open(path, newline="") as f:
        rows = list(csv.reader(f))
    head = [h.strip().lower() for h in rows[0]]
    di, ci = head.index("date"), head.index("close")
    out = {}
    for r in rows[1:]:
        d = dt.date.fromisoformat(r[di].strip())
        c = float(r[ci])
        assert c > 0 and d not in out, (path, d)
        out[d] = c
    return out


def week_key(d):
    return d + dt.timedelta(days=4 - d.weekday())   # the Friday of that Mon-Fri week


def weekly_returns(name_closes, spy_closes):
    common = sorted(set(name_closes) & set(spy_closes))
    last = {}
    for d in common:
        last[week_key(d)] = d                        # keeps the last common day per week
    days = [last[k] for k in sorted(last)]
    ri = [name_closes[b] / name_closes[a] - 1 for a, b in zip(days, days[1:])]
    rm = [spy_closes[b] / spy_closes[a] - 1 for a, b in zip(days, days[1:])]
    return days, ri, rm


def ols(x, y):
    n = len(x)
    mx, my = sum(x) / n, sum(y) / n
    sxx = sum((a - mx) ** 2 for a in x)
    sxy = sum((a - mx) * (b - my) for a, b in zip(x, y))
    b = sxy / sxx
    a = my - b * mx
    sse = sum((yy - a - b * xx) ** 2 for xx, yy in zip(x, y))
    se = math.sqrt(sse / (n - 2) / sxx)
    syy = sum((v - my) ** 2 for v in y)
    return b, se, 1 - sse / syy


def adjust(raw):
    return max(FLOOR, BLUME_W * raw + BLUME_C)


def spy_check():
    a, b = load_closes(SPY_DEFAULT), load_closes(SPY_FOR[META_DIR])
    common = sorted(set(a) & set(b))
    worst = max(abs(a[d] / b[d] - 1) for d in common)
    return len(common), worst


def q2():
    rows = []
    for name, files in CANDIDATES.items():
        best = None
        for f in files:
            spy = load_closes(SPY_FOR.get(f.parent, SPY_DEFAULT))
            days, ri, rm = weekly_returns(load_closes(f), spy)
            key = (len(ri), days[-1])
            if best is None or key > best[0]:
                best = (key, f, days, ri, rm)
        (_, f, days, ri, rm) = best
        n = len(ri)
        row = {"name": name, "file": f.relative_to(ROOT).as_posix(), "weeks": n}
        if n < MIN_WEEKS:
            row["status"] = f"NOT COMPUTABLE ({n} weeks < 52)"
            rows.append(row)
            continue
        use = min(n, FIXED_WEEKS)
        x, y = rm[-use:], ri[-use:]
        b, se, r2 = ols(x, y)
        row.update(start=days[-use - 1], end=days[-1], used=use, raw=b, se=se, r2=r2,
                   blume=BLUME_W * b + BLUME_C, final=adjust(b),
                   lo=adjust(b - se), hi=adjust(b + se),
                   fixed=(n >= FIXED_WEEKS))
        row["status"] = ("fixed measure (2 years)" if row["fixed"]
                         else f"NOT COMPUTABLE on the fixed measure ({n} weeks < 104); "
                              f"alternative reading only")
        rows.append(row)
    return rows


def rf_band(beta):
    return TARGET - BAND - ERP * beta, TARGET + BAND - ERP * beta


def joint(rows):
    if not rows:
        return None
    lo = max(rf_band(r["final"])[0] for r in rows)
    hi = min(rf_band(r["final"])[1] for r in rows)
    spread = ERP * (max(r["final"] for r in rows) - min(r["final"] for r in rows))
    return lo, hi, spread


def q1():
    # Formulas are fixed; every input is absent, so nothing is computed.
    inputs = {
        "operating EPS (trailing 4Q, actual) / S&P 500 at 10 Dec close": None,
        "10y breakeven inflation, 10 Dec": None,
        "dividend yield (trailing 12m)": None,
        "buyback yield (trailing 12m)": None,
        "10y yield, 10 Dec": None,
    }
    reason = ("S&P DJI (www.spglobal.com: proxy 403) and SSGA (www.ssga.com: DNS refusal) "
              "unreachable; Treasury and FRED unreachable for the 10y and breakeven")
    return inputs, reason


# Q3: 菲比斯's recorded calls. (width, trajectory, required MoS low, high, source)
Q3_CALLS = [
    ("MSFT", "wide", "narrowing", 20, 20, "reports/equity/2026-08-21-msft-moat.md L21-28"),
    ("AAPL", "wide", "narrowing", 20, 20, "reports/equity/2026-11-16-aapl-moat.md L19-26 (25% conditional)"),
    ("KLAC", "wide", "widening", 25, 30, "reports/equity/2026-07-19-klac-moat.md L11, L150-153"),
    ("META", "wide", "stable", 30, 30, "reports/equity/2026-12-11-meta-moat.md L9-12 (35% conditional, ruled L105)"),
    ("6160.HK", "narrow", "widening", 30, 30, "reports/equity/2026-08-14-6160hk-moat.md L15-21"),
    ("AMD", "narrow", "widening", 30, 30, "reports/equity/2026-12-04-mrvl-amd-moat.md L10-12"),
    ("MDT", "narrow", "stable", 30, 30, "reports/equity/2026-12-10-intu-mdt-wfc-moat.md L9-12"),
    ("WFC", "narrow", "stable", 35, 35, "reports/equity/2026-12-10-intu-mdt-wfc-moat.md L9-12"),
    ("INTU", "narrow", "eroding", 35, 35, "reports/equity/2026-12-10-intu-mdt-wfc-moat.md L9-12"),
    ("MRVL Jul", "narrow", "eroding", 35, 40, "reports/equity/2026-07-19-mrvl-moat.md L4, L40"),
    ("MRVL Dec", "narrow", "stable", 35, 35, "reports/equity/2026-12-04-mrvl-amd-moat.md L10-12; memory/decisions/2026-12-06-mrvl-amd-review.md L49 (base 35%; +5 deal add-on excluded like every other conditional add-on)"),
    ("MU", "narrow", "widening", 40, 50, "reports/equity/2026-07-18-mu-moat.md L8, L153"),
    ("BE", "narrow", "widening", 60, 60, "reports/equity/2026-07-19-be-moat.md L10, L201"),
    ("INTC", "narrow/none", "eroding", 50, 50, "reports/equity/2026-07-28-intc-moat.md L6-9, L80"),
    ("0100.HK", "none", "-", 60, 60, "reports/equity/2026-07-30-minimax-moat.md L424"),
]
RANK = {"wide": 0, "narrow": 1, "narrow/none": 1.5, "none": 2}
ERODING = {"narrowing", "eroding"}          # valuation-analyst.md L27-28: "narrow or eroding"
NOT_ERODING = {"widening", "stable"}


def q3():
    by = {}
    for n, w, t, lo, hi, s in Q3_CALLS:
        by.setdefault(w, []).append((lo, hi))
    ranges = {w: (min(a for a, _ in v), max(b for _, b in v)) for w, v in by.items()}
    width_inv = [(a[0], b[0]) for a in Q3_CALLS for b in Q3_CALLS
                 if RANK[a[1]] < RANK[b[1]] and a[3] > b[4]]          # wider moat, larger MoS
    traj_inv = [(a[0], b[0]) for a in Q3_CALLS for b in Q3_CALLS
                if a[1] == b[1] and a[2] in ERODING and b[2] in NOT_ERODING
                and a[4] < b[3]]                                      # eroding name, smaller MoS
    below_floor = [c[0] for c in Q3_CALLS if c[4] < 25]
    return ranges, width_inv, traj_inv, below_floor


def main():
    print("== Q1: SPY implied return (no margin of safety) ==")
    inputs, reason = q1()
    for k, v in inputs.items():
        print(f"  {k}: {v}")
    print(f"  Q1 (i) and (ii): NOT COMPUTABLE. {reason}")

    print("\n== Q2: betas ==")
    n_common, worst = spy_check()
    print(f"  SPY consistency, scan vs 11 Dec pack: {n_common} common days, max |diff| {worst:.2e}")
    rows = q2()
    print(f"  rf: {'NOT COMPUTABLE: ' + RF_REASON if RF is None else RF}")
    for r in rows:
        if "raw" not in r:
            print(f"  {r['name']:5} {r['status']}  [{r['file']}]")
            continue
        lo_rf, hi_rf = rf_band(r["final"])
        print(f"  {r['name']:5} weeks {r['used']:3} ({r['start']}..{r['end']})  raw {r['raw']:.3f} "
              f"(se {r['se']:.3f}, R2 {r['r2']:.2f})  Blume {r['blume']:.3f}  final {r['final']:.3f} "
              f"(+/-1se {r['lo']:.2f}-{r['hi']:.2f})  rate = rf + {ERP * r['final']:.2f}  "
              f"in 11-13% iff rf in [{lo_rf:.2f}, {hi_rf:.2f}]  -- {r['status']}  [{r['file']}]")
    readings = {
        "S strict 2-year (fixed measure)": [r for r in rows if r.get("fixed")],
        "P prereg text (52-wk floor; INTU/MDT/WFC excluded per Data limits)":
            [r for r in rows if "raw" in r and r["name"] not in ("INTU", "MDT", "WFC")],
        "F 52-wk floor, all bars on disk": [r for r in rows if "raw" in r],
    }
    for label, rs in readings.items():
        lo, hi, spread = joint(rs)
        names = ",".join(r["name"] for r in rs)
        verdict = ("no rf puts every rate within +/-1 of 12% -> HURDLE RATE"
                   if hi < lo else f"all within +/-1 only if rf in [{lo:.2f}, {hi:.2f}]")
        print(f"  Reading {label}: {names}; spread {spread:.2f} pts; {verdict}")

    print("\n== Q3: margin-of-safety record ==")
    ranges, width_inv, traj_inv, below_floor = q3()
    for w, (lo, hi) in ranges.items():
        print(f"  {w:11} {lo}-{hi}%")
    print(f"  width inversions (wider moat, larger MoS): {width_inv}")
    print(f"  trajectory inversions (same width, eroding/narrowing got less than stable/widening): {traj_inv}")
    print(f"  calls below the 25% floor: {below_floor}")


if __name__ == "__main__":
    main()
