# Is there momentum across US industries? (29 Dec 2026)

**CEO (皮褸黃).** Asked by the Owner on 29 Dec: replace the 38 stocks with every US industry, hold more and bigger positions, and see whether there is momentum.

## Verdict: **NOT SHOWN**

Buying the three strongest US sectors each month did **not** beat simply holding all nine. After costs it made 7.77% a year against 8.14%, over almost 27 years (January 2000 to November 2026).

| Mark (fixed before the run) | M1: top 3 sectors | M2: top 3, cash when the market is weak |
|---|---|---|
| P1: ahead after costs, full period and both halves | **Fail** (−0.38 points a year; behind in the first half) | **Fail** (−1.55) |
| P2: too large to be luck | **Fail** (p = 0.60) | **Fail** (p = 0.80) |
| P3: at least 14 of 20 variants ahead | **Fail (1 of 20)** | **Fail** (shared count) |
| P4: worst drop at most 5 points deeper | Pass | Pass |
| P5: still ahead at 20 bp a side | **Fail** (−0.82) | **Fail** (−2.00) |
| **Momentum shown?** | **No** | **No** |

- The test ran once, on rules signed beforehand (`2026-12-29-industry-momentum-prereg.md`). Two separately written programs agree on every figure they both calculate.
- "Not shown" does not prove that none exists. With 95% confidence, the true difference from holding all nine lies between −2.6% and +2.0% a year. A small edge could hide in that range.

## The bad numbers first

| | M1 | M2 | All nine equally | All nine + market gate | SPY at 90% | QQQ at 100% |
|---|---|---|---|---|---|---|
| Worst drop (month-end) | **−38.0%** | −19.9% | −45.2% | −18.9% | −46.8% | −81.1% |
| Longest time below a past high | 50 months | 35 | 41 | 33 | 73 | 174 |
| Worst month | −13.9% | −9.0% | −15.2% | −9.1% | −14.9% | −26.2% |
| Return a year | 7.77% | 6.59% | **8.14%** | 6.91% | 7.39% | 8.09% |
| … to June 2013 | 3.96% | 6.85% | 4.83% | 7.08% | 2.35% | −1.75% |
| … from July 2013 | 11.74% | 6.32% | 11.58% | 6.74% | 12.71% | 18.98% |
| US$1,000 became | $7,485 | $5,570 | **$8,219** | $6,045 | $6,810 | $8,109 |
| Trading cost a year | 0.52% | 0.53% | 0.03% | 0.16% | 0.01% | 0.00% |

Every portfolio except QQQ keeps at least 10% in cash. Drops inside a month were deeper than these figures.

## What it says about each part of the question

**1. Momentum.**
- Before the extra trading cost, M1 was ahead of all nine by only about 0.2 points a year (simple average). The extra cost was about 0.5 points. **That was too little to pay the extra cost.**
- M1 beat all nine in 10 of 27 calendar years.
- Its holdings changed in 184 of 322 months, so it also means a lot of work.

**2. More positions or bigger ones.** These averages are descriptive; no variant is picked.

| Funds held (90% invested) | Size of each | Average difference from all nine, a year |
|---|---|---|
| 1 | 90% | **−2.0 points** |
| 2 | 45% | −1.4 |
| 3 | 30% | −1.0 |
| 4 | 22.5% | −0.7 |

**On average, the bigger the bets, the lower the return.** The order holds only for the averages, and the differences were not tested. Holding all nine earned more than 19 of the 20 variants. This is about sector funds, not V6.6's stocks.

**Evidence on the other side:** V6.6's own backtest at a 20% size earned more over the full period (5.68% a year against 2.21% at 10%), but less before 2025 (1.01% against 1.82%), with a deeper worst drop (−6.61% against −4.49%). Source: `reports/risk/2026-11-24-swing-notional-cap-cro.md` :68-70, on the costs and data of that date.

**3. The market gate** (go to cash when SPY is weak) cut the worst drop from −45% to −19%. It also cut the return from 8.14% to 6.91%. That is a choice between safety and return, not momentum. This comparison was shown for context only.

**4. M1 against SPY.** M1 beat SPY at 90% by 0.38 points a year with a smaller worst drop. Holding all nine equally beat it by more, so the gain came from spreading across sectors, not from chasing strength. Since July 2013, M1 has trailed SPY by 0.97 points a year.

## What this means for the Owner's idea

- **I do not recommend changing V6.6 to an industry momentum system.**
- **I do not recommend raising the position size.** The 20% size is also vetoed: "20% is vetoed (the Owner may override)" (John, 24 Nov, `reports/risk/2026-11-24-swing-notional-cap-cro.md`, item 6). On 29 Dec John added: "A pass does not lift that." (`reports/quant/2026-11-28-v66-development-prereg.md`, addendum 2, CRO item 1)
- **Overlap with QQQ:** M1 held the technology fund in 44% of months, and its monthly returns moved with QQQ's (correlation 0.68).
- **At today's size:** with US$1,600, a 30% slot is US$480. Whole shares would fill 21% to 30% of the account per fund at December prices, so even this simple version could not be followed exactly.
- **No ticket follows from this.** The CRO's QE-2, QE-3 and NR-3 stand (`reports/risk/2026-12-23-qqq-owner-exception-cro.md` :38-39 and `reports/risk/2026-12-29-nvda-reward-terms-cro.md` :28, in full there).

## Stocks from every industry (the second test)

**Prepared, not run.** It needs the list of companies as it stood in early 2022. That list is on the SEC site, which this session cannot open. The steps for the Owner are in `2026-12-29-oef-2022-list-steps.md`.

- It runs four registered versions once, including three positions at 20% each (H8).
- **Expect a fail.** With four years of data, Math King estimates that H8 would need to beat T-bills by about 5.7% a year to pass.
- **It is still worth doing for one reason:** it answers the audit's main finding, that the 38 stocks were picked with hindsight. John's K-6 makes this run a real-money gate; its terms are in full in `reports/risk/2026-11-28-v1-ruling.md`, part 2, and V1-e below it.

## Limits

- **Nine broad sectors are not every US industry.** Real estate left the financial fund in September 2016 and is missing after that. This says little about narrower groups such as chips or banks.
- **The test is weak on small edges.** Math King estimated beforehand that a true edge of 2% a year would pass only about 1 time in 4. M1's returns differed from all nine by 6.7% a year, close to the 7% assumed.
- **Not a blind test.** The author and the reviewer are the same kind of AI model and knew that sector momentum is a published idea.
- **Dividends:** checked against the issuer for eight funds (largest gap 0.06 points a year). XLY could not be checked. It added to M1's result more than any other fund (+0.8 points a year), so an error there could matter. My judgement is that it would not turn 1 of 20 variants into 14.
- **Not included:** dividend tax, a stop-loss, and differences between the assumed cost (10.8 bp a side) and real fills.

## Files

`reports/quant/models/2026-12-29-industry-momentum/`: `data/raw_monthly.csv` (SHA-256 `210254ed…81869`), `momentum_test.py`, `tom_check.py`, `compare.py`, `results/` (table, 20 variants, yearly returns, monthly holdings, verdict).

*Research and decision support, not financial advice. Markets cannot be reliably predicted.*
