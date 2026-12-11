# Undervalued screen, ~100 large US stocks (2026-12-10)

**Asked by:** the Owner, 10 Dec: "Please give me some stock report of undervalued or there's a signal using the model build by myself. You may choose the stock which is not in the stock pool."

## Part 1: the rule, fixed before any screen data is read

Written by the CEO on 2026-12-10, before any snapshot or financial data for the universe was pulled. The SPY bars pulled the same morning are used only for the model's market gate.

**Universe** (100 names). This is a hand-picked list, not an index: Webull's fund-holdings data returns only the top 10.
- **The Owner's 38-name pool:** `strategy/v6.6/rules_v642.py` `TICKERS`.
- **62 large US names chosen by the CEO across sectors:**
  - **Financials:** WFC, MS, C, BLK, SCHW, AXP, SPGI, CB, PGR, BRK.B
  - **Health care:** ABBV, MRK, TMO, ABT, DHR, AMGN, GILD, BMY, CVS, MDT, ISRG, ELV, CI
  - **Staples:** PG, KO, PEP, PM, MO, CL, MDLZ, TGT
  - **Energy:** COP, EOG, SLB, OXY
  - **Industrials:** HON, GE, UNP, UPS, RTX, LMT, DE, MMM
  - **Technology:** ORCL, CSCO, IBM, TXN, ACN, INTU, NOW
  - **Communications and consumer:** DIS, CMCSA, T, VZ, HD, LOW, BKNG, TMUS
  - **Utilities, real estate, materials:** NEE, DUK, SO, AMT, PLD, LIN

**Excluded before ranking:**
- **The AI cluster** (CRO 17 Nov §4.3 Tiers A and B): AVGO, MU, NVDA, AMD, INTC, MSFT, GOOGL, META, AMZN, PLTR (TSM, KLAC, MRVL and SKHY are not in the universe). They are blacked out until the 18 Dec close, and the 6 Dec committee judged them far above value.
- **Names with no Webull snapshot or financial data.** Each one is listed by name.

**Quality filters** (all must pass; Webull read-only data):
1. **EPS:** TTM EPS > 0 (snapshot `eps_ttm`).
2. **Return on equity:** the sum of the last 4 quarterly ROE values ≥ 12% (`get_financial_indicators`, `roe`).
3. **Debt-to-assets** in the latest quarter ≤ 0.60 (`debt_to_assets`, which Webull computes as total liabilities ÷ total assets).
   - **Exception:** banks, insurers and brokers (WFC, MS, C, BLK, SCHW, AXP, CB, PGR, JPM, BAC, GS, BRK.B) skip this filter, because a balance-sheet ratio means something different for them. The exception is fixed now.
4. **Operating cash flow:** the sum of the last 4 quarterly operating-cash-flow-per-share values > 0 (`ocf_ps`).

**Ranking** (among the names that pass):
- **Two measures:**
  - earnings yield = 1 ÷ P/E (snapshot `pe_ratio`);
  - book yield = 1 ÷ P/B (snapshot `pb_ratio`).
- **Sector groups:** the eight sector groups above, with the pool names assigned to their sectors.
- Within each group, each measure becomes a percentile rank (0–100, higher = cheaper). Groups with fewer than 3 passing names are ranked against the whole passing set.
- **Score** = the average of the two percentiles.
- **Ties** are broken by the higher earnings yield.
- **Shortlist:** the top 8 by score.

**What the screen is not:**
- It is not a fair value. It ranks cheapness against peers; it does not measure value.
- 𢦀鳩仔 picks 3–5 of the 8 for short reports and states why.
- Only a fair-value estimate below price, with the required margin of safety, can clear the firm's buy-price test.
- **The rule will not be changed after the data is seen.** If it produces something odd, the oddity is reported, not fixed.

## Part 2: results

Run on 2026-12-10, after part 1 was committed (`7f1058c`).
- **Script:** `reports/equity/models/2026-12-10-value/screen.py`.
- **Outputs:** `filters.csv` (every name, pass/fail and why) and `ranked.csv`.
- **Inputs:** Webull read-only snapshots, quoted 18:05–18:06 UTC on 10 Dec. These are **intraday prices**, during the US session. Quarterly indicators were pulled at 18:07 UTC.
  - The indicator pull was done by a helper agent. The CEO spot-checked CMCSA and CI against direct pulls: an exact match.

**Count:** 102 names.
- **Excluded before ranking: 11.**
  - The 10 AI-cluster names.
  - BRK.B: Webull's snapshot gives P/E 0.010 and P/B 0.001, which are per-A-share figures set against the B price, so they can't be used.
- **Passed every filter: 28 of 91.** Failed: 63 (`filters.csv`).

### Shortlist: top 8

| # | Ticker | Sector | Price (10 Dec, intraday) | P/E | P/B | ROE, 4 quarters | Debt/assets | Earnings-yield pct | Book-yield pct | Score |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | OXY | Energy | 53.20 | 7.2 | 1.23 | 20.5% | 0.45 | 100 | 100 | **100.0** |
| 2 | HON | Industrials | 229.70 | 10.4 | 3.25 | 41.9% | 0.57 | 100 | 100 | **100.0** |
| 3 | WFC | Financials | 77.07 | 10.9 | 1.32 | 12.7% | 0.92 | 100 | 100 | **100.0** |
| 4 | MDT | Health care | 90.32 | 17.4 | 2.34 | 13.5% | 0.47 | 100 | 100 | **100.0** |
| 5 | INTU | Technology | 274.01 | 15.6 | 3.98 | 24.6% | 0.49 | 80 | 100 | **90.0** |
| 6 | QCOM | Technology | 154.21 | 12.1 | 5.44 | 54.4% | 0.50 | 100 | 60 | **80.0** |
| 7 | CB | Financials | 367.11 | 12.8 | 1.92 | 14.1% | 0.72 | 67 | 83 | **75.0** |
| 8 | TMO | Health care | 676.83 | 35.7 | 4.58 | 13.4% | 0.52 | 75 | 75 | **75.0** |

- **Tie:** CB and TMO both score 75.0. CB ranks first on the tie-break, the higher earnings yield.
- **Next 7:** EOG 70.0, ACN 70.0, PGR 66.7, RTX 66.7, NKE 62.5, CVX 60.0, SCHW 58.3.

### Oddities, reported and not fixed (the rule stands as written)

1. **JPM, GS and MS fail on operating cash flow.** Their 4-quarter operating cash flow per share is negative: JPM −31.65, GS −127.65, MS −37.17.
   - For banks and brokers, operating cash flow swings with trading assets and deposits, so the filter is not meaningful for them.
   - The bank exception was written only for debt-to-assets.
   - **Lesson for the next screen:** extend the exception to the cash-flow filter.
2. **C (Citigroup) fails on EPS.** Webull's snapshot shows `eps_ttm` 0.0000 next to `eps` 6.99, which looks like a data error.
3. **Percentiles in small groups are coarse.** With 3–6 passing names per sector, a single name can reach 100. That is why four names tie at 100 (OXY, HON, WFC, MDT).
4. **QCOM is in the shortlist.** It is not in the CRO's 17 Nov §4.3 AI list, so the rule keeps it. But the Owner's checklist lists QCOM among the AI-blackout names. The CRO must rule on its window.
5. **The leverage filter penalises buyback-heavy names.** Debt-to-assets ≤ 0.60 removes many quality names that carry buyback-driven negative or thin equity: AAPL, V, MA, KO, MCD, HD and others. This is a known limit of a balance-sheet ratio, not a finding about those companies.

**What the screen shows:** these 8 are cheap **against their sector peers in this list** on earnings and book. It does not show they are below fair value; that is the next step (𢦀鳩仔).

---

**Deviations from part 1, declared 2026-12-11** (per Ai 管理層 audit `reports/committee/2026-12-10-scan-and-picks-audit.md`):
1. **Count.** Part 1 says "100 names" and "62 added names", but its own list has **64 added names, so 102 in all**. The list binds, and the screen ran on all 102.
   - Part 1 is restored above to its wording at commit `7f1058c`.
   - Ai 管理層 checked the correction: `git diff 7f1058c` shows only the count text changed. PLD and LIN, the last two names, were quoted after the rule commit, and neither reaches the top 8.
2. **BRK.B excluded for bad data.** Part 1 excludes only names with missing data. BRK.B's snapshot figures exist but are per-A-share figures, so they can't be used. Citigroup's data error was instead kept as a fail. No effect on the top 8.
3. **Sector mapping.** The mapping of the 38 pool names was not fixed in part 1. It follows GICS, and no effect was found.
