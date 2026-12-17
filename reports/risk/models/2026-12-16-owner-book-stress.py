#!/usr/bin/env python3
"""Owner-book stress test, 2026-12-16 (Mario, Stress Testing, Dept 6).

Commission: CRO ruling reports/risk/2026-12-16-owner-portfolio-cro.md §2 and §4.
Scenarios, not forecasts. Standard library only. Read-only: this script reads
JSON bar files and prints results; it touches no broker and writes no files.

Inputs
  config/portfolio.yaml (Owner chat 16 Dec, not broker-verified):
      LNW ~US$6,460 · QQQ ~US$4,640 · cash US$1,820.40
  reports/equity/models/2026-12-16-googl-nvda/webull/{QQQ,NVDA,SPY}_bars.json
      Webull read-only daily bars, 520 sessions, 2024-11-18 to 2026-12-15,
      result[0].result[], newest first. Older bars are back-adjusted by Webull
      (non-round prices); used exactly as returned. Single source, not checked
      against a second feed. Calendar check (17 Dec): every missing weekday is a
      US market closure; 2026-11-27 (half-day) is present in all four files and
      2026-11-26 (Thanksgiving) is the closed session.
  Context episode (not in the bars): Nasdaq-100 2022, drawdown of at least 34%
      from highs, per Nasdaq's Q3 2022 commentary
      https://www.nasdaq.com/articles/whats-in-store-for-q4-for-the-nasdaq-100
      (search-engine excerpt only; the page could not be fetched from this session).

Run:  python3 -I reports/risk/models/2026-12-16-owner-book-stress.py
"""
import hashlib
import json
import os
from datetime import date

ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", ".."))
BARS = os.path.join(ROOT, "reports", "equity", "models", "2026-12-16-googl-nvda", "webull")

# ---- Book (config/portfolio.yaml, 16 Dec, Owner estimates) -------------------
LNW = 6460.00          # liquid_net_worth_usd_approx
QQQ_NOW = 4640.00      # holdings[QQQ].value_usd_approx
CASH_NOW = 1820.40     # cash_balance (sum with QQQ = 6,460.40; 0.40 rounding)
DD_LIMIT = 0.20        # config/risk-limits.yaml portfolio.max_drawdown
CASH_FLOOR = 0.10      # config/risk-limits.yaml portfolio.cash_floor

BOOKS = {
    # name: (QQQ US$, cash US$). Alternatives assume trim proceeds stay as USD
    # cash and ignore fees and tax [A]; LNW is unchanged by the trim.
    "Current (71.8%)": (QQQ_NOW, CASH_NOW),
    "QQQ 40% of LNW": (round(0.40 * LNW, 2), round(LNW - 0.40 * LNW, 2)),
    "QQQ 35% (CRO US$2,261)": (2261.00, round(LNW - 2261.00, 2)),
}


def sha(path):
    with open(path, "rb") as f:
        return hashlib.sha256(f.read()).hexdigest()[:16]


def load(sym):
    path = os.path.join(BARS, f"{sym}_bars.json")
    rows = json.load(open(path))["result"][0]["result"]
    rows = sorted(rows, key=lambda r: r["time"])  # oldest first
    d = [date.fromisoformat(r["time"][:10]) for r in rows]
    c = [float(r["close"]) for r in rows]
    lo = [float(r["low"]) for r in rows]
    return path, d, c, lo


def ret_on(d, c, day):
    i = d.index(day)
    return c[i] / c[i - 1] - 1


def worst_window(d, c, lo, n):
    """Worst n-session close-to-close move, plus the worst intraday low reached
    inside the same window measured from the starting close (severe variant)."""
    best = None
    for i in range(n, len(c)):
        r = c[i] / c[i - n] - 1
        if best is None or r < best[0]:
            rl = min(lo[i - n + 1:i + 1]) / c[i - n] - 1
            best = (r, d[i - n], d[i], rl)
    return best


def max_drawdown(d, c, lo):
    peak_i, mdd = 0, (0.0, 0, 0)
    for i in range(len(c)):
        if c[i] > c[peak_i]:
            peak_i = i
        dd = c[i] / c[peak_i] - 1
        if dd < mdd[0]:
            mdd = (dd, peak_i, i)
    dd, p, t = mdd
    rec = next((d[k] for k in range(t + 1, len(c)) if c[k] >= c[p]), None)
    low_dd = min(lo[p:t + 1]) / c[p] - 1
    return dd, d[p], c[p], d[t], c[t], rec, low_dd


def recovery(d, c, start_i, level):
    """First session after start_i whose close is >= level, and sessions taken."""
    for k in range(start_i + 1, len(c)):
        if c[k] >= level:
            return d[k], k - start_i
    return None, None


def apply(shock):
    out = {}
    for name, (q, cash) in BOOKS.items():
        loss = q * shock                      # shock is negative
        lnw_after = q + cash + loss
        out[name] = dict(loss=loss, pct=loss / LNW, cash_pct=cash / lnw_after,
                         dd_breach=(-loss / LNW) >= DD_LIMIT,
                         cash_ok=cash / lnw_after >= CASH_FLOOR)
    return out


def main():
    qp, d, c, lo = load("QQQ")
    np_, nd, nc, _ = load("NVDA")
    sp, sd, sc, _ = load("SPY")
    assert d == nd == sd and len(d) == 520
    print("Inputs (sha256[:16]):")
    for p in (qp, np_, sp):
        print(f"  {os.path.relpath(p, ROOT)}  {sha(p)}")
    print(f"  QQQ window {d[0]} -> {d[-1]}, n={len(d)}, last close {c[-1]}")

    print("\nBooks:")
    for name, (q, cash) in BOOKS.items():
        print(f"  {name:24s} QQQ {q:9,.2f} ({q / LNW:6.2%})  cash {cash:9,.2f} ({cash / LNW:6.2%})")

    nov20 = date(2026, 11, 20)
    i20 = d.index(nov20)
    r20 = ret_on(d, c, nov20)
    r20_low = lo[i20] / c[i20 - 1] - 1
    rec20 = recovery(d, c, i20, c[i20 - 1])
    print(f"\n(a) 20 Nov 2026: QQQ {r20:.4%} close-to-close, {r20_low:.4%} to the intraday low;"
          f" NVDA {ret_on(nd, nc, nov20):.4%}; SPY {ret_on(sd, sc, nov20):.4%};"
          f" QQQ back to 19 Nov close on {rec20[0]} ({rec20[1]} sessions)")

    w = {}
    for n in (1, 5, 20):
        r, a, b, rl = worst_window(d, c, lo, n)
        bi = d.index(b)
        rec = recovery(d, c, bi, c[d.index(a)])
        w[n] = (r, a, b, rl, rec)
        extra = ""
        if n == 1:
            extra = f"; NVDA {ret_on(nd, nc, b):.4%}; SPY {ret_on(sd, sc, b):.4%}"
        print(f"(c) worst {n:2d}-session: {r:.4%} close {a} -> {b}; to intraday low {rl:.4%};"
              f" back to start close {rec[0]} ({rec[1]} sessions){extra}")

    # Rank of 20 Nov among all 1-session falls, and the worst prior-close-to-low day
    one = sorted((c[i] / c[i - 1] - 1, d[i]) for i in range(1, len(c)))
    rank20 = [x[1] for x in one].index(nov20) + 1
    print(f"    20 Nov ranks #{rank20} of {len(one)} one-session moves; worst three: "
          + ", ".join(f"{x[1]} {x[0]:.4%}" for x in one[:3]))
    cl = min((lo[i] / c[i - 1] - 1, i) for i in range(1, len(c)))
    cl_rec = recovery(d, c, cl[1], c[cl[1] - 1])
    print(f"(c') worst prior-close-to-intraday-low: {cl[0]:.4%} on {d[cl[1]]};"
          f" back to prior close {cl_rec[0]} ({cl_rec[1]} sessions)")

    dd, pd_, pc, td, tc, rec, low_dd = max_drawdown(d, c, lo)
    since_trough = recovery(d, c, d.index(td), pc)
    print(f"(d) max drawdown (close): {dd:.4%}  peak {pd_} {pc}  trough {td} {tc};"
          f" to intraday low {low_dd:.4%}; recovered {rec} ({since_trough[1]} sessions after trough,"
          f" {d.index(rec) - d.index(pd_)} after peak)")
    hi = max(range(len(c)), key=lambda k: c[k])
    tr = min(range(hi, len(c)), key=lambda k: c[k])
    ep = c[tr] / c[hi] - 1
    print(f"    open 2026 episode: high close {d[hi]} {c[hi]} -> low close {d[tr]} {c[tr]} = {ep:.4%};"
          f" 15 Dec close {c[-1]} = {c[-1] / c[hi] - 1:.4%} below the high (not recovered)")

    scen = [
        ("(a) 20 Nov-type day", r20),
        ("(a') 20 Nov to intraday low", r20_low),
        ("(b) QQQ -28% (20% trigger)", -0.28),
        (f"(c) worst 1-day {w[1][2]}", w[1][0]),
        (f"(c') worst close-to-low {d[cl[1]]}", cl[0]),
        (f"(c) worst 5-day {w[5][1]}->{w[5][2]}", w[5][0]),
        (f"(c) worst 20-day {w[20][1]}->{w[20][2]}", w[20][0]),
        (f"(d) max DD {pd_}->{td}", dd),
        (f"(d') max DD to intraday low", low_dd),
        (f"open episode {d[hi]}->{d[tr]}", ep),
        ("(e) NDX 2022, >=34% (context)", -0.34),
    ]
    print("\nScenario results: loss US$ (% of LNW) | cash % of LNW after | 20% DD trigger")
    for label, s in scen:
        res = apply(s)
        cells = []
        for name in BOOKS:
            x = res[name]
            flag = "BREACH" if x["dd_breach"] else "ok"
            cash_flag = "" if x["cash_ok"] else " CASH<10%"
            cells.append(f"{x['loss']:9,.2f} ({x['pct']:7.2%}) cash {x['cash_pct']:6.1%} {flag}{cash_flag}")
        print(f"  {label:38s} QQQ {s:8.2%} | " + " | ".join(cells))

    print("\nReverse stress: QQQ fall that uses the whole 20% drawdown budget (from the 16 Dec mark)")
    for name, (q, cash) in BOOKS.items():
        print(f"  {name:24s} {DD_LIMIT * LNW:,.2f} / {q:,.2f} = {DD_LIMIT * LNW / q:.2%}"
              f"   | QQQ to zero = {q / LNW:.2%} of LNW")

    print("\nCRO interim tail floor (VB-2, 5% of LNW) recomputed with the worst 1-day fall on file")
    for name, (q, cash) in BOOKS.items():
        print(f"  {name:24s} {q / LNW:.2%} x {-w[1][0]:.4%} = {q / LNW * -w[1][0]:.2%}"
              f"  (with 20 Nov's 5.67%: {q / LNW * -r20:.2%})")

    print("\nTrim cost proxy: upside forgone on a 23 Nov-type day (QQQ {:+.4%})".format(
        ret_on(d, c, date(2026, 11, 23))))
    up = ret_on(d, c, date(2026, 11, 23))
    for name, (q, cash) in BOOKS.items():
        print(f"  {name:24s} sold {QQQ_NOW - q:,.2f}; forgone {(QQQ_NOW - q) * up:,.2f}")
    print(f"\nOne QQQ option contract (100 shares) at the 15 Dec close = {100 * c[-1]:,.2f}"
          f" = {100 * c[-1] / QQQ_NOW:.1f}x the current QQQ line")


if __name__ == "__main__":
    main()
