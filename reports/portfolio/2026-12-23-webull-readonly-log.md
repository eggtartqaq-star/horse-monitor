# Webull read-only pull log, 2026-12-23

**CEO, about 10:15 UTC, 23 Dec.** Read-only `get_*` calls only. Account number and ID are withheld from this file (firm rule). No order tool was loaded or called.

| Call | Result |
|---|---|
| Balance | USD cash 0.01, settled 0.01; USD market value 1.93; every other currency 0.00 cash; total HKD 15.07 |
| Positions | NVDA 0.01415 sh, cost 0.00, last 136.08, unrealized +1.93 |
| Order history, 1–23 Dec | one order: the Owner's own AVGO sale, 4 Dec, 2 shares, limit 330.22, filled |
| Open orders | none |
| QQQ snapshot (US_ETF) | pre_close 677.99 (22 Dec close); pre-market 669.19 at the time of the pull |

**What changed since 16 Dec** (`2026-12-16-webull-readonly-log.md`: USD cash 660.40, no positions):
- **USD 660.40 → 0.01, with no order in the history.** The Owner says it was **withdrawn for living expenses** (AskUserQuestion, 23 Dec). That money is no longer investable (config/portfolio.yaml :27-28).
- **NVDA 0.01415 sh at cost 0.00, with no order.** The Owner says it is **a free reward from Webull** (AskUserQuestion, 23 Dec). For the CRO's ruling, see `reports/risk/2026-12-23-qqq-owner-exception-cro.md`.

**Owner chat, 23 Dec (not broker-verified):** "QQQ 7.469 shares and cost:705.369" at Futu. The CEO reads 705.369 as the average cost per share; a total of US$705 for 7.469 shares would be about US$94 a share, far below any QQQ price on file.

**Book, CEO arithmetic [D], not a forecast:**
- QQQ 7.469 × 677.99 = US$5,063.91.
- Cost 7.469 × 705.369 = US$5,268.40, so the position is down US$204.49 (−3.88%).
- Futu cash about US$1,160 (Owner estimate, 16 Dec; not updated since).
- Webull about US$1.94.
- **LNW ≈ US$6,225.85. QQQ ≈ 81.3%.**

**Not covered:** Futu cash by currency, settled or not, debits and margin interest, and the QQQ purchase date. Only the Owner can read these.
