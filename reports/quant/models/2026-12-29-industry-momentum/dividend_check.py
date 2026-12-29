"""IM-3: our total return against the issuer's, same dates. Prints the gaps only. A 10-year gap above 0.30 points stops the run."""
import os, sys
import pandas as pd
H = os.path.dirname(os.path.abspath(__file__))
d = pd.read_csv(os.path.join(H, "data", "raw_monthly.csv")).set_index(["symbol", "month"])
ref = pd.read_csv(os.path.join(H, "data", "issuer_returns.csv"))
stop = False
for r in ref.itertuples():
    end = d.loc[(r.symbol, "2026-09"), "close"]
    ten = ((end / d.loc[(r.symbol, "2016-09"), "close"]) ** 0.1 - 1) * 100
    # extra, not registered: first bar's open to Sep 2026, against 'since inception' (start dates differ by days)
    yrs = (pd.Timestamp(r.as_of) - pd.Timestamp(r.inception)).days / 365.25
    all_ = ((end / d.loc[(r.symbol, "1998-12"), "open"]) ** (1 / yrs) - 1) * 100
    g, g2 = ten - r.ten_year_nav, all_ - r.since_inception_nav
    stop |= abs(g) > 0.30
    print(f"{r.symbol}: 10-year gap {g:+.2f} points a year | whole-history gap {g2:+.2f} (extra)")
left = sorted(set("XLB XLE XLF XLI XLK XLP XLU XLV XLY".split()) - set(ref.symbol))
print("no issuer figure:", left or "none", "| result:", "STOP" if stop else "PASS")
sys.exit(int(stop))
