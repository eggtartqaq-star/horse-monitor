# VaR: the Owner's book on fresh QQQ bars (2026-12-16)

**Mo Peter (VaR, Dept 6)** for John (CRO), copy Zac. Commission: `reports/risk/2026-12-16-owner-portfolio-cro.md` §4. Run [D]: `reports/risk/models/2026-12-16-owner-book-var.py`.
**Data [C]:** Webull read-only bars, `reports/equity/models/2026-12-16-googl-nvda/webull/*_bars.json`, 18 Nov 2024 – 15 Dec 2026.
**Book [C]:** `config/portfolio.yaml`, Owner estimate, **not broker-verified**: LNW US$6,460, QQQ 71.8%, cash at zero risk. **Limit:** 3% (`config/risk-limits.yaml`).

> **VaR is a speedometer, not an airbag.** It says nothing about losses beyond it, hence ES97.5 (average of the worst 2.5% of days). Neither is a worst case or a prediction.

## 1. Verdict [D]

- **VaR row: 1.49%–3.06%**, replacing UNDETERMINED. Only parametric 20-day fails (3.06%, US$198); EWMA, the current-regime measure, passes (2.62%, US$169).
- **All seven pass at QQQ ≤ 70.3%** (US$4,544, trim about US$96). At the CRO's 40%, the highest is 1.71%.
- **Regime:** volatility is high but easing; every tested model was breached 2–3× too often in the last 60 sessions.

## 2. VaR & ES, 1-day, % of LNW [D]

| Method | QQQ vol | VaR95 | US$ | ES97.5 | vs 3% | QQQ weight at 3% |
|---|---|---|---|---|---|---|
| Param 20d | 41.2% | **3.06%** | 198 | 4.35% | FAIL | 70.3% (US$4,544) |
| Param 60d | 32.3% | 2.41% | 156 | 3.42% | pass | 89.5% (US$5,783) |
| Param 1y | 24.0% | 1.78% | 115 | 2.53% | pass | 120.8% |
| Param 2y | 23.9% | 1.78% | 115 | 2.53% | pass | 121.1% |
| Hist 2y | — | 1.56% | 101 | 3.14% | pass | 137.7% |
| Hist 1y | — | 1.49% | 96 | 3.06% | pass | 144.5% |
| EWMA 0.94 | 35.1% | 2.62% | 169 | 3.72% | pass | 82.4% (US$5,323) |

Over 100%: even an all-QQQ book passes. VaR99: 2.52%–4.33%. 10-day VaR95 (√10 scaling, understated under clustering): 4.72%–9.69%.

## 3. Method comparison

- **Window:** 20-day and EWMA carry November's −6.49%, −5.67% and +7.00% days; 1y and 2y dilute them.
- **Fat tails:** excess kurtosis 9.77 (2y). Historical VaR is lowest, but its ES exceeds parametric (3.14% vs 2.53%).
- **Cross-check:** the CRO's 48.0% (20-day, 23 Nov) reproduces exactly: 3.57% then, 3.06% now.

## 4. Volatility regime

- **20-day vol:** 41.2%, at the 93rd percentile of 500 windows. It peaked at 49.0% on 27 Nov, against 15.4% on 30 Sep.
- **EWMA:** down to 35.1% from 45.4% on 23 Nov.
- **Large moves:** 5 beyond ±3% in the last 30 sessions vs 17 in the prior 489.
- **Implied vol:** none on file.

## 5. Component VaR

QQQ is 100% of book VaR; a look-through split needs its full holdings.

**One share from cash** (information only; CRO: no room), at 15 Dec closes [C]:

| | Weight | Param 20d | EWMA |
|---|---|---|---|
| GOOGL US$262.57 | 4.06% | +0.14pp (3.20%) | +0.12pp (US$7.5) |
| NVDA US$119.22 | 1.85% | +0.24pp (3.30%) | +0.16pp (US$10.5) |

NVDA adds more per dollar: 20-day vol 136.7%, correlation 0.90 with QQQ.

## 6. Calibration record

Out of sample, 21 Nov 2025 – 15 Dec 2026, 267 days, 13.4 breaches expected:

| Model | Breaches | Kupiec p | Last 60d (exp. 3) |
|---|---|---|---|
| Param 20d / 60d / EWMA | 18 each | 0.21 | 6 / 7 / 6 |
| Param 1y | 14 | 0.86 | 8 |
| Hist 1y | 16 | 0.47 | 10 |

Full-year rates pass; recent breaches cluster, worst in the slow 1-year models. 2-year models are untestable out of sample.

## 7. Caveats

- **Data, correcting the CEO's note:**
  - The 27 Nov half-day bar is **present** in all four files (QQQ 650.99, 35.5M shares).
  - Adjusted (sub-cent) closes end per ticker: QQQ 18 Sep, SPY 17 Sep, GOOGL 3 Dec, NVDA 30 Nov. This is likely dividend back-adjustment [A].
  - Neither changes the result materially.
- **Owner rulings, 17 Dec:** look-through is approved and VB-2 is not; the 3% limit is unchanged.
- **Crises:** VaR assumes the future resembles the sample; crises don't. QQQ's worst day on file (−6.49%) costs the book 4.66% (US$301). See Mario's stresses.
