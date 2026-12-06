# MRVL vs AMD — Webull read-only data pack (pulled 2026-12-04 by the CEO)

Source: Webull MCP, read-only (`get_stock_snapshot`, `get_stock_bars_single`, `get_income_statement`, `get_financial_indicators`, `get_stock_earnings_calendar`, `get_analyst_target_price`). US$ millions unless stated. Cite as "Webull read-only, pulled 2026-12-04".

## Snapshot (4 Dec 2026, ~14:51 ET, intraday — the 4 Dec close is NOT final)
| | MRVL | AMD |
|---|---|---|
| Price (intraday) | 154.03 (−4.6% vs 161.45) | 453.60 (−7.5% vs 490.43) |
| 3 Dec close | 161.45 | 490.43 |
| 52-week range | 70.62 – 329.73 | 188.22 – 658.52 |
| P/E (Webull) | 97.5 | 98.6 |
| EPS TTM (Webull) | 1.58 | 4.60 |
| Market value | ~US$135.3B | ~US$743.9B |
| Shares outstanding | 873.7M | 1,631.3M |
| Dividend | US$0.06/qtr | none |
Same day: AVGO 317.68 (−7.7%).

Daily bars (2025-09-25 → 2026-12-03 close, 300 bars each): `MRVL_daily_webull_2026-12-04.csv`, `AMD_daily_webull_2026-12-04.csv` in this folder.

## Earnings calendar (Webull)
- MRVL: FQ3 FY27 published 2026-12-01: EPS 0.75 vs est 0.542; revenue 3,155.2 vs est 3,152.2. Next: not listed (estimate ~early Mar 2027).
- AMD: Q3 FY26 published 2026-11-03: EPS 1.46 vs est 1.418; revenue 13,377 vs est 13,094. Next: not listed (estimate ~early Feb 2027).

## MRVL quarterly income statement (fiscal year ends ~late Jan)
| Quarter (end) | Revenue | Gross profit | Op income | Net income | Diluted EPS | Dil. shares (M) |
|---|---|---|---|---|---|---|
| FQ3'27 (2026-10-31) | 3,155.2 | 1,667.3 | 643.9 | 693.1 | 0.7515 | 922.3 |
| FQ2'27 (2026-08-01) | 2,739.3 | 1,455.6 | 459.7 | 308.0 | 0.3343 | 921.2 |
| FQ1'27 (2026-05-02) | 2,417.8 | 1,260.8 | 339.4 | 34.5 | 0.0386 | 893.3 |
| FQ4'26 (2026-01-31) | 2,218.7 | 1,147.9 | 404.4 | 396.1 | 0.4558 | 869.1 |
| FQ3'26 (2025-11-01) | 2,074.5 | 1,070.3 | 2,157.8* | 1,901.3* | 2.2013* (normalised 0.4228) | 863.7 |
| FQ2'26 (2025-08-02) | 2,006.1 | 1,010.6 | 290.1 | 194.8 | 0.2238 | 870.4 |
*FQ3'26 includes a +1,789.9 unusual item (gain). FQ3'27 includes +215.3 "other net income" (non-operating). R&D FQ3'27: 777.9; SG&A 245.6.
Indicators FQ3'27: debt/assets 0.330; book value/share 21.71; operating cash flow/share 0.883 (quarter).

## AMD quarterly income statement (calendar fiscal year)
| Quarter (end) | Revenue | Gross profit | Op income | Net income | Diluted EPS | Dil. shares (M) |
|---|---|---|---|---|---|---|
| Q3'26 (2026-09-26) | 13,377 | 7,210 | 2,832 | 2,428 | 1.4618 | 1,661 |
| Q2'26 (2026-06-27) | 11,536 | 6,203 | 1,990 | 2,297 | 1.3846 | 1,659 |
| Q1'26 (2026-03-28) | 10,253 | 5,416 | 1,476 | 1,383 | 0.8382 | 1,650 |
| Q4'25 (2025-12-27) | 10,270 | 5,577 | 1,752 | 1,511 | 0.9169 | 1,648 |
| Q3'25 (2025-09-27) | 9,246 | 4,780 | 1,270 | 1,243 | 0.7575 | 1,641 |
| Q2'25 (2025-06-28) | 7,685 | 3,059 | −134 | 872 | 0.5350 | 1,630 |
Q3'26: other net −902 (non-operating loss) and an income-tax BENEFIT of 555; R&D 2,803; SG&A 1,298. Q2'25 had an 834 tax benefit.
Indicators Q3'26: debt/assets 0.279 (0.204 in Q2'26); book value/share 41.70; operating cash flow/share 0.733 (1.450 in Q2'26).

## Analyst targets (Webull consensus; third-party, not the firm's view)
- AVGO only pulled so far. Do not use consensus targets as the firm's fair value.

## Firm memory
- MRVL: full pipeline 2026-07-19 (`reports/*/2026-07-19-mrvl*`); CRO VETO at US$188.68; firm fair value US$55–105; re-entry "~$70, or a documented re-rating"; a third lost socket (Trainium 4 / Maia 300 / Merope) kills it (`memory/decisions/2026-07-28-five-name-review-no-action.md`).
- AMD: watchlist only, no full pipeline. In the V6.6 38-name universe; a top-5 hindsight riser (`reports/quant/2026-11-27-v66-robustness.md`).

## Final 4 Dec closes (added 2026-12-06; Webull read-only snapshot pulled 6 Dec)
- MRVL **151.91** (−5.9% vs 161.45); AMD **451.14** (−8.0% vs 490.43).
- The daily CSVs (MRVL, AMD to the 3 Dec close; AVGO to the 2 Dec close) are now in this folder: `MRVL_daily_webull_2026-12-04.csv`, `AMD_daily_webull_2026-12-04.csv`, `AVGO_daily_webull_2026-12-02.csv`.
