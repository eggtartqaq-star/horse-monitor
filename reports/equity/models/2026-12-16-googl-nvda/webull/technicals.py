#!/usr/bin/env python3
"""老詹 (Dept 5) technicals for GOOGL, NVDA, QQQ v SPY. 2026-12-16.

Stdlib only. Reads the Webull read-only daily bars saved next to this file
({GOOGL,NVDA,QQQ,SPY}_bars.json, newest first) and prints every figure used in
reports/technical/2026-12-16-googl-nvda-qqq-technicals.md.

Run:  python3 -I technicals.py [data_dir]

Methods: SMA on closes; EMA with alpha 2/(n+1) seeded by the first n-SMA;
RSI(14) and ATR(14) Wilder (alpha 1/14, seeded by simple mean); MACD 12/26/9.
Weeks are ISO weeks; the week's close is its last session's close.
The week of 14 Dec 2026 is partial (14-15 Dec) and is flagged, not used as a
completed weekly close.
"""
import json
import os
import sys
from collections import OrderedDict
from datetime import date

DIR = sys.argv[1] if len(sys.argv) > 1 else os.path.dirname(os.path.abspath(__file__))
TICKERS = ["GOOGL", "NVDA", "QQQ", "SPY"]


def load(t):
    with open(os.path.join(DIR, f"{t}_bars.json")) as f:
        raw = json.load(f)
    rows = raw["result"][0]["result"]
    out = []
    for r in rows:
        d = date.fromisoformat(r["time"][:10])
        out.append(dict(d=d, o=float(r["open"]), h=float(r["high"]), l=float(r["low"]),
                        c=float(r["close"]), v=float(r["volume"])))
    out.sort(key=lambda x: x["d"])
    return out


def sma(xs, n):
    out = [None] * len(xs)
    s = 0.0
    for i, x in enumerate(xs):
        s += x
        if i >= n:
            s -= xs[i - n]
        if i >= n - 1:
            out[i] = s / n
    return out


def ema(xs, n):
    out = [None] * len(xs)
    k = 2 / (n + 1)
    start = next(i for i, x in enumerate(xs) if x is not None)
    if len(xs) - start < n:
        return out
    seed = sum(xs[start:start + n]) / n
    out[start + n - 1] = seed
    for i in range(start + n, len(xs)):
        out[i] = xs[i] * k + out[i - 1] * (1 - k)
    return out


def rsi_wilder(cl, n=14):
    out = [None] * len(cl)
    g = [max(cl[i] - cl[i - 1], 0) for i in range(1, len(cl))]
    lo = [max(cl[i - 1] - cl[i], 0) for i in range(1, len(cl))]
    if len(g) < n:
        return out
    ag, al = sum(g[:n]) / n, sum(lo[:n]) / n
    out[n] = 100 if al == 0 else 100 - 100 / (1 + ag / al)
    for i in range(n, len(g)):
        ag = (ag * (n - 1) + g[i]) / n
        al = (al * (n - 1) + lo[i]) / n
        out[i + 1] = 100 if al == 0 else 100 - 100 / (1 + ag / al)
    return out


def atr_wilder(bars, n=14):
    tr = [bars[0]["h"] - bars[0]["l"]]
    for i in range(1, len(bars)):
        pc = bars[i - 1]["c"]
        tr.append(max(bars[i]["h"] - bars[i]["l"], abs(bars[i]["h"] - pc), abs(bars[i]["l"] - pc)))
    out = [None] * len(bars)
    if len(tr) <= n:
        return out
    a = sum(tr[1:n + 1]) / n
    out[n] = a
    for i in range(n + 1, len(tr)):
        a = (a * (n - 1) + tr[i]) / n
        out[i] = a
    return out


def macd(cl):
    e12, e26 = ema(cl, 12), ema(cl, 26)
    line = [a - b if a is not None and b is not None else None for a, b in zip(e12, e26)]
    sig = ema(line, 9)
    hist = [a - b if a is not None and b is not None else None for a, b in zip(line, sig)]
    return line, sig, hist


def weekly(bars):
    wk = OrderedDict()
    for b in bars:
        key = b["d"].isocalendar()[:2]
        if key not in wk:
            wk[key] = dict(start=b["d"], d=b["d"], o=b["o"], h=b["h"], l=b["l"], c=b["c"], v=b["v"], n=1)
        else:
            w = wk[key]
            w["d"], w["h"], w["l"], w["c"] = b["d"], max(w["h"], b["h"]), min(w["l"], b["l"]), b["c"]
            w["v"] += b["v"]
            w["n"] += 1
    return list(wk.values())


def pct(a, b):
    return (a / b - 1) * 100


def pivots(bars, k, key_hi="h", key_lo="l"):
    """Fractal pivots: bar i is a pivot high/low if it is the extreme of i-k..i+k."""
    hi, lo = [], []
    for i in range(k, len(bars) - k):
        win = bars[i - k:i + k + 1]
        if bars[i][key_hi] == max(x[key_hi] for x in win):
            hi.append(i)
        if bars[i][key_lo] == min(x[key_lo] for x in win):
            lo.append(i)
    return hi, lo


def integrity(t, bars):
    ds = [b["d"] for b in bars]
    dup = len(ds) - len(set(ds))
    bad = [b["d"] for b in bars if not (b["l"] <= min(b["o"], b["c"]) and b["h"] >= max(b["o"], b["c"]) and b["l"] > 0)]
    zero = [b["d"] for b in bars if b["v"] <= 0]
    # missing weekdays
    from datetime import timedelta
    miss = []
    d = ds[0]
    s = set(ds)
    while d <= ds[-1]:
        if d.weekday() < 5 and d not in s:
            miss.append(d.isoformat())
        d += timedelta(days=1)
    print(f"[{t}] bars={len(bars)} {ds[0]}..{ds[-1]} dup={dup} ohlc_bad={len(bad)} zero_vol={len(zero)} missing_weekdays={len(miss)}")
    print("   missing:", ", ".join(miss))
    # decimal-format change (back-adjustment hint)
    return ds


def report(t, bars, spy, qqq):
    cl = [b["c"] for b in bars]
    n = len(bars)
    last = bars[-1]
    s20, s50, s200 = sma(cl, 20), sma(cl, 50), sma(cl, 200)
    r = rsi_wilder(cl)
    ml, ms, mh = macd(cl)
    at = atr_wilder(bars)
    print(f"\n==================== {t} ====================")
    print(f"last {last['d']} O {last['o']} H {last['h']} L {last['l']} C {last['c']} V {last['v']:.0f}")
    for lab, s in (("SMA20", s20), ("SMA50", s50), ("SMA200", s200)):
        print(f"{lab} {s[-1]:.2f}  price {pct(last['c'], s[-1]):+.2f}%  slope10 {pct(s[-1], s[-11]):+.2f}%  slope20 {pct(s[-1], s[-21]):+.2f}%")
    # last cross of SMA50 v SMA200
    for i in range(n - 1, 200, -1):
        if s50[i] is not None and s200[i] is not None and s50[i - 1] is not None and s200[i - 1] is not None:
            if (s50[i] - s200[i]) * (s50[i - 1] - s200[i - 1]) < 0:
                print(f"last SMA50/SMA200 cross {bars[i]['d']} ({'golden' if s50[i] > s200[i] else 'death'})")
                break
    # last close above SMA50 / SMA200
    for lab, s in (("SMA50", s50), ("SMA200", s200)):
        j = next((i for i in range(n - 1, -1, -1) if s[i] is not None and cl[i] > s[i]), None)
        print(f"last close above {lab}: {bars[j]['d'] if j is not None else 'none'} ({n - 1 - j} sessions ago)" if j is not None else f"never above {lab}")
    print(f"RSI14 {r[-1]:.2f}  prev5 {[round(x, 1) for x in r[-6:-1]]}")
    print(f"MACD {ml[-1]:.3f} signal {ms[-1]:.3f} hist {mh[-1]:.3f}  hist prev5 {[round(x, 3) for x in mh[-6:-1]]}")
    # last MACD cross
    for i in range(n - 1, 40, -1):
        if mh[i] is not None and mh[i - 1] is not None and mh[i] * mh[i - 1] < 0:
            print(f"last MACD signal cross {bars[i]['d']} ({'up' if mh[i] > 0 else 'down'})")
            break
    print(f"ATR14 {at[-1]:.2f} ({at[-1] / last['c'] * 100:.2f}%)  ATR14 50 sessions ago {at[-51]:.2f}")
    # drawdowns
    hi_all = max(range(n), key=lambda i: bars[i]["h"])
    hic_all = max(range(n), key=lambda i: cl[i])
    w252 = range(n - 252, n)
    hi52 = max(w252, key=lambda i: bars[i]["h"])
    lo52 = min(w252, key=lambda i: bars[i]["l"])
    loc52 = min(w252, key=lambda i: cl[i])
    print(f"window high {bars[hi_all]['h']} on {bars[hi_all]['d']}; DD from it {pct(last['c'], bars[hi_all]['h']):.2f}%")
    print(f"window closing high {cl[hic_all]} on {bars[hic_all]['d']}; DD {pct(last['c'], cl[hic_all]):.2f}%")
    print(f"52w (252 sessions) high {bars[hi52]['h']} {bars[hi52]['d']}  low {bars[lo52]['l']} {bars[lo52]['d']}  closing low {cl[loc52]} {bars[loc52]['d']}")
    print(f"price vs 52w low {pct(last['c'], bars[lo52]['l']):+.2f}%")
    # base evidence
    lo10 = min(range(n - 10, n), key=lambda i: cl[i])
    print(f"lowest close last 10 sessions {cl[lo10]} on {bars[lo10]['d']}; last close is the lowest close since: ", end="")
    j = next((i for i in range(n - 2, -1, -1) if cl[i] <= last["c"]), None)
    print(bars[j]["d"] if j is not None else "start of file (window low)")
    jl = next((i for i in range(n - 2, -1, -1) if bars[i]["l"] <= last["l"]), None)
    print(f"last low {last['l']} is the lowest low since: {bars[jl]['d'] if jl is not None else 'start of file'}")
    # pivots daily (k=5) last 160 sessions
    ph, pl = pivots(bars, 5)
    print("daily pivot lows (k5, last 160):", [(str(bars[i]['d']), bars[i]['l'], round(cl[i], 2), round(r[i], 1) if r[i] else None, round(ml[i], 3) if ml[i] else None) for i in pl if i > n - 160])
    print("daily pivot highs (k5, last 160):", [(str(bars[i]['d']), bars[i]['h'], round(cl[i], 2)) for i in ph if i > n - 160])
    # RSI / MACD at the closing lows of last 60 sessions (lowest close, and lowest close in prior 20-60)
    a = min(range(n - 20, n), key=lambda i: cl[i])
    b = min(range(n - 60, n - 20), key=lambda i: cl[i])
    print(f"divergence check: lowest close last 20 {bars[a]['d']} {cl[a]} RSI {r[a]:.1f} MACD {ml[a]:.3f} hist {mh[a]:.3f}")
    print(f"                  lowest close 20-60 ago {bars[b]['d']} {cl[b]} RSI {r[b]:.1f} MACD {ml[b]:.3f} hist {mh[b]:.3f}")
    rmin = min(range(n - 60, n), key=lambda i: r[i])
    print(f"lowest RSI last 60 {r[rmin]:.1f} on {bars[rmin]['d']} (close {cl[rmin]})")
    mmin = min(range(n - 60, n), key=lambda i: ml[i])
    print(f"lowest MACD last 60 {ml[mmin]:.3f} on {bars[mmin]['d']} (close {cl[mmin]})")
    # volume
    up = [bars[i]["v"] for i in range(n - 20, n) if cl[i] > cl[i - 1]]
    dn = [bars[i]["v"] for i in range(n - 20, n) if cl[i] < cl[i - 1]]
    v20 = sum(b_["v"] for b_ in bars[-20:]) / 20
    v50 = sum(b_["v"] for b_ in bars[-50:]) / 50
    print(f"last 20: up days {len(up)} avg vol {sum(up) / max(len(up), 1):.0f}; down days {len(dn)} avg vol {sum(dn) / max(len(dn), 1):.0f}; v20/v50 {v20 / v50:.2f}")
    # relative strength
    sc = {b_["d"]: b_["c"] for b_ in spy}
    qc = {b_["d"]: b_["c"] for b_ in qqq}
    for lab, ref in (("SPY", sc), ("QQQ", qc)):
        ratio = [b_["c"] / ref[b_["d"]] for b_ in bars]
        rs50 = sma(ratio, 50)
        parts = []
        for k in (21, 63, 126, 252):
            parts.append(f"{k}d stock {pct(cl[-1], cl[-1 - k]):+.2f}% {lab} {pct(ref[bars[-1]['d']], ref[bars[-1 - k]['d']]):+.2f}% ratio {pct(ratio[-1], ratio[-1 - k]):+.2f}%")
        rmin_i = min(range(n - 252, n), key=lambda i: ratio[i])
        print(f"RS v {lab}: " + " | ".join(parts))
        print(f"   ratio vs its SMA50 {pct(ratio[-1], rs50[-1]):+.2f}%; 52w ratio low on {bars[rmin_i]['d']} (last is {'AT' if rmin_i == n - 1 else 'not at'} the low; {pct(ratio[-1], ratio[rmin_i]):+.2f}% above)")
    # weekly
    W = weekly(bars)
    partial = W[-1]["n"] < 5 and W[-1]["d"] == last["d"]
    wc = [w["c"] for w in W]
    w40 = sma(wc, 40)
    wr = rsi_wilder(wc)
    wml, wms, wmh = macd(wc)
    wat = atr_wilder(W)
    print(f"weeks {len(W)}; last week {W[-1]['start']}..{W[-1]['d']} n={W[-1]['n']} partial={partial}")
    k = -2 if partial else -1  # last completed week
    print(f"last completed week ending {W[k]['d']} close {W[k]['c']} H {W[k]['h']} L {W[k]['l']}")
    print(f"40wk SMA (completed) {w40[k]:.2f} price(last close) {pct(last['c'], w40[k]):+.2f}%  slope4 {pct(w40[k], w40[k - 4]):+.2f}%")
    print(f"weekly RSI {wr[k]:.1f}; weekly MACD {wml[k]:.3f} sig {wms[k]:.3f} hist {wmh[k]:.3f} (prev {wmh[k - 1]:.3f}, {wmh[k - 2]:.3f})")
    print(f"weekly ATR14 {wat[k]:.2f} ({wat[k] / last['c'] * 100:.2f}% of last close)")
    print("last 16 weeks (end, H, L, C):")
    for w in W[-16:]:
        print(f"   {w['d']} H {w['h']:.2f} L {w['l']:.2f} C {w['c']:.2f} n={w['n']}")
    # weekly pivots (k=2) over the whole file
    wph, wpl = pivots(W, 2)
    print("weekly pivot highs (k2):", [(str(W[i]['d']), round(W[i]['h'], 2)) for i in wph][-8:])
    print("weekly pivot lows (k2):", [(str(W[i]['d']), round(W[i]['l'], 2), round(W[i]['c'], 2)) for i in wpl][-10:])
    # worst weekly close-to-close falls, worst 1-day
    wch = sorted(((pct(W[i]["c"], W[i - 1]["c"]), W[i]["d"]) for i in range(1, len(W) + (0 if not partial else -1))))[:3]
    d1 = sorted((pct(cl[i], cl[i - 1]), bars[i]["d"]) for i in range(1, n))[:3]
    print("worst weekly closes:", [(round(x, 2), str(d)) for x, d in wch])
    print("worst daily closes:", [(round(x, 2), str(d)) for x, d in d1])
    # Fibonacci of the decline from 52w closing high? use intraday high -> 52w low
    H, L = bars[hi52]["h"], bars[lo52]["l"]
    print("fib retracements of decline", H, "->", L, {f: round(L + (H - L) * f, 2) for f in (0.236, 0.382, 0.5, 0.618)})
    # closes in historical price zones below current price (support from older bars)
    below = sorted({round(b_["c"], 2) for b_ in bars if b_["c"] < last["c"]}, reverse=True)[:5]
    print("nearest closes below last close in file:", below)
    # where did price last trade at this level? (most recent bar with low <= last close before the current decline)
    jj = next((i for i in range(n - 1, -1, -1) if bars[i]["h"] < last["c"] * 0.995), None)
    if jj is not None:
        print(f"last session entirely below {last['c'] * 0.995:.2f}: {bars[jj]['d']} H {bars[jj]['h']} L {bars[jj]['l']} C {cl[jj]}")
    return dict(W=W, partial=partial, bars=bars)


def zone(bars, lo, hi):
    """Sessions whose close lies in [lo, hi]."""
    return [(str(b["d"]), b["c"]) for b in bars if lo <= b["c"] <= hi]


def main():
    data = {t: load(t) for t in TICKERS}
    ds = {t: integrity(t, data[t]) for t in TICKERS}
    same = all(ds[t] == ds["SPY"] for t in TICKERS)
    print("dates aligned across tickers:", same)
    out = {}
    for t in ("GOOGL", "NVDA", "QQQ"):
        out[t] = report(t, data[t], data["SPY"], data["QQQ"])
    # extra: older closing zones near candidate levels, printed for the report
    print("\nGOOGL closes 230-262 (older shelf):", zone(data["GOOGL"], 230, 262)[-12:])
    print("NVDA closes 105-119 (older shelf):", zone(data["NVDA"], 105, 119)[-12:])
    print("QQQ closes 590-626 last 260 sessions:", [z for z in zone(data["QQQ"][-260:], 590, 626)][-15:])
    stops(data)


# Weekly-close stop levels (老詹's judgement; basis in the report). Arithmetic only.
STOPS = {"GOOGL": 249.00, "NVDA": 108.00, "QQQ": 589.00}
QQQ_VALUE_USD = 4640.0  # Owner estimate, config/portfolio.yaml (16 Dec, not broker-verified)


def stops(data):
    print("\n==================== WEEKLY-CLOSE STOPS ====================")
    for t, lvl in STOPS.items():
        bars = data[t]
        last = bars[-1]["c"]
        W = weekly(bars)
        wat = atr_wilder(W)
        k = -2  # last completed week (week of 14 Dec is partial)
        worst = min(pct(W[i]["c"], W[i - 1]["c"]) for i in range(1, len(W) - 1))
        gap_close = lvl * (1 + worst / 100)
        print(f"{t}: stop weekly close < {lvl:.2f} | last close {last} ({bars[-1]['d']}) | distance {pct(lvl, last):+.2f}% "
              f"| per-share risk {last - lvl:.2f} | from last completed weekly close {W[k]['c']:.2f}: {pct(lvl, W[k]['c']):+.2f}% "
              f"| weekly ATR14 {wat[k]:.2f} -> {(last - lvl) / wat[k]:.2f} weekly ATRs")
        print(f"   worst weekly close-to-close in file {worst:.2f}%; a trigger week that size from a prior close at the level "
              f"closes at {gap_close:.2f} ({pct(gap_close, last):+.2f}% from last close; per-share {last - gap_close:.2f})")
        if t == "QQQ":
            print(f"   on US${QQQ_VALUE_USD:,.0f} valued at {last}: loss at the level US${QQQ_VALUE_USD * (1 - lvl / last):,.2f}; "
                  f"illustrative worst-week case US${QQQ_VALUE_USD * (1 - gap_close / last):,.2f}")
    # QQQ rally retracements (Mar-Oct 2026 low -> high)
    q = data["QQQ"][-252:]
    H = max(b["h"] for b in q)
    L = min(b["l"] for b in q)
    print("QQQ rally retracements", {f: round(H - (H - L) * f, 2) for f in (0.382, 0.5, 0.618, 0.786)})


if __name__ == "__main__":
    main()
