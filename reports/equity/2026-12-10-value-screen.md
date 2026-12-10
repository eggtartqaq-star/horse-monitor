# Undervalued screen, ~100 large US stocks (2026-12-10)

**Asked by:** the Owner, 10 Dec: "Please give me some stock report of undervalued or there's a signal using the model build by myself. You may choose the stock which is not in the stock pool."

## Part 1: the rule, fixed before any screen data is read

Written by the CEO on 2026-12-10, before any snapshot or financial data for the universe was pulled. The SPY bars pulled the same morning are used only for the model's market gate.

**Universe** (102 names; corrected 10 Dec: the list below has 64 added names, not the 62 first written, and the list itself is what binds). This is a hand-picked list, not an index: Webull's fund-holdings data returns only the top 10.
- **The Owner's 38-name pool:** `strategy/v6.6/rules_v642.py` `TICKERS`.
- **64 large US names chosen by the CEO across sectors:**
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

*(to be filled in after the data pull)*
