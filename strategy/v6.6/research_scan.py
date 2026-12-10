# -*- coding: utf-8 -*-
"""
Research scan: run the Owner's model (V6.6 = V6.4.2 rules) on a wider list of stocks.

What it is:
  - A research tool, outside the rules fingerprint. It changes no core file (config_v66.CORE_FILES),
    so fingerprint 2b7b62182068 stays the same.
  - It writes no ledger, sends no message and places no order. It refuses to run if any such
    call appears in its own source (the same self-audit as shadow_run.py).

What it does:
  - Output A, real signals: SPY gate as the model has it (SPY close > MA200). Same logic as
    daily_scan_v66.scan for each name: calc_indicators -> signals_v66.evaluate -> on_path ("bt", "scan").
  - Output B, "if the market turns": the same rules with the gate forced open. NOT a signal while
    the gate is closed; printed and saved with that label.
  - Earnings blackout is not looked up here (CSV = history mode); the caller adds Webull dates.

usage: python3 research_scan.py <data_dir> <out_csv>
"""
import os
import pathlib
import re
import sys

import pandas as pd

FORBIDDEN = ("place_order", "modify_order", "cancel_order", "unlock_trade", "send_message", "send_text",
             "load_token", "sendMessage", "api.telegram.org", "requests.post", "urlopen", "append_signals",
             "append_run")


def self_audit() -> None:
    src = pathlib.Path(__file__).read_text(encoding="utf-8")
    head, rest = src.split("FORBIDDEN = (", 1)
    body = head + rest.split(")", 1)[1]      # audit the whole file except the list itself (Tom, 10 Dec)
    hits = [w for w in FORBIDDEN if re.search(re.escape(w), body)]
    if hits:
        print(f"SELF-AUDIT FAILED: forbidden calls in this file {hits}. Refusing to run.")
        sys.exit(2)


# The Owner's 38-name pool comes from rules_v642.TICKERS; the 64 extra names were chosen by the CEO
# on 2026-12-10 (reports/equity/2026-12-10-value-screen.md, part 1). File name "BRK-B" = Webull "BRK B".
EXTRA = [
    "WFC", "MS", "C", "BLK", "SCHW", "AXP", "SPGI", "CB", "PGR", "BRK-B",
    "ABBV", "MRK", "TMO", "ABT", "DHR", "AMGN", "GILD", "BMY", "CVS", "MDT", "ISRG", "ELV", "CI",
    "PG", "KO", "PEP", "PM", "MO", "CL", "MDLZ", "TGT",
    "COP", "EOG", "SLB", "OXY",
    "HON", "GE", "UNP", "UPS", "RTX", "LMT", "DE", "MMM",
    "ORCL", "CSCO", "IBM", "TXN", "ACN", "INTU", "NOW",
    "DIS", "CMCSA", "T", "VZ", "HD", "LOW", "BKNG", "TMUS",
    "NEE", "DUK", "SO", "AMT", "PLD", "LIN",
]
# CRO 17 Nov §4.3 Tiers A+B that are in this universe (E-2 blackout to the 18 Dec close)
AI_CLUSTER = {"AVGO", "MU", "NVDA", "AMD", "INTC", "MSFT", "GOOGL", "META", "AMZN", "PLTR"}


def main():
    self_audit()
    data_dir, out_csv = sys.argv[1], sys.argv[2]
    here = os.path.dirname(os.path.abspath(__file__))
    sys.path.insert(0, here)
    import config_v66 as C
    import guardrails_v66 as G
    import lab
    import rules_v642 as R
    import signals_v66 as S
    from indicators import calc_indicators

    universe = list(R.TICKERS) + EXTRA
    assert len(universe) == len(set(universe)) == 102, len(universe)
    data = lab.load_csv(data_dir, universe + ["SPY"])
    spy = data["SPY"].copy()
    spy["MA200"] = spy["Close"].rolling(200).mean()
    s = spy.iloc[-1]
    bar_date = spy.index[-1]
    if pd.isna(s["MA200"]):
        print("SPY MA200 not available: no scan (same as daily_scan_v66)."); sys.exit(1)
    is_bull = bool(s["Close"] > s["MA200"])
    gap = (s["Close"] - s["MA200"]) / s["MA200"] * 100
    print(f"SPY {bar_date.date()}: close {s['Close']:.2f}, MA200 {s['MA200']:.2f}, gap {gap:+.2f}% -> "
          f"{'BULL (gate open)' if is_bull else 'BEAR (gate closed)'}")
    print(f"fingerprint {C.fingerprint()}")

    rows, skipped = [], []
    for tk in universe:
        df = data.get(tk)
        if df is None or len(df) < 100:                      # same minimum as daily_scan_v66
            skipped.append(f"{tk}(no data or <100 bars)")
            continue
        ind = calc_indicators(df)
        if ind.index[-1] != bar_date:
            skipped.append(f"{tk}(last bar {ind.index[-1].date()})")
            continue
        row = ind.iloc[-1].copy()
        for gate_label, bull in (("A_real", is_bull), ("B_if_gate_open", True)):
            if gate_label == "B_if_gate_open" and is_bull:
                continue                         # gate already open: B would duplicate A
            row["bull"] = bull
            ev = S.evaluate(row)
            for path in ("bt", "scan"):
                sg = S.on_path(ev, path)
                if not sg:
                    continue
                g = G.check(tk, ind, sg["risk_pct"], asof_mode=True)
                close = float(row["Close"])
                rows.append({
                    "output": gate_label, "bar_date": bar_date.strftime("%Y-%m-%d"), "ticker": tk,
                    "in_pool": tk in R.TICKERS, "ai_cluster_E2": tk in AI_CLUSTER, "path": path,
                    "engine": sg["engine"], "score": round(float(sg["score"]), 3), "close": round(close, 2),
                    "stop": round(float(sg["stop"]), 2), "risk_pct": round(float(sg["risk_pct"]), 2),
                    "target": round(float(sg["target"]), 2) if sg.get("target") else "",
                    "r": round(float(sg["r"]), 2) if sg.get("r") else "",
                    "breakout": sg.get("breakout", ""), "guard_ok": g["ok"], "guard_reason": g["reason"],
                    "spec_flag": g["flag"], "one_share_le_128usd": close <= 128.21,
                    "label": "SIGNAL" if gate_label == "A_real" else "NOT A SIGNAL: SPY gate closed",
                })
    out = pd.DataFrame(rows)
    out.to_csv(out_csv, index=False)
    print(f"universe {len(universe)}, scanned {len(universe) - len(skipped)}, skipped {len(skipped)}: {skipped}")
    for lab_ in ("A_real", "B_if_gate_open"):
        sub = out[out["output"] == lab_] if len(out) else out
        print(f"\n{lab_}: {len(sub)} rows")
        if len(sub):
            print(sub[["ticker", "path", "engine", "score", "close", "stop", "risk_pct", "in_pool",
                       "ai_cluster_E2", "guard_ok"]].to_string(index=False))


if __name__ == "__main__":
    main()
