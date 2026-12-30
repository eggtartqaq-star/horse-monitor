"""Owner buys QQQ directly: how two saving splits change the book. 30 Dec 2026, CEO.

Assumptions, not forecasts: flat QQQ price at the 22 Dec close, HK$2,000 a month at 7.80, part-shares allowed,
no fees or tax, no withdrawals. Figures are the Owner's statements (config/portfolio.yaml), not broker-verified.
Rule tested in split B: the month's saving is cash while cash < 30% of the book, otherwise 70% QQQ and 30% cash.
"""
import json, math, os
PX, SH, CASH, NVDA, S = 677.99, 7.469, 1000.01, 1.93, 2000 / 7.8
Q0 = round(PX * SH, 2)
FALLS = {"34%": .34, "2000-02 (81.078%)": .81078}

def path(months, split):
    q, c = Q0, CASH
    for _ in range(months):
        if split == "all_qqq": q += S
        elif c / (q + c + NVDA) < .30: c += S
        else: q += .7 * S; c += .3 * S
    t = q + c + NVDA
    return dict(months=months, total=round(t, 2), qqq=round(q / t, 4), cash=round(c / t, 4),
                loss={k: round(q / t * f, 4) for k, f in FALLS.items()})

out = dict(today=path(0, "all_qqq"),
           table_12m={s: path(12, s) for s in ("all_qqq", "cash_first_70_30")},
           others={s: [path(m, s) for m in (4, 5, 6, 15, 16, 24)] for s in ("all_qqq", "cash_first_70_30")},
           first_month_cash_under_10pct_if_all_qqq=next(m for m in range(1, 200) if path(m, "all_qqq")["cash"] < .10
                                                        and CASH / (path(m, "all_qqq")["total"]) < .10),
           savings_per_whole_share=round(PX / S, 2), months_of_70pct_per_share=round(PX / (.7 * S), 2))
assert abs(out["today"]["total"] - 6065.85) < .01
p = os.path.join(os.path.dirname(os.path.abspath(__file__)), "own_buys.json")
json.dump(out, open(p, "w"), indent=1); print(json.dumps(out, indent=1))
