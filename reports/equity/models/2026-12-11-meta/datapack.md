# META data pack (2026-12-11, CEO; Webull read-only)

**Snapshot,** 11 Dec intraday (quote around 16:06 UTC):
- Price US$664.00 (+2.3% vs the 10 Dec close of 649.34).
- P/E 22.6; EPS TTM 29.34; P/B 6.23; P/S 7.02.
- Market value about US$1.697T; dividend yield 0.32%.
- 52-week range 519.37–779.82.

**Earnings** (Webull calendar):
- Q2 FY26 (29 Jul): EPS 6.18 vs est. 7.22; revenue 60.80B vs 60.29B.
- **Q3 FY26 (21 Oct): EPS 3.83 vs est. 5.42; revenue 64.60B vs 63.41B.**
- Next report: not on the calendar. Estimated late January 2027.

**Daily bars:** `META_daily_webull_2026-12-11.csv` and `SPY_daily_webull_2026-12-11.csv`, 500 bars each, to the 10 Dec close.

**Beta** (Webull bars, simple returns, computed by the CEO; this answers the 10 Dec audit finding):

| Window | Beta vs SPY | Correlation | Volatility, META / SPY |
|---|---|---|---|
| 250 daily (12 Dec 2025 – 10 Dec 2026) | **1.32** | 0.48 | 43% / 15% |
| 500 daily (13 Dec 2024 – 10 Dec 2026) | 1.36 | 0.59 | 41% / 18% |
| 104 weekly | 1.60 | — | — |

**Cost of equity** at a 10-year yield of 5.0% plus β × 4.75% ERP (the firm convention): 11.3% (β 1.32), 11.5% (β 1.36), 12.6% (β 1.60). The house rate is 12%.

**Financial statements:** `webull/META_{is_q,is_a,bs_q,cf_q,cf_a,ind_q,targets,rating}.json`, filled by a read-only helper.

**Firm constraints:**
- META is CRO Tier B (AI cluster), so E-2 runs to the 18 Dec US close; the earliest entry is 21 Dec.
- The CRO's 10 Dec interim rule: the 12% buy-below binds.
- Webull settled cash is US$660.40, less than one share. Margin is barred.
