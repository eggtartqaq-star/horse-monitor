"""Turn the saved Webull reply into data/raw_monthly.csv, unchanged, and print data checks only (no returns)."""
import csv, hashlib, json, os, sys
import pandas as pd
HERE = os.path.dirname(os.path.abspath(__file__))
src, out = sys.argv[1], os.path.join(HERE, "data", "raw_monthly.csv")
reply = json.load(open(src))["result"]
with open(out, "w", newline="") as f:
    w = csv.writer(f, lineterminator="\n")
    w.writerow("symbol,month,open,high,low,close,volume".split(","))
    for s in sorted(reply, key=lambda r: r["symbol"]):
        for b in sorted(s["result"], key=lambda b: b["time"]):
            m = pd.Timestamp(b["time"]).tz_convert("America/New_York").strftime("%Y-%m")
            w.writerow([s["symbol"], m, b["open"], b["high"], b["low"], b["close"], b["volume"]])
print("sha256", hashlib.sha256(open(out, "rb").read()).hexdigest())
d = pd.read_csv(out)
for s, g in d.groupby("symbol"):
    m = pd.PeriodIndex(g["month"], freq="M")
    gap = pd.period_range(m[0], m[-1], freq="M").difference(m)
    odd = ((g[["open", "close"]].max(axis=1) > g["high"] + 1e-6) | (g[["open", "close"]].min(axis=1) < g["low"] - 1e-6)
           | (g[["open", "high", "low", "close"]] <= 0).any(axis=1)).sum()
    print(f"{s}: {len(g)} months, {m[0]} to {m[-1]}, missing {list(map(str, gap)) or 'none'}, repeated {m.duplicated().sum()}, bad bars {odd}")
print("\nmonthly fund moves above 15% (IM-2), and open-to-previous-close steps above 8%:")
for s, g in d[~d.symbol.isin(["SPY", "QQQ", "BIL"])].groupby("symbol"):
    g = g.set_index("month")
    r, step = g["close"].pct_change(), g["open"] / g["close"].shift(1) - 1
    print(" ", s, "moves:", [f"{k} {v:+.0%}" for k, v in r[r.abs() > .15].items()], "steps:", [f"{k} {v:+.0%}" for k, v in step[step.abs() > .08].items()])

print("\nXLF September 2016 (Math King, addendum 1): high-to-low range must be under 10%")
x = d[(d.symbol == "XLF") & (d.month == "2016-09")].iloc[0]
rng = x.high / x.low - 1
print(f"  range {rng:.1%}:", "PASS" if rng < 0.10 else "STOP")

if len(sys.argv) > 2:                      # weekly replies: is any large monthly move really one missed split or payout?
    wk = {}
    for f in sys.argv[2:]:
        for s in json.load(open(f))["result"]:
            for b in s["result"]:
                wk[(s["symbol"], pd.Timestamp(b["time"]).tz_convert("America/New_York").date())] = (float(b["open"]), float(b["close"]))
    w = pd.DataFrame(wk, index=["open", "close"]).T.sort_index()
    w.index.names = ["symbol", "week"]
    print("\nlarge monthly moves against weekly bars: biggest step from one week's close to the next week's open")
    worst, n = 0.0, 0
    for s, g in d[~d.symbol.isin(["SPY", "QQQ", "BIL"])].groupby("symbol"):
        g = g.set_index("month")
        r = g["close"].pct_change()
        ws = w.loc[s]
        gap = ws["open"] / ws["close"].shift(1) - 1
        gap.index = pd.to_datetime(gap.index)
        for k, v in r[r.abs() > .15].items():
            p = pd.Period(k, "M")
            near = gap[(gap.index >= p.start_time) & (gap.index <= p.end_time + pd.Timedelta(days=6))]
            n += 1
            if len(near) < 4:
                print(f"  {s} {k}: only {len(near)} weekly bars")
                continue
            m = near[near.abs().idxmax()]
            worst = max(worst, abs(m))
            if abs(m) > .06:
                print(f"  {s} {k}: month {v:+.1%}, step {m:+.1%} in the week ending {near.abs().idxmax().date()}")
        a = gap[gap.abs() > .10]
        if len(a):
            print(f"  {s}: weekly steps above 10% anywhere: {[(str(i.date()), round(z, 3)) for i, z in a.items()]}")
    print(f"  {n} large moves checked; biggest step {worst:.1%}")
