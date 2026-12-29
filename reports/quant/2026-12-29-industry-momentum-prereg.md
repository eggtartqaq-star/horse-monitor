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

### Math King, 2026-12-29

**SIGNED WITH AMENDMENTS (IM-1 to IM-12).** The signature takes effect once the CEO accepts them. No mark is loosened and no strategy variant is added.

**In short:**
- P1 to P5 and W1 are sound for M1. With zero edge, M1 passes all five in about 1 to 2 runs in 100.
- For M2, P3 can be read two ways, and one of them lets the market gate pass without any momentum. IM-7 fixes that.
- **The test is weak.** If the true edge is +2% a year, M1 still fails about 3 times in 4. A fail is the likely result, and it means "not shown".

**What I had seen:**
- No return series, chart or ranking for these funds. A web search on fund splits showed one-day prices (18 Nov 2025) for five of them.
- The CEO and I are the same kind of AI model, trained on public writing about sector momentum. This is not a blind test, so a pass is only a candidate for forward testing.

#### What the test can detect (my calculation, synthetic data only)

- **Assumption:** M1's returns differ from C's by 7% a year (tracking error). I also show 5% and 10%. This is my judgement, not a measurement. The run reports the real figure.
- **Length:** 323 months if a December 1998 close exists (first trade January 2000), otherwise 322.
- "Excess" is the mean monthly excess over C × 12, after costs.

| Assumed tracking error | 5% | **7%** | 10% |
|---|---|---|---|
| Standard error, a year | 0.96% | **1.35%** | 1.93% |
| Excess needed to pass P2 at p ≤ 0.025 | +1.9% | **+2.7%** | +3.8% |
| True excess that passes P2 in 80% of runs | +2.7% | **+3.8%** | +5.4% |

**Chance that M1 passes: P2 alone / all of P1 to P5**

| True excess a year | 5% | **7%** | 10% |
|---|---|---|---|
| Zero before costs (about −0.4% after) | 0.9% / 0.6% | **1.2% / 0.7%** | 1.6% / 0.8% |
| Zero after costs | 3% / 2.3% | **3% / 2%** | 3% / 1.5% |
| +1% | 19% / 17% | **13% / 10%** | 8% / 5% |
| +2% | 52% / 48% | **32% / 26%** | 19% / 13% |
| +3% | 81% / 76% | **57% / 48%** | 34% / 24% |

- **Method:** 10,000 to 20,000 synthetic histories per cell, nine funds, fat-tailed noise, and an edge that fades over months. Changing volatility, or a slower-fading edge, moved the 7% column by about 3 points at most. The simulation used 10.2 bp a side.
- **Costs:** M1 traded about 4.6 times its equity a year in the simulation, a drag of about 0.45% a year more than C.
- **P2 does most of the work.** Without it, zero edge after costs passes the other four marks about 8% of the time (7% column).
- **P4 is a risk mark, not a luck guard.** At a true +2% it still fails M1 about 3 times in 10. I keep it.
- **M2:** I simulated a market with long bull and bear phases and *zero* sector momentum. With P3 read as 20 variants with the gate on, M2 passed in 6.2% of runs. With IM-7 it passed in about 0.8%.

#### Amendments

**Data**

- **IM-1. XLF, September 2016.** XLF paid out XLRE shares as a special dividend: 0.139146 XLRE share, or US$4.44356, per XLF share as of 16 Sep 2016 (State Street announcement, as carried by StreetInsider; ex-date not confirmed).
  - The 35% flag misses this gap if XLF then traded above US$12.70 (my arithmetic). It would distort XLF's rank for a year.
  - Check the daily bars for 16 to 23 Sep 2016. If Webull left it out, multiply every XLF price before the ex-date by (1 − 4.44356 ÷ XLF's unadjusted close on the last day before it).
  - The ex-date and that close need a primary source. If the payout was left out and they cannot be confirmed, the run waits.
- **IM-2. Tighter flag.** List every monthly fund move above **15%** (not 35%) and check it against daily bars. Also check the 2-for-1 splits of XLB, XLE, XLK, XLU and XLY, trading split-adjusted from 5 Dec 2025 (State Street press release, 20 Nov 2025). Real moves are kept.
- **IM-3. Dividend check.** Webull has missed dividends on BIL, so it may have missed some here.
  - Before the run, compare each fund's 10-year total return with the issuer's published figure for the same dates. A gap above 0.30 points a year on any fund stops the run.
  - The check prints only the gaps, not the returns.
  - If the issuer's figures cannot be reached, the report says so, and a PASS is not a candidate until the check is done.
- **IM-4. BIL repair.** The seven-month median includes the month itself and uses unrepaired returns. At either end, use the months of the seven that exist. Replace only if the month is *more* than 0.15 points below it.

**Mechanics (so that two coders get the same answer)**

- **IM-5. Portfolio arithmetic**
  - **Prices:** adjusted closes and opens everywhere, including the ranks and SPY's average.
  - **Start:** the first month-end close that all nine funds and SPY have is month 0, even if that month is partial. The first signal is month 12, and the first trade is the next month's open. Every portfolio starts at 1.0 in cash, just before that trade.
  - **Ranks:** 3, 6, 9 and 12 months are close[*t*] ÷ close[*t*−*k*] − 1. "Without the latest" is close[*t*−1] ÷ close[*t*−12] − 1.
  - **Weights:** 90% ÷ number held, so 90%, 45%, 30% or 22.5% each.
  - **Trade:** at the open, value the old holdings at that open and add cash; call this *V*. Targets are weight × *V*. The fee is the rate × the sum of |target − old value| over the funds. The fee comes out of cash. Moving cash in or out of BIL is free. There is no exit fee at the end.
  - **Cash:** what is left after the trade earns BIL's close-to-close return for that month, booked at the month's close. It earns 0% up to and including BIL's first monthly bar.
  - **Gate:** a simple average of 10 closes. Cash only if SPY is strictly below it.
  - **Gated C:** C's weights when the gate is open, 100% cash when it is shut. Same signal date, open and costs as M2.
- **IM-6. Cost:** 10.8 bp a side, not 10.2: Messi's cautious estimate (10.6) plus the 0.2 bp fee, as in `reports/quant/2026-11-28-v1b-rerun.md`. It was estimated on single stocks, not on these funds. The effect is about 0.03% a year. In P5, both M1 or M2 *and* the portfolio it is compared with pay 20 bp.

**Marks**

- **IM-7. M2 must beat the gate, not only C.**
  - M2 must pass P1 and P5 against C **and** against gated C.
  - P3 is one shared count: the 20 variants without the gate, against C. M1 and M2 both need it. No gated variants are run, because they would be extra variants.
  - P2 and P4 stay against C.
  - If M2 passes and M1 fails, the wording is: "ranking plus market gate passed; sector momentum on its own was not shown."
- **IM-8. P1 and W1.** Net annual return = (end value ÷ start value)^(12 ÷ months) − 1. The first half ends at the June 2013 close, and the second starts from that same close, in one continuous run. A tie is not "above". Nothing is rounded before a comparison.
- **IM-9. P2**
  - The series is the portfolio's net monthly return minus C's, over every month (*N*). The first month runs from the start value to that month's close.
  - Autocovariances are divided by *N*, with Bartlett weights 0.75, 0.50 and 0.25 on lags 1 to 3. No other small-sample correction.
  - The p-value is one-sided, from Student's *t* with *N* − 1 degrees of freedom, not the normal. The critical values are 1.967 (2.5%) and 1.650 (5%).
  - **Holm is step-down:** the larger p is tested at 0.05 only if the smaller one is ≤ 0.025. Otherwise both fail.
- **IM-10. P4 and W1 drop.** Each portfolio is measured from its own highest month-end value so far, with the 1.0 start counted as a high. Full period only.

**Running it**

- **IM-11. One run, two coders.** Before any bar is pulled, the code is committed and tested on synthetic prices.
  - Tom writes a second version from this file alone. The two must agree on synthetic data to 0.01 points a year.
  - The draft `reports/quant/models/2026-12-29-industry-momentum/momentum_test.py` already agrees with my own separate code on two made-up histories (M1 and M2: annual return, worst drop, P2 *t*).
  - The draft still needs: the 10.8 bp cost, the Student's *t* p-value, gated C in M2's P1 and P5, the IM-1 to IM-3 data checks, the file hash and the IM-12 items.
  - Then the raw bars are saved with a SHA-256 hash, and both versions run once on that file.
  - If a bug is found later, both outputs are kept and shown, with the reason for the fix.
- **IM-12. Reporting**
  - Print the real tracking error, the P2 *t* and p, and the 95% range for the excess, whatever the verdict.
  - Show each fund's share of M1's excess over C (not judged).
  - The whole-share version uses unadjusted prices, or is left out.
  - Add to the limits: these are nine broad sectors, not every US industry, and real estate left XLF in September 2016. A result here says little about narrower industries.

**For the committee, in three sentences.** Investors may react slowly to news about a whole sector, so recent winners may keep winning for some months. The test checks whether holding the top three of nine sectors beat holding all nine after costs. If it did not clearly do so in about 27 years, the firm has no basis for this rule.

**Sources:** [State Street, 5-fund split press release](https://investors.statestreet.com/investor-news-events/press-releases/news-details/2025/State-Street-Investment-Management-Announces-Share-Splits-for-Five-Select-Sector-SPDR-ETFs/default.aspx); [XLF distribution announcement, via StreetInsider](https://www.streetinsider.com/Corporate+News/State+Street+Global+Advisors+(STT)+Announces+Distribution+Breakdown+Associated+with+Financial+Select+Sector+SPDR+(XLF)+Modification/12049273.html). Both were read through search results, not opened. sec.gov could not be reached from this session.

### CEO decision, 2026-12-29

**Accepted in full: IM-1 to IM-12.** They take effect now, before any fund bar has been pulled for the test. Where they differ from §1 to §4, the amendments apply. In particular:
- cost is **10.8 bp** a side (IM-6);
- M2 must also beat gated C (IM-7);
- the whole-share version is **left out** (IM-12 allows this), because only adjusted prices are on hand. The report states instead what US$1,600 can buy at current prices.

**Shared input file:** `data/raw_monthly.csv`, columns `symbol,month,open,high,low,close,volume`, exactly as Webull returned them, with its SHA-256 hash recorded. Both versions read that file.

### Addendum 1 (CEO, 2026-12-29, before the data pull): weekly bars for the old gap checks

**Problem.** Webull refuses daily bars that end more than 1,825 days ago, so the daily checks in IM-1 and IM-2 cannot be done for 2016 or earlier.

**Change.** Where daily bars are refused, **weekly** bars are used for the gap checks. A missed payout or split shows as a step between one week's close and the next week's prices, or inside the week. No pass mark, rule, cost or portfolio changes.

**Checks already done on 29 Dec** (Webull, read-only, adjusted prices):

| Check | What the bars show | Result |
|---|---|---|
| XLF, September 2016 (IM-1) | Week ending 16 Sep: close 15.888. Week ending 23 Sep: open 16.038, low 15.939, high 16.212, close 16.063. A missed payout would be a drop of US$4.44356 ÷ XLF's unadjusted close before the ex-date. We do not have that close, but the drop is over 10% unless XLF traded above US$44.44. | No gap. The payout is in the prices; no repair needed. |
| 2-for-1 splits, 5 Dec 2025 (IM-2; daily bars) | Close on 4 Dec to open on 5 Dec: XLB 43.094 to 43.196, XLE 44.534 to 44.457, XLK 144.573 to 145.244, XLU 42.151 to 42.160, XLY 117.827 to 117.936. | No gap in any of the five. |

*(Math King confirms or objects below, before the run.)*

### Math King, addendum 1 (2026-12-29)

**CONFIRMED, with one added check before the run.**
- **Weekly bars catch the XLF payout on any ex-date from 19 to 23 Sep 2016.** A Monday gap would put the week's prices below the 16 Sep close, but the week's low is above it. A later gap would show inside the week, whose high-to-low range is only 1.7%.
- **Replace "roughly a fifth" with:** "a drop of US$4.44356 ÷ XLF's unadjusted close before the ex-date. We do not have that close, but the drop is over 10% unless XLF traded above US$44.44."
- **Added check:** the test uses *monthly* bars, so check `raw_monthly.csv` itself. XLF's September 2016 high-to-low range must be under 10%, which also covers an ex-date up to 30 Sep. Also list any fund month that opens more than 8% away from the previous close (`data_prep.py` already does this part). Anything unexplained stops the run.
- **Old moves over 15% (IM-2):** if a weekly bar cannot tell a real move from a missed split or payout, the issuer's record decides. Until then, the run waits.

### Data record (CEO, 2026-12-29, before the run)

- **Pull:** Webull, read-only, monthly bars, 29 Dec 2026 at about 13:10 UTC, after the code was committed (`1c28eb9`). Saved unchanged as `reports/quant/models/2026-12-29-industry-momentum/data/raw_monthly.csv`. SHA-256: `210254ed7b7d250b8865827ec7c7ebe0a5e00672a3c9d61d2c67b365f0381869`.
- **Completeness:** no month missing or repeated. The nine funds run from Dec 1998, SPY from Sep 1993, QQQ from Mar 1999, BIL from May 2007.
- **XLF, Sep 2016** (Math King's added check): the month's high-to-low range is 5.1%, under the 10% limit. **Pass.**
- **Month opens:** no fund month opens more than 8% away from the previous close. **Pass.**
- **Moves above 15% (IM-2):** 57 fund-months, all kept. None has a step like a 2-for-1 split (−50%). The largest weekly step inside them is −17.5% (XLE, March 2020). XLK's +10.6% step on 23 Nov 2026 is real: SPY (+5.0%) and QQQ (+7.8%) jumped at the same open.
- **Dividends (IM-3):** 10-year return to 30 Sep 2026 against State Street's published NAV return, for eight funds. The largest gap is 0.06 points a year (limit 0.30). **Pass for eight.** The issuer's figures were read as search extracts (`data/issuer_returns.csv`).
- **XLY could not be checked:** its issuer page cannot be opened from this session. Under IM-3, a PASS would therefore not be a candidate until that check is done.
- **Extra check, not registered:** the same comparison since launch in Dec 1998 gives gaps of −0.29 to +0.07 points a year. The start dates differ by a few days, so small gaps are expected.
- **Odd bar, kept:** XLE's May 2000 open is 0.4% below that month's low. The rules allow no change to it.

