# Industry momentum on US sector funds: rules fixed before the run (29 Dec 2026)

**Author:** CEO (皮褸黃). **Asked by:** the Owner, 29 Dec: replace the 38 stocks with every US industry, hold more and bigger positions, and see whether there is momentum.

**Why this file exists.** The rules, comparisons and pass marks below are fixed before any result is seen. Git history is the proof. After sign-off, changes are made only by dated addendum, and none may loosen a mark once the test has run.

**What the author had seen before writing this:**
- single monthly bars, pulled to check that the data exists: the nine funds and SPY for Jan 1999, XLK for Nov 2000 to Jan 2001, and SPY, XLE and XLU for Nov to Dec 2009;
- no momentum ranking, return series or result on these funds;
- general knowledge that academic work reported industry momentum in data before 2000, and that such effects are often weaker after publication (from memory, not a source for any figure).

## 1. Data

- **Pool (fixed):** XLB, XLE, XLF, XLI, XLK, XLP, XLU, XLV, XLY. These are the nine original US sector funds. All nine have traded since the first bar and still trade, so no fund was dropped or added with hindsight.
- **Left out:** XLRE and XLC, which started later (no bars for Dec 2008). Real estate and communications companies sit inside the nine for most of the period.
- **Comparison data:** SPY, QQQ and BIL.
- **Source:** Webull `get_stock_bars`, monthly bars, read-only. Prices are adjusted for splits and dividends.
- **Period:** from the first bar to November 2026. December 2026 is incomplete and is left out.
- **Repairs allowed, fixed now (nothing else may be changed in the data):**
  - *BIL:* Webull is known to miss some dividend adjustments on BIL (`strategy/v6.6/income_study.py`, Tom F-6). A BIL month more than 0.15 percentage points below the median of the seven months centred on it is replaced by that median. It is the same cash rate for every portfolio.
  - *Funds:* any monthly move above 35% in size is listed and checked against daily bars before the run. A split that Webull failed to adjust is corrected by the exact split ratio. A real move is kept.
  - A missing month stops the run.

## 2. The two tests

| | M1 (main test) | M2 |
|---|---|---|
| Rank | At each month-end *t*: close[*t*−1] ÷ close[*t*−12] − 1, so the latest month is left out | Same as M1 |
| Hold | Top 3 funds, 30% of equity each | Same as M1 |
| Cash | 10% | 10%, or 100% when SPY's close at *t* is below the average of its last 10 month-end closes (including *t*) |

**Common mechanics:**
- **Trading:** the signal uses the month-end close. Trades fill at the next month's open. Weights are reset to target every month.
- **Cost:** 10.2 bp a side on the value traded, drift included (`reports/quant/2026-11-28-v1-feecheck.md`; the 10 bp part is an assumption).
- **Cash return:** BIL's return once BIL exists, 0% before. This applies to every portfolio.
- **Ties:** alphabetical order.
- **Same dates for everything:** all portfolios and variants start at the first open for which a 12-month rank exists.
- **Shares:** fractional, so the result does not depend on account size. A whole-share version at US$1,600 is reported as information.

**Comparison portfolios, same mechanics and costs:**
- **C:** all nine funds at 10% each, 10% cash. This is the test for momentum itself.
- **SPY90:** SPY at 90%, 10% cash. This is the test for "worth doing".
- **Shown for context, not judged:** QQQ at 100%, BIL at 100% from its first month, and C with M2's market gate (to separate the gate's effect from momentum's).

## 3. Pass marks

**"Momentum exists" needs all of P1 to P5, against C.** M1 and M2 are judged separately. M1 answers the Owner's question.

- **P1:** net annual return above C over the full period, and in each half (to June 2013; from July 2013).
- **P2:** the mean monthly excess return over C is above zero, one-sided, Newey–West standard error with 3 lags, Holm-corrected for two tests at 5% (smaller p ≤ 0.025, larger p ≤ 0.05).
- **P3:** net annual return above C in at least 14 of 20 variants: rank on 3, 6, 9 or 12 months, or 12 months without the latest one; hold 1, 2, 3 or 4 funds; 90% invested, split equally. All 20 are printed. None is picked.
- **P4:** worst drop (month-end closes) no more than 5 percentage points deeper than C's.
- **P5:** still above C over the full period at 20 bp a side.

**"Worth doing" needs P1 to P5 plus W1:** net annual return above SPY90 over the full period, with a worst drop no deeper than SPY90's.

**Verdicts:** PASS (all marks), or FAIL (any mark missed), with the missed marks named. A fail means momentum was *not shown*; it does not prove that none exists.

**One run.** No retuning, no extra variant, no second look under other rules.

## 4. Also reported, not judged

- Worst drop, its length and the worst month come first, before returns.
- Turnover, and the cost per year.
- Dollar result per US$1,000.
- Share of months holding XLK, and the correlation of monthly returns with QQQ (the Owner's book is about 81% QQQ on the Owner's estimates).
- Yearly table; excess over BIL since BIL exists.

## 5. Known limits

- Month-end closes understate the worst drop inside a month.
- Dividend tax is not deducted. It affects every fund portfolio.
- Holding one or two funds (part of P3) breaks the firm's 35% sector limit. It is there as a robustness check, not as a candidate.
- No stop is modelled. The firm's `stop_required` rule would need a CRO ruling before any candidate went further.
- **Research only.** A pass is a candidate for forward testing, never a ticket. The CRO's QE-2 and QE-3 stand (`reports/risk/2026-12-23-qqq-owner-exception-cro.md` :38-39, in full there).

## 6. Sign-off (before the run)

*(Math King signs or amends below, and states the smallest effect the test can detect. The CEO records a decision on any amendment.)*
