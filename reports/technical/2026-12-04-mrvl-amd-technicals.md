# MRVL vs AMD: structure, candidate stops, gap risk

**Analyst:** 老詹, Technical Analysis (Dept 5) · **Report date:** 2026-12-04 · **Data as of:** 2026-12-03 US close
**Data:** Webull read-only daily bars, pulled 2026-12-04, 300 sessions 2025-09-25 → 2026-12-03, in `scratchpad/mrvl_amd/`:
- `MRVL_daily_webull_2026-12-04.csv` (SHA-256 `93854c4a…2304`)
- `AMD_daily_webull_2026-12-04.csv` (SHA-256 `866408de…1eb9`)

Integrity checks:
- No duplicates, no nulls, no OHLC violations, and no missing weekdays other than holidays.
- The 52-week intraday ranges match Webull's snapshot.
- MRVL's older rows look dividend back-adjusted. *This is an inference, and it does not change any level used here.*

**Method:** pandas, run on the CSVs:
- SMAs on closes; RSI(14) and ATR(14) with Wilder smoothing; MACD 12/26/9.
- Weekly bars end on Friday. The 3 Dec week is incomplete.
- Shelf: three or more daily closes within about 1% of each other, cross-checked against Fibonacci levels.
- 52-week window: the last 252 sessions.

> **3 Dec close: MRVL 161.45 · AMD 490.43.** 4 Dec intraday (~14:51 ET, **not a close**): MRVL 154.03, AMD 453.60.
> **Stopped-out views, logged.** Two of my 2026-07-19 MRVL calls were invalidated:
> - the intermediate-downtrend view on 21 Jul (close 207.91, above 206.26);
> - the primary-uptrend view on the 6 Nov weekly close (141.20, below 147.84).
>
> I had no earlier AMD view.

## 1. Structure (3 Dec)

| | MRVL | AMD |
|---|---|---|
| Weekly | **Downtrend.** Weekly-close high 275.28 (9 Oct) is lower than 310.44 (19 Jun); weekly-close low 122.28 (20 Nov). Below the 40-week SMA (194.14). | **Uptrend in a correction.** Above the rising 40-week SMA (448.58). Lower highs: 649.42 (6 Oct) → 585.30 (12 Nov). |
| Daily | Counter-trend rebound, +32.0% off the 122.28 close. Higher closing low at 130.93 (25 Nov). | Rebound off a double closing bottom (404.40 on 5 Nov, 406.03 on 25 Nov). Now at resistance. |
| SMA50 | 204.78 (price −21.2%), falling | 534.46 (price −8.2%), falling |
| SMA200 | 191.14 (price −15.5%), rising slowly | 439.13 (price +11.7%), rising |
| SMA50 below SMA200? | *Estimate:* about 6 sessions away if price holds 154 | *Estimate:* about 25 sessions away |
| ATR(14) | 14.75 (9.1% of price) | 40.47 (8.3% of price) |
| RSI(14) / MACD histogram | 48.6 / +5.43 (positive since 25 Nov; MACD still below zero) | 50.7 / +2.35 (crossed up 3 Dec; below zero) |
| Days moving ±4% or more, last 20 sessions | 13 | 15 |
| 52-week high, close / intraday | 316.28 (4 Jun) / 329.73 (18 Jun) | 649.42 / 658.52 (6 Oct) |
| Drawdown from those highs: 3 Dec close · 4 Dec intraday | −49.0% / −51.0% · −51.3% / −53.3% | −24.5% / −25.5% · −30.2% / −31.1% |

**Verdict** (confidence moderate on both):
- **MRVL:** downtrend, with a counter-trend rally in progress.
- **AMD:** primary uptrend; the intermediate trend is a range from 404 to 585, with lower highs.

**Divergences:**
- **MRVL, bullish.** The 20 Nov close (122.28) was below the 5 Nov close (133.55), but RSI was higher: 27.90 against 22.65. MACD did not make a new low below its −26.83 trough. On up days over the last 20 sessions, volume was 1.16× the volume on down days.
- **AMD, bullish but unconfirmed.** At closing lows of roughly equal height, RSI rose from 29.75 to 38.01. Volume does not confirm this: up-day volume was 0.79× down-day volume, and the rebound sessions ran at about 0.5–0.6× the 20-day average.

## 2. Closing shelves (US$)

| MRVL | Basis | AMD | Basis |
|---|---|---|---|
| R 185.2–196.4 | 38.2% retracement of the 286.95→122.28 fall; SMA200 | R 527.7–534.5 | 50% retracement of the 649.42→406.03 fall; SMA50 |
| **R 164.5–172.0** | Closes on 2, 3, 11 and 12 Nov | **R 483.9–499.0** | Closes on 3, 4 and 19 Nov; 38.2% retracement |
| S 152.2–154.6 | Closes on 9 and 10 Nov and 1 and 2 Dec | S 448.2–458.2 | Closes on 6 and 23 Nov and 2 Dec |
| S 144.7–146.8 | Four closes 16–30 Nov; SMA20; 38.2% retracement of the rebound | S 438.3–439.1 | SMA200; 61.8% retracement of the rebound |
| **S 130.9–133.6** | Closes on 5, 24 and 25 Nov; 78.6% retracement of the rebound (130.66) | **S 404.4–413.3** | The double bottom; 24 Nov close |
| Low | 122.28 close / 117.80 intraday | Low | 370.40 intraday (25 Nov) |

## 3. Swing horizon (earliest entry 18 Dec)

**Neither name has a setup today.** Both closed 3 Dec into resistance, and the 4 Dec intraday trade has already given most of that move back. A setup would need the following:

| | MRVL | AMD |
|---|---|---|
| Entry zone | **145–155**, on a pullback that holds 144.7 on a closing basis | **440–460**, on a pullback that holds SMA200 and the 448–458 shelf |
| Confirmation | A close above the prior day's high, with an RSI higher low | The same, with the MACD histogram staying positive |
| **Candidate stop** | **Daily close below 130.00 → sell at the next US open** | **Daily close below 400.00 → sell at the next US open** |
| Basis | Below the 130.9–133.6 shelf and the 130.93 higher low | Below the 404.40 / 406.03 double bottom |
| Distance from mid-zone | −13.3% · 1.36 ATR (1.02–1.69 across the zone) · US$20 per share | −11.1% · 1.24 ATR (0.99–1.48 across the zone) · US$50 per share |
| Reward:risk from mid-zone | 1.10 to 171.97; 1.76 to 185.18 | 0.98 to 499.0; 1.69 to 534.46 |

- **The lines are never lowered.** Only 老詹 may raise them, and only by filing a new dated report.
  - If either name closes below its line before entry, the setup is void.
- **Why not an ATR-based stop.** A stop 2.0–2.5 ATR below mid-zone would sit at 113–120 for MRVL and 349–369 for AMD. Both ranges are below the lows of the whole move, where the read has already failed.
- **What a structure-based stop costs.** At 1.0–1.7 ATR it sits inside the usual 2–2.5 ATR band, so a normal day's swing is more likely to trigger it. Confidence is moderate on the level and low on direction.
- **Data age.** The levels are from 3 Dec data. Re-check ATR on the 17 Dec close.

## 4. Long-term horizon (weekly-close basis)

| | MRVL | AMD |
|---|---|---|
| **Invalidation** | **Weekly close below 120.00** | **Weekly close below 365.00** |
| Basis | Below the 122.28 weekly closing low. More than 80% of the Feb–Jun rally (73.66 → 316.28) given back; its 78.6% retracement is 125.58. | 61.8% retracement of the Mar–Oct rally (190.95 → 649.42) = 366.09. Below the 370.40 low of the correction, and back under the 1 May weekly close (360.54), i.e. before the May breakout. |
| Distance | −25.7% from 161.45, which is 1.11 weekly ATRs (weekly ATR 37.23). −22.1% from 154.03. | −25.6% from 490.43, which is 1.60 weekly ATRs (weekly ATR 78.41). −19.5% from 453.60. |

**AMD early warning, not an invalidation:** a weekly close below 420, which would break the weekly-close shelf at about 424 (15 May, 20 Nov, 27 Nov).

## 5. Gap risk

| | MRVL | AMD |
|---|---|---|
| Largest one-day fall | −16.74% (5 Jun 2026); −16.43% (5 Nov) | −17.31% (4 Feb 2026); −17.26% (5 Nov) |
| Largest two-day fall | −22.34% (3→5 Nov); −21.96% (28→30 Oct) | −20.49% (3→5 Feb); −19.95% (18→20 Nov) |
| Largest gap-down open | −11.38% (29 Oct) | −11.20% (4 Feb) |
| Stated earnings print | **1 Dec:** +6.03% that day. 2 Dec: opened −5.84%, low −6.29%, closed +0.16% on 1.5× volume. 3 Dec: +4.89%. | **3 Nov:** +3.65% that day. 4 Nov: opened +0.28%, low −1.53%, closed +1.01% on 2.3× volume. |

- **Reaction day.** That the market reacted on the following session is my inference. I did not see the calendar.
- **AMD's 5 Nov fall (−17.26%).** It came two sessions after the print. On the same day MRVL fell 16.43%, AVGO 10.43% and SPY 4.41%: a common move that this file cannot attribute to the print.
- **Unverified earnings candidates** (sessions on at least 2× normal volume):
  - MRVL: 3 Dec 2025 +7.87%; 6 Mar 2026 +18.35%; 28 Aug 2026 −10.28%.
  - AMD: 4 Feb 2026 −17.31%; 6 May 2026 +18.61%.
- **A close-basis stop does not protect against a gap.** Both names have opened 11% or more below the prior close.

## 6. Correlation (daily simple returns)

| Pair | Full window | Last 60 sessions | Last 20 sessions | Window |
|---|---|---|---|---|
| MRVL–AMD | 0.61 | 0.84 | 0.86 | 26 Sep 2025 → 3 Dec 2026 |
| MRVL–AVGO | 0.57 | 0.75 | 0.79 | → 2 Dec 2026 |
| AMD–AVGO | 0.58 | 0.86 | **0.90** | → 2 Dec 2026 |
| MRVL–SPY | 0.58 | 0.75 | 0.80 | → 23 Nov 2026 |
| AMD–SPY | 0.63 | 0.75 | 0.80 | → 23 Nov 2026 |

Sources:
- **AVGO:** `scratchpad/avgo/AVGO_daily_webull_2026-12-02.csv`.
- **SPY:** `strategy/v6.6/data/SPY.csv` (Webull, pulled 2026-11-24). A second Webull SPY file, which runs to 25 Nov, gives the same returns.

**Beta to SPY** over the full window: MRVL 3.29, AMD 3.27.

**Inference:** in the recent regime, either name carries much the same risk as the AVGO that was just sold. On 4 Dec intraday, MRVL was down 4.6%, AMD 7.5% and AVGO 7.7%.

## 7. Committee input

**Technical score** (my judgment, not a forecast):
- **MRVL 41/100.** Weekly downtrend, with SMA50 likely to cross below SMA200. Against that, RSI shows a bullish divergence and volume shows some accumulation.
- **AMD 50/100.** The primary uptrend holds above a rising SMA200. Against that, the highs are lower and the rebound came on thin volume.

**Limit of the AI** (`knowledge/ai-limitations.md`): this is past prices and arithmetic. It cannot predict the ten sessions before 18 Dec.

Research and decision support, not financial advice.
