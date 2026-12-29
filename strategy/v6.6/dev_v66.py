# -*- coding: utf-8 -*-
"""
V6.6 development runs (research only; outside the rules fingerprint)
====================================================================
Runs the hypotheses registered in reports/quant/2026-11-28-v66-development-prereg.md on the
2022-fixed S&P 100 list, once, in one batch:

  H5     the wider stock list, live settings (this is also the control)
  H3/H7  H5 with engine 1 only (one simulation, one p-value: A1-1)
  H4     HK-2-slot, 40% settled reserve, at most 3 positions at the open (CRO, 29 Dec 2026)
  H8     H5 with 3 positions at 20% each   -> 20% cap is VETOED for live use (CRO, 24 Nov 2026)

What it does not do: it changes no core file (fingerprint 2b7b62182068 stays), writes no ledger,
sends nothing and places no order. The 20% cap and the third position exist only in memory.

usage:
  python3 dev_v66.py --dry-run [--data data]
      Current 38 names. Checks the plumbing only. Prints figures for the control (already on record)
      and no performance for the others, so that it adds no new look at the seen data.
  python3 dev_v66.py --list data/oef_2022.csv --accession <SEC accession no.> --out results/dev2022
      The verdict batch. Needs the committed list: columns Ticker, Sector.
"""
import argparse
import inspect
import json
import math
import os
import re
import subprocess
import sys
import textwrap

import numpy as np
import pandas as pd

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import config_v66 as CONF         # noqa: E402
import hk_exec_v66 as HK          # noqa: E402
import income_study as IS         # noqa: E402
import lab                        # noqa: E402
import robustness_v66 as RB       # noqa: E402
import rules_v642 as R            # noqa: E402

FINGERPRINT = "2b7b62182068"
COST_BP = 10.8                    # V1-b: US$0 commission, no minimum, 10.8 bp a side
FAMILY = 5                        # Holm family: H3, H4, H5, H7, H8 (addendum 2)
ALPHA = 0.05
HALVES = [("2023H1", "2023-01-01", "2023-06-30"), ("2023H2", "2023-07-01", "2023-12-31"),
          ("2024H1", "2024-01-01", "2024-06-30"), ("2024H2", "2024-07-01", "2024-12-31"),
          ("2025H1", "2025-01-01", "2025-06-30"), ("2025H2", "2025-07-01", "2025-12-31"),
          ("2026H1", "2026-01-01", "2026-06-30")]
T1_START = pd.Timestamp("2024-05-28")      # US stocks settle T+1 from this date, T+2 before
STEP = 0.35                                # a daily move larger than this is listed (amendment 12)
ASSUMED = ("Funding assumptions: sale proceeds are usable at the open on their settlement day; the reserve is topped up "
           "from T-bills straight after a loss.")
NO_EARNINGS = "Trades held over an earnings date: not reported, because no earnings dates are on file."

# Funding patch (CRO addendum 2, item 3): a buy needs settled cash. The pool is the reserve; open positions and
# sales that have not settled yet use it up. A buy the pool cannot cover is skipped and counted.
FUND_PATCHES = [
    ("    busy_until = {}", "    busy_until = {}\n    sold_lots = []                      # (sale date index, cost)"),
    ("        busy_until[p.tk] = d",
     "        busy_until[p.tk] = d\n        sold_lots.append((date_no.get(d, len(dates)), p.entry * p.shares))"),
    ("    open_pos, pending, trades, equity = [], [], [], []",
     "    open_pos, pending, trades, equity = [], [], [], []\n    date_no = {x: i for i, x in enumerate(dates)}"),
    ("                if p is not None:\n                    open_pos.append(p)\n                    if manage(p, row, d):",
     "                if p is not None and FUND:\n"
     "                    used = sum(q.entry * q.shares for q in open_pos)\n"
     "                    used += sum(c for i, c in sold_lots if date_no[d] - i < (1 if dates[i] >= T1_START else 2))\n"
     "                    if used + p.entry * p.shares > reserve_usd + 1e-6 or len(open_pos) >= 3:\n"
     "                        rejects[\"unfunded\"] = rejects.get(\"unfunded\", 0) + 1\n"
     "                        p = None\n"
     "                if p is not None:\n                    open_pos.append(p)\n                    if manage(p, row, d):"),
]
FORBIDDEN = ("place_order", "modify_order", "cancel_order", "unlock_trade", "place_stock_instruction",
             "send_message", "sendMessage", "api.telegram.org", "requests.post", "urlopen", "append_signals")


def self_audit():
    src = open(os.path.abspath(__file__), encoding="utf-8").read()
    body = re.sub(r"FORBIDDEN = \(.*?\)\n", "", src, flags=re.S)
    hit = [w for w in FORBIDDEN if w in body]
    if hit:
        sys.exit(f"STOP: forbidden call in own source: {hit}")
    if CONF.fingerprint() != FINGERPRINT:
        sys.exit(f"STOP: rules fingerprint is {CONF.fingerprint()}, expected {FINGERPRINT}")


def make_sim(hk_slot=False, fund=False):
    """hk_exec_v66.make_simulate(True, True, hk_slot) plus the funding rule. fund=False is identical to HK-2."""
    src = textwrap.dedent(inspect.getsource(lab.simulate))
    for old, new in HK.PATCHES + FUND_PATCHES:
        # hk_exec already rewrites two of these anchors, so replace the first match and require one
        if src.count(old) != 1:
            sys.exit(f"STOP: lab.simulate changed; anchor found {src.count(old)} times: {old.strip()[:60]!r}")
        src = src.replace(old, new)
    ns = dict(vars(lab))
    ns.update(HK_TARGET=True, HK_TIME=True, HK_SLOT=hk_slot, FUND=fund, T1_START=T1_START)
    exec(compile(src, "<simulate_dev>", "exec"), ns)
    return ns["simulate"]


class Universe:
    """Use another ticker list and position cap in memory only; always restore."""
    def __init__(self, tickers=None, cap=None):
        self.new = (tickers or R.TICKERS, cap or R.MAX_POSITION_PCT)

    def __enter__(self):
        self.old = (R.TICKERS, R.MAX_POSITION_PCT)
        R.TICKERS, R.MAX_POSITION_PCT = self.new

    def __exit__(self, *_):
        R.TICKERS, R.MAX_POSITION_PCT = self.old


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


def nw_p(x, lags=3):
    """One-sided p-value for mean > 0: Newey-West (Bartlett) standard error, Student's t with N-1 (A2-1)."""
    x = np.asarray(x, float)
    n, u = len(x), x - x.mean()
    v = u @ u / n + 2 * sum((1 - k / (lags + 1)) * (u[k:] @ u[:-k]) / n for k in range(1, lags + 1))
    t = x.mean() / math.sqrt(v / n)
    return t, t_tail(t, n - 1)


def holm(ps, m):
    """Holm at ALPHA with family size m, which may exceed the number of p-values given."""
    out, ok = {}, True
    for i, (k, p) in enumerate(sorted(ps.items(), key=lambda z: z[1])):
        ok = ok and p <= ALPHA / (m - i)
        out[k] = ok
    return out


def price_steps(data):
    rows = []
    for tk, d in data.items():
        r = d["Close"].pct_change()
        rows += [{"ticker": tk, "date": x.date(), "move%": round(v * 100, 1)} for x, v in r[r.abs() > STEP].items()]
    return pd.DataFrame(rows)


def measure(name, tr, eq, rej, cfg, sig, tb, first, last, sectors, known):
    e = eq["equity"]
    done = tr[tr["reason"] != "數據結束"].copy()
    xs, st, _ = RB.excess_cagr(e, tb, first, last)
    row = {"run": name, "trades": len(done), "excess%/yr": xs, "CAGR%": st["CAGR%"], "maxDD%": st["maxDD%"],
           "worst_month%": st["worst_month%"], "net%/trade": done["net_pct"].mean(), "pnl$": done["pnl_usd"].sum(),
           "return/maxDD": st["CAGR%"] / abs(st["maxDD%"]) if st["maxDD%"] else np.nan, "hash": lab.trade_hash(tr)}
    wins = 0
    for h, a, b in HALVES:
        a, b = pd.Timestamp(a), pd.Timestamp(b)
        x = RB.ret(e, a, b, first) - RB.ret(tb, a, b, first)
        n = int(((tr["entry_date"] >= a) & (tr["entry_date"] <= b)).sum())
        row[h] = round(x, 2)
        wins += bool(x > 0 and n >= 5)
    row["halves_won"] = wins
    t, p = nw_p(IS.monthly_excess(IS.window(e, first, last), IS.window(tb, first, last)))
    row["t"], row["p"] = t, p
    new = done[~done["ticker"].isin(known)]
    row["new_trades"], row["new_pnl$"] = len(new), new["pnl_usd"].sum()
    raw_px = [x.entry * lab.raw_factor(x.ticker, x.entry_date) for x in done.itertuples()]
    row["pnl$_entries_above_128.21"] = done.loc[np.array(raw_px) > 128.21, "pnl_usd"].sum()        # A2-2
    best = done.groupby("ticker")["pnl_usd"].sum().sort_values()
    if len(best):
        e2 = e.copy()
        e2.iloc[-1] -= max(0.0, best.iloc[-1])
        row["best_ticker"], row["excess_ex_best"] = best.index[-1], RB.excess_cagr(e2, tb, first, last)[0]
    # CRO: open risk, nights with three open, same-sector nights, losses beyond 1R, monthly workload
    base = cfg.account_hkd / R.USD_HKD
    stop0 = [lab.build_signal(sig[x.ticker].loc[x.sig_date, "sig"], cfg)["stop"] for x in tr.itertuples()]
    tr = tr.assign(risk=(tr["entry"] - stop0) * tr["shares"])
    beyond = done.assign(risk=tr["risk"])
    row["losses>1.05R"] = int((beyond["pnl_usd"] < -1.05 * beyond["risk"]).sum())
    row["worst_R"] = (beyond["pnl_usd"] / beyond["risk"]).min()
    row["worst_loss%base"] = beyond["pnl_usd"].min() / base * 100
    peak = expo = n3 = n3_open = same = lost = 0
    tb_r = tb.pct_change()
    ctrl_res, own_res = 0.30 * base, cfg.cash_reserve_pct / 100 * base
    for d in e.index:
        at_open = tr[(tr["entry_date"] <= d) & (tr["exit_date"] >= d)]       # before that day's sales
        night = tr[(tr["entry_date"] <= d) & (tr["exit_date"] > d)]          # after them
        n3_open += len(at_open) >= 3
        n3 += len(night) >= 3
        peak = max(peak, at_open["risk"].sum() / base * 100)
        expo = max(expo, (at_open["entry"] * at_open["shares"]).sum() / base * 100)
        cost = (night["entry"] * night["shares"]).sum()
        lost += (max(own_res, cost) - max(ctrl_res, cost)) * tb_r.get(d, 0.0)
        if sectors and len(night) > 1:
            same += night["ticker"].map(sectors).value_counts().iloc[0] >= 2
    by_month = done.groupby(done["exit_date"].dt.to_period("M"))["pnl_usd"].sum()
    moves = set(tr["entry_date"]) | set(done["exit_date"])
    years = (e.index[-1] - e.index[0]).days / 365.25
    row.update({"peak_open_risk%": peak, "peak_exposure%base": expo, "days_3_at_open": n3_open, "nights_3_held": n3,
                "nights_same_sector": same if sectors else None, "names_traded": tr["ticker"].nunique(),
                "breaker_months": int((by_month <= -0.10 * base).sum()), "exits/month": len(done) / (len(e) / 21),
                "days_with_a_trade%": len(moves & set(e.index)) / len(e) * 100,
                "days_with_a_position%": (eq["n_pos"] > 0).mean() * 100,        # DAY stops re-placed on each of these
                "idle_cash_cost_pts/yr": lost / (RB.CAP_HKD / RB.FX) / years * 100,
                "unfunded_skips": rej.get("unfunded", 0)})
    if sectors:
        days = tr.groupby(tr["ticker"].map(sectors))["days"].sum()
        row["sector_position_days%"] = (days / days.sum() * 100).round(1).sort_values(ascending=False).to_dict()
    return row


def verdict(row, control, holm_ok):
    marks = {
        "P1 excess > 0": row["excess%/yr"] > 0,
        "P1 without best ticker": row.get("excess_ex_best", -1) > 0,
        "P2 5 of 7 halves": row["halves_won"] >= 5,
        "P3 new names (>= 30 trades, P&L > 0)": row["new_trades"] >= 30 and row["new_pnl$"] > 0,
        "P4 drawdown >= -10%, month >= -5%": row["maxDD%"] >= -10 and row["worst_month%"] >= -5,
        "P4b vs control": row["maxDD%"] >= control["maxDD%"] - 2.0 and row["worst_month%"] >= control["worst_month%"] - 1.0,
        "P5 Holm": holm_ok,
        "At least 100 trades": row["trades"] >= 100,
    }
    return {k: bool(v) for k, v in marks.items()}


def committed(path):
    q = subprocess.run(["git", "ls-files", "--error-unmatch", path], capture_output=True, cwd=HERE)
    d = subprocess.run(["git", "diff", "--quiet", "HEAD", "--", path], cwd=HERE)
    return q.returncode == 0 and d.returncode == 0


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--data", default=os.path.join(HERE, "data"))
    ap.add_argument("--dry-run", action="store_true")
    ap.add_argument("--list")
    ap.add_argument("--accession")
    ap.add_argument("--out")
    a = ap.parse_args()
    self_audit()
    known = list(R.TICKERS)
    sectors = None
    if a.dry_run:
        tickers = known
    else:
        if not (a.list and a.accession and a.out):
            sys.exit("STOP: the verdict batch needs --list, --accession and --out")
        if not committed(os.path.abspath(a.list)):
            sys.exit("STOP: commit the 2022 list before the run (amendment 12)")
        if os.path.exists(os.path.join(a.out, "verdict.json")):
            sys.exit("STOP: the verdict batch has already been run once")
        lst = pd.read_csv(a.list)
        tickers, sectors = list(lst["Ticker"]), dict(zip(lst["Ticker"], lst["Sector"]))

    lab.BROKERS["v1b"] = lab.Broker("US$0 + 10.8 bp (V1-b)", 0.0, 0.0, COST_BP)
    data = lab.load_csv(a.data, tickers + ["SPY"])
    missing = [t for t in tickers if t not in data]
    print(f"names: {len(tickers)} listed, {len(tickers) - len(missing)} priced; missing: {missing or 'none'}")
    steps = price_steps(data)
    print("price steps over 35% (check each against SPLITS):", "none" if steps.empty else "\n" + steps.to_string(index=False))
    tb, bad = IS.build_tbill(os.path.join(a.data, "BIL.csv"))

    with Universe(tickers):
        sig, bull = lab.precompute(data)
        first, last = bull[bull].index[0], data["SPY"].index[-1]
        print(f"period {first.date()} to {last.date()}; T-bill days repaired: {len(bad)}")
        live = RB.live_cfg(broker="v1b", cash_yield=tb)
        ref = HK.make_simulate(True, True)(sig, live, first, last)[0]
        got = make_sim()(sig, live, first, last)[0]
        if lab.trade_hash(ref) != lab.trade_hash(got):
            sys.exit("STOP: funding switch off should equal HK-2, and does not")
        print("guard: funding switch off = HK-2, same trades")
        # name, settings, position cap %, HK-2-slot, funding rule
        runs = [("H5", live, None, False, False),
                ("H3/H7", RB.replace(live, engines=("E1",)), None, False, False),
                ("H4", RB.replace(live, cash_reserve_pct=40.0), None, True, True),
                ("H8", RB.replace(live, max_positions=3, cash_reserve_pct=70.0), 20.0, False, True)]
        rows, rejects = {}, {}
        for name, cfg, cap, slot, fund in runs:
            with Universe(tickers, cap):
                tr, eq, rej = make_sim(slot, fund)(sig, cfg, first, last)
                rows[name], rejects[name] = measure(name, tr, eq, rej, cfg, sig, tb, first, last, sectors, known), rej
                if not a.dry_run:
                    os.makedirs(a.out, exist_ok=True)
                    tag = name.replace("/", "_")
                    tr.to_csv(os.path.join(a.out, f"trades_{tag}.csv"), index=False)
                    eq.to_csv(os.path.join(a.out, f"equity_{tag}.csv"))
    print(ASSUMED + "\n" + NO_EARNINGS)
    assert R.TICKERS == known and R.MAX_POSITION_PCT == 10.0
    if CONF.fingerprint() != FINGERPRINT:
        sys.exit("STOP: fingerprint changed during the run")

    if a.dry_run:
        c = rows["H5"]
        print("\nDRY RUN on the 38 seen names. Not evidence.")
        print("control:", {k: (round(v, 3) if isinstance(v, float) else v) for k, v in c.items()})
        print("on record (V1-b, HK-2): 128 trades, +0.377% a trade, -0.23%/yr against T-bills. "
              "Later dividends re-adjust old prices, so a fresh download can differ by a few trades.")
        for k in ("H3/H7", "H4", "H8"):
            print(f"{k}: ran, {rows[k]['trades']} trades, hash {rows[k]['hash']}, "
                  f"unfunded skips {rows[k]['unfunded_skips']} (performance withheld)")
        return
    ok = holm({k: v["p"] for k, v in rows.items()}, FAMILY)
    out = {k: {"marks": (m := verdict(v, rows["H5"], ok[k])), "pass": all(m.values())} for k, v in rows.items()}
    if out["H8"]["pass"] and not out["H5"]["pass"] and rows["H8"]["net%/trade"] <= rows["H5"]["net%/trade"]:
        out["H8"].update({"pass": False, "size_effect_not_candidate": True})                       # A2-3
    pd.DataFrame(rows.values()).to_csv(os.path.join(a.out, "runs.csv"), index=False)
    json.dump({"accession": a.accession, "missing": missing, "rejects": rejects,
               "notes": [ASSUMED, NO_EARNINGS], "verdict": out},
              open(os.path.join(a.out, "verdict.json"), "w"), indent=1, default=int)
    print(pd.DataFrame(rows.values()).T.to_string())
    print(json.dumps(out, indent=1))


if __name__ == "__main__":
    main()
