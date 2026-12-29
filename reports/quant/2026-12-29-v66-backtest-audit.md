# Backtest audit: Swing V6.6.9 (29 Dec 2026)

**CEO (皮褸黃).** The audit ran under the `/backtest-audit` skill, invoked by the Owner on 29 Dec. No target was named, so it covers the firm's own system.

**Audited:**
- `strategy/v6.6/lab.py`, the engine;
- `rules_v642.py` and `indicators.py`, the locked rules;
- `daily_scan_v66.py` (trailing-stop display), `ledger_v66.py` (forward S4) and `pine/swing_v66.pine`;
- the results on file in `strategy/v6.6/results/`;
- `reports/quant/2026-11-28-v1-feecheck.md`.

The rule fingerprint is `2b7b62182068` (`results/release_stamp.txt`).

**Method.** I read the code and ran the skill's scanner (`scan_backtest.py`). **I did not re-run the backtest.** Every figure below is quoted from a dated file on record. Arithmetic marked [D] is mine, from those figures; anything marked "illustration" is from memory and is not a measurement.

**Earlier audit.** `reports/quant/2026-07-30-v64-backtest-audit.md` audited V6.4. Its C-1 (the universe) is still open; most of its other findings were fixed in V6.6 (see "What is right").

## Verdict: **UNPROVEN**

**Why.** The evidence cannot tell a real edge apart from three things:
- a stock list chosen in 2026 and tested back to 2022;
- an "out-of-sample" period that the people who set the rules could already see;
- noise: 130 trades, and every 90% interval includes zero.

**This is not a finding that V6.6 loses money.** At the real Webull fee, net EV per trade is above zero on the firm's own pre-set test (S4).

**But even on this flattering list,** the realistic Hong Kong execution basis (HK-2) trails T-bills over the full period, at −0.21%/yr (`v1-feecheck.md` §2).

## The money, in dollars [D]

**Position size** (`rules_v642.py`:22-25):
- Sizing base: HK$10,000 = US$1,282.05.
- Notional cap: 10%, so at most **US$128.21 per position**.
- The 1% risk budget (US$12.82) never binds unless a stop is wider than 10%. The notional cap decides the size.

**Costs:**
- Round trip at the real fee (US$0 commission, 10.2 bp a side): 2 × 0.102% × 128.21 = **US$0.26**.
- The old fixed-ticket problem is gone. Costs are now proportional, so **a bigger account does not improve the cost ratio.**

**Net EV per trade at a full-size position:**

| Basis | Net EV per trade | In dollars |
|---|---|---|
| Lab | +0.647% | ≈ US$0.83 |
| HK-2 | +0.389% | ≈ US$0.50 |
| HK-2, in-sample | −0.369% | ≈ −US$0.47 |

**How much of the gross the costs take** (implied gross = net + 0.204%):
- full period: costs ≈ 24% of gross;
- in-sample: costs ≈ 78% of gross. In-sample EV reaches zero at 13 bp a side (`v1-feecheck.md` §1).

**Whole result on file, 2022-11-30 → 2026-11-23** (about 4 years, on HK$12,500 of capital):
- Lab: **+US$90.2**;
- HK-2: **+US$58.7**.

That is about US$15–23 a year.

## Findings, ranked

### C-1 (CRITICAL): the stock list was picked in 2026 and contains no failures

**Where:** `rules_v642.py`:30-38, `TICKERS`. The same 38 names are the live pool.

**What is wrong:**
- The 38 names were typed in 2026. They include MSTR, PLTR, COIN, NVDA and SHOP, and they are tested from 2022-11-30.
- No company in the list went bust, was taken over or was dropped.

**The main channel here is the dip-buying engine.**
- E1 made +US$137.8 and E2 lost −US$47.6 (Lab, real fee, `v1-feecheck.md` §2).
- The biggest single contributor is INTC, at +US$50.95 (robustness run on the *estimated* fee, `results/robustness/pnl_by_ticker.csv`). INTC fell hard and survived.
- A list with no failures pays a dip-buyer for every dip, because every dip recovered.
- *Illustration, from memory; check against a primary source:* SVB Financial was an S&P 500 member and failed in March 2023, and First Republic failed in May 2023. A 2022 point-in-time list holds names like these. This one cannot.

**In the system's favour:** removing the 10 best-performing stocks does not collapse the result. On the estimated-fee robustness run, full-period excess goes from −1.20 to −1.04%/yr and out-of-sample from +0.55 to +0.16%/yr (`results/robustness/drop_winners.csv`). So the hindsight *winners* carry less of V6.6 than they did of V6.4. The *no-failures* channel is untested.

**Direction:** overstates the result. **Size:** unknown until re-run, and that is the point.

**Fix: K-6, already the firm's real-money gate** (`strategy/v6.6/README.md` switch table row 6, 「未完成」).
- Rebuild the list from a dated primary constituent file as at the start date, for example a fund issuer's dated holdings for a large-cap ETF.
- Keep the names that were later removed.
- Get prices for the delisted names, or report each one as a gap.
- Make missing data **fatal**, as the July audit fix 3 asked.

### H-1 (HIGH): the "out-of-sample" years were visible when the rules were set

**Where:** `lab.py`:573-574 `periods()`, and the `--is-end` argument (default 2024-12-31).

**What is wrong:**
- V6.4.2's parameters and the 38-name list were set in 2026. V6.4's own report already used 2025–26 as its out-of-sample period (`2026-07-30-v64-backtest-audit.md`:23).
- So 2025–26 was in front of the people who chose the rules. The best number on file comes from that window: OOS **+1.147%** against IS **+0.056%** (`v1-feecheck.md` §1).
- The yearly table shows a positive excess over T-bills only in 2025: +1.66% (`results/robustness/yearly.csv`, estimated-fee run).

**Fix:**
- Report the in-sample figure as the headline.
- Treat only data after the rules were locked (fingerprint `2b7b62182068`, 26 Nov 2026) as out-of-sample. **The forward shadow log is the only clean test** (see M-3).

### H-2 (HIGH): many choices tried, no count kept

**Where:**
- `rules_v642.py` `mr_score` and `trend_score`: 21 hand-set thresholds (the scanner's count);
- 10 locked parameters (:16-25);
- versions V6.4 → 6.4.2 → 6.5 → 6.6.9;
- lab modes `ab`, `caps`, `sens`, `feecheck`, plus the income study, the HK study (H1–H5), B′, and 14 robustness variants (`reports/quant/2026-11-27-v66-robustness.md`:103).

**What is wrong:** no `trials.csv` exists (July fix U-3), and no deflated measure. A single in-sample/out-of-sample gap of about 1.1 points per trade is what a trial count usually erases.

**Fix:** start a trial log now, back-filled from the reports, and report a deflated figure using the real count.

### M-1 (MEDIUM): the sample cannot settle the question

The sample is 130 trades.
- 90% intervals: [−0.08, +2.04] (Lab) and [−0.64, +1.81] (HK-2).
- Math King's estimate: a useful forward test needs about 400–1,300 trades, or 12–40 years (`reports/committee/2026-11-28-v66-keep-review-minutes.md`:32).

**Fix:** none in the code. State it beside every EV figure, as the fee check already does.

### M-2 (MEDIUM): the pass line on screen is a lower bar than cash

**Where:** `lab.py`:703-704 prints 「✅ 真實收費下仍然有正 EV」 when net EV is above zero.

**What is wrong:**
- The firm's own reports say a pass is not an edge, which is right. But the screen line is what gets remembered.
- The bar that matters for the Owner is T-bills, and HK-2 fails it: −0.21%/yr.

**Fix:** print the excess over T-bills on the same line as the S4 result. No rule change is needed; this is reporting only.

### M-3 (MEDIUM): the forward test check is switched off by a stale settings file

**Where:**
- `ledger_v66.py`:556-576 `s4_status()` returns "pending" unless `owner_settings.json` has `V1_真實收費已核: true` and a `real_fee`.
- The file still reads `false` / `null`, although the CRO ruled V-1 passed on 28 Nov (`reports/risk/2026-11-28-v1-ruling.md`).

**Effect today:** none. It needs 30 finished forward signals first. Once they arrive, the only clean out-of-sample check will stay silent.

**Fix:** the Owner owns that file (README). Fill it with the real fee: 0 minimum, 10.2 bp. The firm does not edit it without the Owner.

### M-4 (MEDIUM): parity on real data is not yet shown

**Checked and fine:**
- The Pine script's target rule ("filter R ≥ 2, then the nearest") matches V6.4.2, so the V6.5 bug is not present (`swing_v66.pine`:83-87).
- The constants match.
- The live trailing-stop display follows the same order as the engine.

**Not yet done:** gates V-2 and V-3, which compare the chart and the Python on your PC's data (README rows 2-3, 「未完成」). Until then, the TradingView chart has not been checked against the tested system.

### M-5 (MEDIUM): much of the list cannot be traded under today's rules

**What is wrong:** CRO rule QE-2 (23 Dec) bars any buy ticket that adds technology or AI exposure while QQQ is over the limits (`reports/risk/2026-12-23-qqq-owner-exception-cro.md`:38, in full there).
- QE-2's own list (:45) names 11 of the 38: AAPL, MSFT, GOOGL, AMZN, NVDA, META, AVGO, AMD, MU, INTC and PLTR.
- Others may also count, for example QCOM, CRM, ADBE and SHOP. **The CRO decides.**
- The swing account at Webull holds US$0.01 (read-only, 29 Dec).

**So:** the tested system is not the system that could be traded today.

**Fix (for information only):** re-run on the list with QE-2's names removed, once the CRO names them.

### L-1 (LOW): window edges drop open trades

**Where:**
- `run_feecheck` (`lab.py`:697-698) runs the in-sample and out-of-sample windows as separate simulations.
- Trades open on 31 Dec 2024 are force-closed and then left out of the stats (`summarize`, `lab.py`:522, `reason != "數據結束"`).
- The out-of-sample window starts with no positions. IS 65 + OOS 63 = 128, not 130.

**Effect:** small. In a trailing-stop system, trades still open at the edge tend to be winners, so this widens the in-sample/out-of-sample gap.

**Fix:** split one full-period run by entry date, as the HK-2 table already does.

### L-2 (LOW): price adjustments

**Where:** `load_yf(auto_adjust=True)` in `lab.py`.

**What is wrong:**
- Prices are dividend-adjusted, so historical stop levels are not the levels a trader would have seen.
- Share counts get a split factor but no dividend factor, which slightly overstates shares for high-yield names.
- The split table is hand-kept (`lab.py`:48). The missing MSTR split was found on 24 Nov.

**Fix:** take the split and dividend factors from the vendor's corporate-actions data, and check them.

## What is right, and worth keeping

- **Fills:**
  - signals on the close, filled at the next open;
  - a gap through the stop fills at the open;
  - a stop can trigger on the entry day;
  - when the stop and the target fall on the same bar, the engine assumes the stop was hit first (`lab.py`:314-324).
- **The scanner's CRITICAL flag is a false positive.** E2 tests the stop *before* raising the trailing level (`lab.py`:325-332), and the live display matches (`daily_scan_v66.py`:327-336).
- **Real portfolio limits:** at most 2 positions, a cash ledger, whole shares, the 10% notional cap, a monthly loss stop, and split-corrected sizing.
- **As tested and as traded side by side,** so the old V6.4 figures can be reproduced (`AS_TESTED`/`AS_TRADED`).
- **The fee check:**
  - It was run on real contract notes.
  - The pass mark was written down in advance (S4).
  - The ugly numbers are shown first: drawdown, worst month, worst trade.
  - It has a bp sweep showing where the edge disappears.
- **The statistics:** a block bootstrap that refuses fewer than 30 trades, a top-3 concentration share, and a drop-winners test.
- **Controls:** the rule fingerprint, the self-test, and the parity and equivalence scripts.

## Fix order

1. **K-6 (C-1).** This is the one that can flip the firm's gate: HK-2's full-period +0.389% could turn negative. It is already required before real money.
2. **Re-label the out-of-sample period, and fill `owner_settings.json`** so the forward test counts (H-1, M-3).
3. **Start the trial log** (H-2).
4. **Put the excess over T-bills on the pass line** (M-2), and **split one run by entry date** (L-1).
5. **Run V-2 and V-3 on your PC** (M-4).
6. **Re-run without the QE-2 names,** for information only (M-5).

**No rule change is proposed.** CRO K-7 and every real-money gate stand. This is research, not advice.

## Addendum, 29 Dec (later the same day): a price refresh halves the result

**What happened.** While preparing the 2022-list run, the CEO re-ran the live settings (HK-2, 10.8 bp a side) on the same 38 stocks and the same dates, with prices downloaded again on 29 Dec.

| | Trades | Net return per trade | Against T-bills |
|---|---|---|---|
| On record, 28 Nov (`2026-11-28-v1b-rerun.md`) | 128 | +0.377% | −0.23%/yr |
| Fresh prices, 29 Dec (`dev_v66.py --dry-run`) | 129 | **+0.195%** | **−0.72%/yr** |

**Why.** No rule and no code changed: the script reproduces the HK-2 trade list exactly on the same prices. Webull re-adjusts old prices for dividends, and Bank of America's 2025 entry price came back 0.67% lower. That changed three trades, all entered between 26 Feb and 5 Mar 2025:

| Trade | On record | Fresh prices |
|---|---|---|
| MU, 4 Mar | +12.8% | not taken |
| BAC, 26 Feb | not taken | −4.7% |
| WMT, 5 Mar | not taken | −5.7% |

These three explain 23.1 of the 23.2 points lost. The other 127 trades changed by 0.09 points in total. (Net of 10.8 bp a side.)

**Correction, 29 Dec.** This addendum first said that one swapped trade was the cause. That was wrong: it left out the WMT trade. Ai 管理層 found that the sum did not add up, and the CEO then compared the two trade lists.

**What it means:**
- **L-2 (price adjustments) is raised from LOW to MEDIUM.** A small data refresh moves the headline by about half a point a year.
- It supports the verdict above: a result that turns on three trades cannot show an edge.
- Any future comparison must use one saved set of prices for every version. `dev_v66.py` runs all versions on the same files.

**H-2 (no count of trials) is partly closed.** `strategy/v6.6/results/trials.csv` now lists 108 saved results on this data. The true number is higher, because scratch runs were not saved.

**Date check.** The forward shadow log's first entry was written on 27 Nov 2026 (UTC), for the 25 Nov close (`strategy/v6.6/shadow/shadow_log.csv`).
