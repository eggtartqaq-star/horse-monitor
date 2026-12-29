# -*- coding: utf-8 -*-
"""
Tom's separate calculation of the 20-year saving plan (QQQ and cash). Written from the CEO's rules
of 2026-12-29, before opening plan_model.py. Research only: no network, no broker, no order.

usage: python3 tom_check_plan.py            (writes results/tom_plan.json next to this file)

Readings taken where the rules leave room:
  - A window's "first month" is the month whose return comes first (the start money goes in at the
    close of the month before).
  - Yearly rates become monthly as (1+r)^(1/12)-1. Money-weighted return is annualised the same way.
  - BIL's return is Webull's close-to-close figure, as it is in the file ("raw"). Webull misses some
    BIL dividends, so the same numbers with the firm's IM-4 repair are saved under "bil_repaired".
  - Worst fall: month-end balances, start money and new savings included.
  - Months below money paid in: month-ends 1 to n, below by more than half a cent. Without that
    margin, computer rounding counts months in which cash earned exactly 0%.
  - System: the middle window is the 90/10 mix's own middle window with nothing added.
"""
import hashlib
import json
import pathlib
import sys

import numpy as np
import pandas as pd

HERE = pathlib.Path(__file__).resolve().parent
DATA = HERE.parents[2] / "quant/models/2026-12-29-industry-momentum/data/raw_monthly.csv"
START, FX, LAST = 5063.91, 7.80, "2026-11"
ADDS = (-0.0072, -0.0023, 0.0, 0.02)


def grow(returns, add, start=START):
    """Month-end balances, element 0 = start. Return on the old balance first, then the new money."""
    b = [start]
    for r in returns:
        b.append(b[-1] * (1.0 + r) + add)
    return np.array(b)


def money_weighted(final, n, add, start=START):
    """Yearly rate at which start and savings grow to `final` (bisection on the monthly rate)."""
    def fv(i):
        k = (1.0 + i) ** n
        return start * k + add * (n if abs(i) < 1e-14 else (k - 1.0) / i)
    lo, hi = -0.5, 0.5
    for _ in range(200):
        mid = (lo + hi) / 2.0
        lo, hi = (mid, hi) if fv(mid) < final else (lo, mid)
    return (1.0 + (lo + hi) / 2.0) ** 12 - 1.0


def describe(returns, add, months):
    n = len(returns)
    b = grow(returns, add)
    paid = START + add * np.arange(n + 1)
    return {"first_month": months[0], "last_month": months[-1], "final": float(b[-1]),
            "money_weighted": money_weighted(b[-1], n, add),
            "worst_fall": float((b / np.maximum.accumulate(b) - 1.0).min()),
            "months_below_paid": int((b[1:] < paid[1:] - 0.005).sum())}


def windows(series, add, n, months):
    """All n-month windows, sorted by final value (earlier window first on a tie)."""
    w = [(grow(series[i:i + n], add)[-1], i) for i in range(len(series) - n + 1)]
    return sorted(w)


def pick(series, add, n, months):
    w = windows(series, add, n, months)
    out = {"windows": len(w)}
    for name, j in (("worst", 0), ("middle", len(w) // 2), ("best", len(w) - 1)):
        i = w[j][1]
        out[name] = describe(series[i:i + n], add, months[i:i + n])
    return out


def main():
    raw = DATA.read_bytes()
    sha = hashlib.sha256(raw).hexdigest()
    if not (sha.startswith("210254ed") and sha.endswith("81869")):
        sys.exit(f"wrong input file: {sha}")
    d = pd.read_csv(DATA, dtype={"month": str}, float_precision="round_trip")
    px = d[d.month <= LAST].pivot(index="month", columns="symbol", values="close").sort_index()
    q = px["QQQ"].dropna()
    full = pd.period_range(q.index[0], LAST, freq="M").astype(str)
    if list(q.index) != list(full):
        sys.exit("QQQ has a missing month")
    qqq = (q / q.shift(1) - 1.0).iloc[1:]
    months = list(qqq.index)
    b0 = px["BIL"].dropna()
    rb = (b0 / b0.shift(1) - 1.0).iloc[1:]
    med = rb.rolling(7, center=True, min_periods=1).median()
    fixed = rb.where(~(med - rb > 0.0015), med)
    cash = {"raw": rb.reindex(months).fillna(0.0).to_numpy(),
            "bil_repaired": fixed.reindex(months).fillna(0.0).to_numpy()}
    qqq = qqq.to_numpy()
    add = 2000.0 / FX
    out = {"sha256": sha, "first_return_month": months[0], "last_return_month": months[-1],
           "monthly_saving_usd": add, "paid_in_240": START + 240 * add, "paid_in_120": START + 120 * add}

    for tag, c in cash.items():
        o = out.setdefault(tag, {})
        o["mixes"] = {f"{w}/{100 - w}": pick(w / 100 * qqq + (100 - w) / 100 * c, add, 240, months)
                      for w in (100, 80, 60, 0)}
        base = 0.9 * qqq + 0.1 * c
        i90 = windows(base, add, 240, months)
        i90 = i90[len(i90) // 2][1]
        i100 = windows(qqq, add, 240, months)
        i100 = i100[len(i100) // 2][1]
        for key, i in (("system_own_middle_window", i90), ("system_window_of_100_0_middle", i100)):
            o[key] = {"first_month": months[i]}
            for a in ADDS:
                r = 0.9 * qqq[i:i + 240] + 0.1 * (c[i:i + 240] + a / 12.0)
                o[key][f"{a:+.4f}"] = float(grow(r, add)[-1])

    def flat(rate, hkd):
        return float(grow([(1.0 + rate) ** (1 / 12) - 1.0] * 240, hkd / FX)[-1])
    out["constant"] = {f"{r:.0%}": flat(r, 2000) for r in (0, .02, .04, .06, .08)}
    out["constant_hkd1000"] = {f"{r:.0%}": flat(r, 1000) for r in (0, .04, .08)}
    out["constant_hkd3000"] = {f"{r:.0%}": flat(r, 3000) for r in (0, .04, .08)}
    out["paid_in_hkd1000_3000"] = [START + 240 * x / FX for x in (1000, 3000)]
    out["system_at_6pct"] = {f"{a:+.4f}": flat(0.06 + 0.1 * a, 2000) for a in (-0.0072, 0.0, 0.02)}

    w10 = windows(qqq, add, 120, months)
    out["ten_year"] = {"windows": len(w10), "worst_final": float(w10[0][0]), "worst_first_month": months[w10[0][1]],
                       "below_paid_in": int(sum(f < out["paid_in_120"] for f, _ in w10))}

    # Context for the warnings (not part of the comparison)
    k = len(qqq) - 240 + 1
    common = qqq[k - 1:240]
    ann = lambda r: float(np.prod(1 + r) ** (12 / len(r)) - 1)
    finals = [grow(qqq[i:i + 240], add)[-1] for i in range(k)]
    g = np.random.default_rng(20261229)
    boot = []
    for _ in range(20000):
        s = g.integers(0, len(qqq), 20)
        boot.append(grow(qqq[(s[:, None] + np.arange(12)).ravel() % len(qqq)], add)[-1])
    out["context"] = {
        "months_of_data": len(qqq), "windows_240": k, "independent_240": len(qqq) / 240,
        "months_in_every_window": [months[k - 1], months[239], len(common)],
        "qqq_yearly_all": ann(qqq), "qqq_yearly_common": ann(common),
        "qqq_yearly_first_120": ann(qqq[:120]), "qqq_yearly_last_212": ann(qqq[120:]),
        "windows_ending_below_paid": int(sum(f < out["paid_in_240"] for f in finals)),
        "middle_final_if_minus_50pct_last": 0.5 * out["raw"]["mixes"]["100/0"]["middle"]["final"],
        "buy_and_hold_worst_fall_month_end": float((np.cumprod(np.r_[1, 1 + qqq])
                                                   / np.maximum.accumulate(np.cumprod(np.r_[1, 1 + qqq])) - 1).min()),
        "resampled_12m_blocks_final_p5_p50_p95": [float(x) for x in np.percentile(boot, (5, 50, 95))],
        "resampled_share_below_paid": float(np.mean(np.array(boot) < out["paid_in_240"])),
        "resampled_share_below_worst_window": float(np.mean(np.array(boot) < min(finals))),
    }
    (HERE / "results").mkdir(exist_ok=True)
    (HERE / "results/tom_plan.json").write_text(json.dumps(out, indent=2) + "\n", encoding="utf-8")
    print(json.dumps(out, indent=1))


if __name__ == "__main__":
    main()
