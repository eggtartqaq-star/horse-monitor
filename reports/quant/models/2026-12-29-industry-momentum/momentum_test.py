# -*- coding: utf-8 -*-
"""
Industry momentum on nine US sector funds. Research only.
Rules, comparisons and pass marks: reports/quant/2026-12-29-industry-momentum-prereg.md (fixed before the run).

  python3 momentum_test.py --selftest                      made-up data only
  python3 momentum_test.py --data FILE --out DIR           made-up file, to compare with Tom's version
  python3 momentum_test.py                                 the one registered run, writes results/

Input: data/raw_monthly.csv (symbol,month,open,high,low,close,volume). It places no order, sends nothing and
calls no broker.
"""
import argparse
import hashlib
import json
import math
import os
import re
import sys

import numpy as np
import pandas as pd

HERE = os.path.dirname(os.path.abspath(__file__))
POOL = ["XLB", "XLE", "XLF", "XLI", "XLK", "XLP", "XLU", "XLV", "XLY"]
COST, COST_HIGH, INVESTED = 10.8e-4, 20e-4, 0.90      # IM-6
LAST = pd.Period("2026-11", "M")
SPLIT = pd.Period("2013-06", "M")
LOOKBACKS = {"3": (3, 0), "6": (6, 0), "9": (9, 0), "12": (12, 0), "12-1": (12, 1)}
FORBIDDEN = ("place_order", "modify_order", "cancel_order", "unlock_trade", "place_stock_instruction",
             "send_message", "requests.post", "urlopen")


def self_audit():
    src = re.sub(r"FORBIDDEN = \(.*?\)\n", "", open(os.path.abspath(__file__), encoding="utf-8").read(), flags=re.S)
    hit = [w for w in FORBIDDEN if w in src]
    if hit:
        sys.exit(f"STOP: forbidden call in own source: {hit}")


# ---------- data ----------
def load(path):
    raw = pd.read_csv(path)
    raw["month"] = pd.PeriodIndex(raw["month"], freq="M")
    raw = raw[raw["month"] <= LAST]
    for sym in POOL + ["SPY", "QQQ", "BIL"]:
        m = pd.PeriodIndex(raw.loc[raw["symbol"] == sym, "month"].sort_values())
        gap = pd.period_range(m[0], m[-1], freq="M").difference(m)
        if len(gap) or m.has_duplicates or m[-1] != LAST:
            sys.exit(f"STOP: {sym} has missing or repeated months: {list(gap)}")
    return (raw.pivot(index="month", columns="symbol", values="open"),
            raw.pivot(index="month", columns="symbol", values="close"))


def repair_bil(close):
    """A BIL month more than 0.15 points below the median of the 7 months centred on it becomes that median."""
    r = close.pct_change().dropna()
    med = r.rolling(7, center=True, min_periods=4).median()
    bad = r < med - 0.0015
    return r.where(~bad, med), [str(x) for x in r.index[bad]]


# ---------- signals: every weight set at month t uses closes up to and including t ----------
def score(close, t, look, skip):
    i = close.index.get_loc(t)
    return close[POOL].iloc[i - skip] / close[POOL].iloc[i - look] - 1


def top(close, t, look, skip, k):
    s = score(close, t, look, skip)
    pick = sorted(POOL, key=lambda x: (-s[x], x))[:k]
    return {x: INVESTED / k for x in pick}


def gate_open(close, t):
    s = close["SPY"].loc[:t].iloc[-10:]
    return len(s) == 10 and s.iloc[-1] >= s.mean()


def rules():
    m1 = lambda c, t: top(c, t, 12, 1, 3)
    nine = lambda c, t: {x: INVESTED / 9 for x in POOL}
    r = {"M1": m1, "M2": lambda c, t: m1(c, t) if gate_open(c, t) else {},
         "C": nine, "C+gate": lambda c, t: nine(c, t) if gate_open(c, t) else {},
         "SPY90": lambda c, t: {"SPY": INVESTED}, "QQQ100": lambda c, t: {"QQQ": 1.0}}
    grid = {f"top{k} / {lb}m": (lambda c, t, a=a, b=b, k=k: top(c, t, a, b, k))
            for lb, (a, b) in LOOKBACKS.items() for k in (1, 2, 3, 4)}
    return r, grid


# ---------- simulation ----------
def simulate(o, c, cash_r, rule, months, cost=COST):
    """Signal at the previous month-end close, trade at this month's open, value at this month's close (IM-5)."""
    units, cash, eq0, out, traded, held, contrib = {}, 1.0, 1.0, [], [], [], []
    for m in months:
        w = rule(c, m - 1)
        v = cash + sum(u * o.at[m, s] for s, u in units.items())
        want = {s: v * x / o.at[m, s] for s, x in w.items()}
        gross = sum(abs(want.get(s, 0) - units.get(s, 0)) * o.at[m, s] for s in set(want) | set(units))
        cash = v - sum(u * o.at[m, s] for s, u in want.items()) - gross * cost
        interest = cash * cash_r.get(m, 0.0)
        cash += interest
        part = {s: u * (o.at[m, s] - c.at[m - 1, s]) for s, u in units.items()}
        for s, u in want.items():
            part[s] = part.get(s, 0.0) + u * (c.at[m, s] - o.at[m, s])
        part.update({"cash": interest, "cost": -gross * cost})
        units = want
        eq1 = cash + sum(u * c.at[m, s] for s, u in units.items())
        contrib.append({k: x / eq0 for k, x in part.items()})
        eq0 = eq1
        out.append(eq1)
        traded.append(gross / v)
        held.append(sorted(w))
    ix = pd.PeriodIndex(months)
    return (pd.Series(out, index=ix), pd.Series(traded, index=ix), pd.Series(held, index=ix),
            pd.DataFrame(contrib, index=ix).fillna(0.0))


# ---------- measures ----------
def rets(e):
    return e / e.shift(1).fillna(1.0) - 1


def cagr(e, a=None, b=None):
    r = rets(e).loc[a:b]
    return (1 + r).prod() ** (12 / len(r)) - 1


def drawdown(e):
    """Worst drop on month-end closes, starting value included, and months from peak back to peak."""
    x = pd.concat([pd.Series([1.0], index=[e.index[0] - 1]), e])
    dd = x / x.cummax() - 1
    longest = run = 0
    for v in dd:
        run = run + 1 if v < 0 else 0
        longest = max(longest, run)
    low = dd.idxmin()
    after = dd.loc[low:]
    back = after[after >= 0]
    return dd.min(), str(low), (str(back.index[0]) if len(back) else "not yet"), longest


def t_tail(t, df):
    """One-sided P(T > t) for Student's t, by the continued fraction of the incomplete beta function."""
    x, a, b = df / (df + t * t), df / 2, 0.5
    if t == 0:
        return 0.5

    def frac(a, b, x):
        c, d = 1.0, 1 - (a + b) * x / (a + 1)
        d = 1 / d
        h = d
        for m in range(1, 1000):
            for k in (m * (b - m) * x / ((a + 2 * m - 1) * (a + 2 * m)),
                      -(a + m) * (a + b + m) * x / ((a + 2 * m) * (a + 2 * m + 1))):
                d, c = 1 / (1 + k * d), 1 + k / c
                h *= d * c
            if abs(d * c - 1) < 1e-14:
                break
        return h
    front = math.exp(math.lgamma(a + b) - math.lgamma(a) - math.lgamma(b) + a * math.log(x) + b * math.log1p(-x))
    ib = front * frac(a, b, x) / a if x < (a + 1) / (a + b + 2) else 1 - front * frac(b, a, 1 - x) / b
    return ib / 2 if t > 0 else 1 - ib / 2


def nw(x, lags=3):
    """IM-9: mean, Newey-West standard error (Bartlett, divided by N), t, one-sided p from Student's t (N-1)."""
    x = np.asarray(x, float)
    n, u = len(x), x - x.mean()
    v = u @ u / n + 2 * sum((1 - k / (lags + 1)) * (u[k:] @ u[:-k]) / n for k in range(1, lags + 1))
    se = math.sqrt(v / n)
    return x.mean(), se, x.mean() / se, t_tail(x.mean() / se, n - 1)


def t_crit(df, p=0.025):
    lo, hi = 0.0, 50.0
    for _ in range(80):
        mid = (lo + hi) / 2
        lo, hi = (mid, hi) if t_tail(mid, df) > p else (lo, mid)
    return lo


def leaks(close, rule, months):
    """Weights from data cut off at the signal month must equal weights from the full data."""
    return [str(m - 1) for m in months if rule(close, m - 1) != rule(close.loc[:m - 1], m - 1)]


# ---------- self-test on made-up data ----------
def selftest():
    idx = pd.period_range("2000-01", periods=120, freq="M")
    rng = np.random.default_rng(1)
    names = POOL + ["SPY", "QQQ"]
    r = pd.DataFrame(rng.normal(0.005, 0.04, (120, len(names))), index=idx, columns=names)
    r["XLU"] = 0.03                                    # known winner
    c = (1 + r).cumprod() * 100
    o = c.shift(1).fillna(100.0)
    zero = pd.Series(0.0, index=idx)
    months = idx[13:]
    base, grid = rules()
    checks = {}
    checks["known winner always held"] = all("XLU" in base["M1"](c, m - 1) for m in months)
    e, tr, _, _ = simulate(o, c, zero, grid["top1 / 12m"], months, cost=0)
    checks["one fund, no cost: hand formula"] = abs(e.iloc[-1] - (1 + 0.9 * 0.03) ** len(months)) < 1e-9
    e, tr, _, _ = simulate(o, c, zero, lambda *_: {"SPY": 1.0}, months, cost=0)
    checks["100% in one fund, no cost = buy and hold"] = (abs(e.iloc[-1] - c["SPY"].iloc[-1] / o["SPY"].loc[months[0]]) < 1e-9
                                                          and tr.iloc[1:].abs().max() < 1e-12)
    e1, _, _, _ = simulate(o, c, zero, base["C"], months)
    e2, _, _, _ = simulate(o, c, zero, lambda cc, t: top(cc, t, 12, 1, 9), months)
    checks["top 9 of 9 = comparison portfolio"] = (e1 - e2).abs().max() < 1e-12
    e, _, _, _ = simulate(o, c, zero, lambda *_: {}, months)
    checks["all cash at 0% stays at 1"] = abs(e.iloc[-1] - 1) < 1e-12
    e, _, _, _ = simulate(o, c, zero, lambda *_: {"SPY": 0.9}, months[:1])
    checks["first-month cost = 0.9 x 10.8 bp"] = abs(e.iloc[0] - (1 + 0.9 * r["SPY"].loc[months[0]] - 0.9 * COST)) < 1e-12
    checks["no look-ahead in any rule"] = not any(leaks(c, f, months) for f in {**base, **grid}.values())
    cheat = lambda cc, t: {"XLB": 0.9} if cc["XLB"].iloc[-1] > 0 and len(cc) > cc.index.get_loc(t) + 1 else {}
    checks["leak detector catches a cheat"] = len(leaks(c, cheat, months)) > 0
    e, _, _, part = simulate(o, c, pd.Series(0.002, index=idx), base["M1"], months)
    checks["contributions add up to the return"] = (part.sum(axis=1) - rets(e)).abs().max() < 1e-12
    checks["Student's t: 1.967 and 1.650 at 322"] = (abs(t_tail(1.967, 322) - 0.025) < 5e-5 and abs(t_tail(1.650, 322) - 0.05) < 1e-4
                                                    and abs(t_crit(10) - 2.228) < 1e-3)
    dd = drawdown(pd.Series([1.1, 0.55, 0.8, 1.2], index=idx[:4]))
    checks["drawdown by hand (-50%, 2 months)"] = abs(dd[0] + 0.5) < 1e-12 and dd[3] == 2
    b = pd.Series(100 * np.cumprod([1.004] * 6 + [1.001] + [1.004] * 6), index=idx[:13])
    fixed, bad = repair_bil(b)
    checks["BIL repair finds the one bad month"] = bad == [str(idx[6])] and abs(fixed.loc[idx[6]] - 0.004) < 1e-9
    for k, v in checks.items():
        print("PASS" if v else "FAIL", k)
    if not all(checks.values()):
        sys.exit(1)


# ---------- the registered run ----------
def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--selftest", action="store_true")
    ap.add_argument("--data", default=os.path.join(HERE, "data", "raw_monthly.csv"))
    ap.add_argument("--out", default=os.path.join(HERE, "results"))
    a = ap.parse_args()
    self_audit()
    if a.selftest:
        return selftest()
    out = a.out
    if os.path.exists(os.path.join(out, "verdict.json")):
        sys.exit("STOP: a run has already been made in this folder")
    sha = hashlib.sha256(open(a.data, "rb").read()).hexdigest()
    print("input", a.data, "sha256", sha)
    o, c = load(a.data)
    cash_r, fixed = repair_bil(c["BIL"].dropna())
    first = c[POOL + ["SPY"]].dropna().index[0] + 12       # month 0 = first close that all ten have
    months = pd.period_range(first + 1, LAST, freq="M")
    print(f"first signal {first}, first trade {months[0]} open, last month {LAST}, {len(months)} months")
    print("BIL months repaired:", fixed or "none")
    base, grid = rules()
    for n, f in {**base, **grid}.items():
        if leaks(c, f, months):
            sys.exit(f"STOP: {n} uses later data")
    print("no look-ahead: weights unchanged when later data is removed, all months, all rules")

    run = {n: simulate(o, c, cash_r, f, months) for n, f in base.items()}
    eq = pd.DataFrame({n: r[0] for n, r in run.items()})
    var = {n: simulate(o, c, cash_r, f, months)[0] for n, f in grid.items()}
    assert (var["top3 / 12-1m"] - eq["M1"]).abs().max() < 1e-12
    high = {n: simulate(o, c, cash_r, base[n], months, cost=COST_HIGH)[0] for n in ("M1", "M2", "C", "C+gate")}

    tab = {}
    for n in eq:
        d = drawdown(eq[n])
        r = rets(eq[n])
        tab[n] = {"worst_drop": d[0], "low": d[1], "back_to_peak": d[2], "longest_under_water_months": d[3],
                  "worst_month": r.min(), "worst_month_date": str(r.idxmin()), "cagr": cagr(eq[n]),
                  "cagr_to_2013-06": cagr(eq[n], None, SPLIT), "cagr_from_2013-07": cagr(eq[n], SPLIT + 1),
                  "end_of_$1000": 1000 * eq[n].iloc[-1], "traded_per_year": run[n][1].mean() * 12,
                  "cost_per_year": run[n][1].mean() * 12 * COST, "corr_QQQ": r.corr(rets(eq["QQQ100"]))}
    tab = pd.DataFrame(tab).T
    grid_x = {n: cagr(e) - cagr(eq["C"]) for n, e in var.items()}

    verdict, ps = {}, {}
    for n in ("M1", "M2"):
        x = rets(eq[n]) - rets(eq["C"])
        mean, se, t, p = nw(x)
        ps[n], q = p, t_crit(len(x) - 1)
        verdict[n] = {"t": t, "p": p, "mean_excess_yr": 12 * mean, "range95_yr": [12 * (mean - q * se), 12 * (mean + q * se)],
                      "tracking_error_yr": x.std(ddof=1) * math.sqrt(12)}
    order = sorted(ps, key=ps.get)
    p2 = {order[0]: ps[order[0]] <= 0.025}
    p2[order[1]] = p2[order[0]] and ps[order[1]] <= 0.05
    n_ahead = sum(v > 0 for v in grid_x.values())
    ahead = lambda n, b: all(tab.at[n, k] > tab.at[b, k] for k in ("cagr", "cagr_to_2013-06", "cagr_from_2013-07"))
    ahead20 = lambda n, b: cagr(high[n]) > cagr(high[b])
    for n in ("M1", "M2"):
        g = lambda k: tab.at[n, k] - tab.at["C", k]
        rivals = ["C"] if n == "M1" else ["C", "C+gate"]                       # IM-7
        marks = {"P1": all(ahead(n, b) for b in rivals), "P2": p2[n], "P3": n_ahead >= 14,
                 "P4": g("worst_drop") >= -0.05, "P5": all(ahead20(n, b) for b in rivals)}
        exists = all(marks.values())
        w1 = tab.at[n, "cagr"] > tab.at["SPY90", "cagr"] and tab.at[n, "worst_drop"] >= tab.at["SPY90", "worst_drop"]
        verdict[n].update({"marks": {k: bool(v) for k, v in marks.items()}, "momentum_exists": bool(exists),
                           "W1": bool(w1), "worth_doing": bool(exists and w1),
                           "excess_vs_C": g("cagr"), "excess_vs_C_at_20bp": cagr(high[n]) - cagr(high["C"]),
                           "excess_vs_gated_C": tab.at[n, "cagr"] - tab.at["C+gate", "cagr"],
                           "excess_vs_SPY90": tab.at[n, "cagr"] - tab.at["SPY90", "cagr"]})
    info = {"months": len(months), "first_trade": str(months[0]), "variants_ahead_of_20": n_ahead,
            "XLK_held_share": float(np.mean(["XLK" in h for h in run["M1"][2]])),
            "M2_all_cash_share": float(np.mean([len(h) == 0 for h in run["M2"][2]])),
            "M1_held_in_last_month": run["M1"][2].iloc[-1], "BIL_repaired": fixed, "sha256": sha}
    diff = (run["M1"][3] - run["C"][3].reindex(columns=run["M1"][3].columns, fill_value=0.0)).mean() * 12
    info["M1_excess_by_fund_yr"] = diff.sort_values(ascending=False).to_dict()     # IM-12, sums to mean_excess_yr
    b0 = cash_r.index[0]
    bil = (1 + cash_r.loc[months[months >= b0]]).cumprod()
    info["since_BIL"] = {"from": str(bil.index[0]), "BIL": cagr(bil),
                         **{n: cagr(eq[n], bil.index[0]) for n in eq}}
    year = rets(eq).groupby(eq.index.year).apply(lambda r: (1 + r).prod() - 1)

    os.makedirs(out, exist_ok=True)
    eq.to_csv(os.path.join(out, "equity.csv"), index_label="month")
    tab.to_csv(os.path.join(out, "table.csv"))
    pd.Series(grid_x, name="excess_cagr_vs_C").to_csv(os.path.join(out, "variants.csv"), index_label="variant")
    year.to_csv(os.path.join(out, "yearly.csv"), index_label="year")
    pd.Series({str(m): " ".join(h) for m, h in run["M1"][2].items()}, name="held").to_csv(
        os.path.join(out, "m1_holdings.csv"), index_label="month")
    json.dump({"verdict": verdict, "info": info}, open(os.path.join(out, "verdict.json"), "w"), indent=1, default=float)
    pd.set_option("display.width", 200)
    print(tab.T.to_string())
    print(pd.Series(grid_x).round(4).to_string())
    print(json.dumps({"verdict": verdict, "info": info}, indent=1, default=float))


if __name__ == "__main__":
    main()
