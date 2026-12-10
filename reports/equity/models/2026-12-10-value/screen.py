"""Value screen 2026-12-10: applies the rule pre-registered in reports/equity/2026-12-10-value-screen.md part 1
(commit 7f1058c), unchanged. Webull read-only inputs in reports/quant/models/2026-12-10-scan/."""
import json, sys
import pandas as pd
M = "reports/quant/models/2026-12-10-scan"
snap = {r["symbol"].replace("BRK B", "BRK-B"): r for r in json.load(open(f"{M}/snapshot_102.json"))}
fin = json.load(open(f"{M}/fin_indicators.json"))["data"]
SECT = {
 "Financials": "JPM BAC GS V MA WFC MS C BLK SCHW AXP SPGI CB PGR BRK-B COIN",
 "Health care": "UNH JNJ PFE LLY ABBV MRK TMO ABT DHR AMGN GILD BMY CVS MDT ISRG ELV CI",
 "Staples": "COST WMT PG KO PEP PM MO CL MDLZ TGT",
 "Energy": "XOM CVX COP EOG SLB OXY",
 "Industrials": "CAT BA UBER HON GE UNP UPS RTX LMT DE MMM",
 "Technology": "AAPL QCOM CRM ADBE SHOP MSTR ORCL CSCO IBM TXN ACN INTU NOW",
 "Comms & consumer": "NFLX MCD NKE SBUX TSLA DIS CMCSA T VZ HD LOW BKNG TMUS",
 "Util/RE/materials": "NEE DUK SO AMT PLD LIN",
}
sector = {t: s for s, ts in SECT.items() for t in ts.split()}
AI = set("AVGO MU NVDA AMD INTC MSFT GOOGL META AMZN PLTR".split())
BANKS = set("WFC MS C BLK SCHW AXP CB PGR JPM BAC GS BRK-B".split())
rows, excluded = [], []
for t, r in snap.items():
    if t in AI:
        excluded.append((t, "AI cluster (pre-registered exclusion)")); continue
    if t == "BRK-B":
        excluded.append((t, "snapshot P/E 0.010 and P/B 0.001 are per-A-share figures applied to the B price: unusable")); continue
    eps = float(r["eps_ttm"]); pe = float(r["pe_ratio"]); pb = float(r["pb_ratio"])
    f = fin.get(t)
    roe = sum(float(x["value"]) for x in f["roe"]) if f else None
    da = float(f["debt_to_assets"][0]["value"]) if f else None
    ocf = sum(float(x["value"]) for x in f["ocf_ps"]) if f else None
    fails = []
    if not eps > 0: fails.append(f"EPS {eps}")
    if f is None and eps > 0: fails.append("no indicators")
    if f is not None:
        if roe < 0.12: fails.append(f"ROE {roe:.3f}")
        if t not in BANKS and da > 0.60: fails.append(f"D/A {da:.3f}")
        if not ocf > 0: fails.append(f"OCF {ocf:.2f}")
    rows.append({"ticker": t, "sector": sector[t], "price": float(r["price"]), "eps_ttm": eps, "pe": pe, "pb": pb,
                 "roe_4q": roe, "debt_assets": da, "ocf_ps_4q": ocf, "pass": not fails, "fails": "; ".join(fails)})
df = pd.DataFrame(rows)
p = df[df["pass"]].copy()
p["ey"] = 1 / p["pe"]; p["by"] = 1 / p["pb"]
cnt = p["sector"].value_counts()
p["grp"] = p["sector"].where(p["sector"].map(cnt) >= 3, "ALL(small group)")
for c in ("ey", "by"):
    p[c + "_pct"] = 0.0
    for g, idx in p.groupby("grp").groups.items():
        base = p if g == "ALL(small group)" else p.loc[idx]
        p.loc[idx, c + "_pct"] = base[c].rank(pct=True).reindex(idx) * 100 if g != "ALL(small group)" else p[c].rank(pct=True).loc[idx] * 100
p["score"] = (p["ey_pct"] + p["by_pct"]) / 2
p = p.sort_values(["score", "ey"], ascending=[False, False])
p.to_csv("reports/equity/models/2026-12-10-value/ranked.csv", index=False)
df.to_csv("reports/equity/models/2026-12-10-value/filters.csv", index=False)
print("excluded:", excluded)
print("passed", len(p), "of", len(df), "| failed", (~df["pass"]).sum())
print(df[~df["pass"]][["ticker", "fails"]].to_string(index=False))
print(p[["ticker", "sector", "grp", "price", "pe", "pb", "roe_4q", "debt_assets", "ey_pct", "by_pct", "score"]].head(15).to_string(index=False))
