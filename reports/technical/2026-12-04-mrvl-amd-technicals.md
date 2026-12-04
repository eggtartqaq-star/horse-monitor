# MRVL vs AMD: structure, candidate stops, gap risk

**Analyst:** 老詹, Technical Analysis (Dept 5) · **Report date:** 2026-12-04 · **Data as of:** 2026-12-03 US close

**Data.** Webull read-only daily bars, pulled 2026-12-04: 300 sessions, 2025-09-25 → 2026-12-03 (`scratchpad/mrvl_amd/MRVL_…csv` SHA-256 `93854c4a…`, `AMD_…csv` `866408de…`).
- **Checks:** no duplicates, nulls, OHLC violations or non-holiday gaps. The 52-week intraday ranges match Webull's snapshot.
- **Method:** pandas. SMAs on closes; Wilder RSI(14) and ATR(14); MACD 12/26/9.
  - Weekly bars end on Friday; the 3 Dec week is incomplete.
  - A shelf is three or more closes within about 1% of each other, checked against Fibonacci levels.
  - "52-week" means the last 252 sessions.

> **3 Dec close: MRVL 161.45 · AMD 490.43.** 4 Dec intraday, **not a close**: MRVL 154.03, AMD 453.60.
>
> **Logged: two of my 2026-07-19 MRVL calls were stopped out.**
> - Intermediate-downtrend view: 21 Jul, close 207.91, above the 206.26 line.
> - Primary-uptrend view: weekly close 141.20 on 6 Nov, below the 147.84 line.
>
> I had no earlier AMD view.

## 1. Structure (3 Dec)

| | MRVL | AMD |
|---|---|---|
| Weekly | **Downtrend.** Lower weekly-close high: 275.28 (9 Oct) vs 310.44 (19 Jun). Low 122.28 (20 Nov). Below the 40-week SMA, 194.14. | **Uptrend in correction.** Above the rising 40-week SMA, 448.58. Lower highs: 649.42 (6 Oct) → 585.30 (12 Nov). |
| Daily | Counter-trend rebound, +32.0% off the 122.28 close. Higher closing low 130.93 (25 Nov). | Rebound off a double closing bottom: 404.40 (5 Nov) / 406.03 (25 Nov). Now at resistance. |
| SMA50 · SMA200 | 204.78 falling (price −21.2%) · 191.14 rising (price −15.5%) | 534.46 falling (price −8.2%) · 439.13 rising (price +11.7%) |
| SMA50 crosses below SMA200 | *Estimate:* about 6 sessions away if price holds 154 | *Estimate:* about 25 sessions away |
| ATR(14) | 14.75 (9.1%) | 40.47 (8.3%) |
| RSI · MACD histogram | 48.6 · +5.43, positive since 25 Nov; MACD below zero | 50.7 · +2.35, crossed up 3 Dec; MACD below zero |
| 52-week high (close / intraday) | 316.28 (4 Jun) / 329.73 (18 Jun) | 649.42 / 658.52 (6 Oct) |
| Drawdown from those highs | 3 Dec −49.0% / −51.0% · 4 Dec intraday −51.3% / −53.3% | 3 Dec −24.5% / −25.5% · 4 Dec intraday −30.2% / −31.1% |

**Verdict** (confidence moderate):
- **MRVL:** downtrend, with a counter-trend rally inside it.
- **AMD:** primary uptrend, in an intermediate range of 404–585 with lower highs.

**Divergences:**
- **MRVL, bullish.**
  - **RSI:** price closed lower on 20 Nov (122.28) than on 5 Nov (133.55), but RSI was higher (27.90 vs 22.65).
  - **MACD:** it held above its −26.83 trough.
  - **Volume:** up-day volume ran 1.16× down-day volume over the last 20 sessions.
- **AMD, bullish but unconfirmed.**
  - **RSI:** it rose from 29.75 to 38.01 between two near-equal closing lows.
  - **Volume:** it did not confirm. Up-day volume ran 0.79× down-day volume, and the rebound days traded about 0.5–0.6× the 20-day average.

## 2. Closing shelves (US$)

| MRVL | Basis | AMD | Basis |
|---|---|---|---|
| R 185.2–196.4 | 38.2% retracement of 286.95→122.28; SMA200 | R 527.7–534.5 | 50% retracement of 649.42→406.03; SMA50 |
| **R 164.5–172.0** | Closes on 2, 3, 11, 12 Nov | **R 483.9–499.0** | Closes on 3, 4, 19 Nov; 38.2% retracement |
| S 152.2–154.6 | Closes on 9, 10 Nov and 1, 2 Dec | S 438.3–458.2 | Closes on 6, 23 Nov and 2 Dec; SMA200 |
| S 144.7–146.8 | Four closes, 16–30 Nov; SMA20 | S 424.4–427.8 | Closes on 20, 27, 30 Nov |
| **S 130.9–133.6** | Closes on 5, 24, 25 Nov; 78.6% retracement of the rebound | **S 404.4–413.3** | Double bottom; close on 24 Nov |
| Low | 122.28 close / 117.80 intraday | Low | 370.40 intraday |

## 3. Swing horizon (earliest entry 18 Dec)

**No setup today in either name.** Both closed 3 Dec into resistance, and the 4 Dec intraday trade has already given most of that back. A setup would need:

| | MRVL | AMD |
|---|---|---|
| Entry zone | **145–155**: a pullback that holds 144.7 on closes | **440–460**: a pullback that holds SMA200 and the 448–458 shelf |
| Confirmation | A close above the prior day's high | The same, with the MACD histogram still positive |
| **Candidate stop** | **Daily close below 130.00 → sell at the next US open** | **Daily close below 400.00 → sell at the next US open** |
| Basis | Under the 130.9–133.6 shelf and the 130.93 higher low | Under the 404.40 / 406.03 double bottom |
| Distance from mid-zone | −13.3%, 1.36 ATR (1.02–1.69 across the zone), US$20 per share | −11.1%, 1.24 ATR (0.99–1.48 across the zone), US$50 per share |
| Reward:risk | 1.10 to 171.97; 1.76 to 185.18 | 0.98 to 499.0; 1.69 to 534.46 |

- **The lines are never lowered.** Only 老詹 may raise them, by a new dated report. A close below the line before entry voids the setup.
- **The stops follow structure, not a fixed ATR multiple.** A stop at 2–2.5 ATR would sit at 113–120 for MRVL and 349–369 for AMD, below the lows of the whole move.
- **The cost of that choice:** at 1.0–1.7 ATR, the stops are inside the usual 2–2.5 ATR band. The last 20 sessions held 13 days of ±4% or more for MRVL and 15 for AMD, so the risk of a whipsaw exit is high.
- **Confidence:** moderate on the level, low on direction. Re-check ATR on the 17 Dec close.

## 4. Long-term horizon (weekly-close basis)

| | MRVL | AMD |
|---|---|---|
| **Invalidation** | **Weekly close below 120.00** | **Weekly close below 365.00** |
| Basis | Under the 122.28 weekly closing low. At that level, more than 80% of the Feb–Jun rally (73.66 → 316.28) is given back. | 61.8% retracement of the Mar–Oct rally (190.95 → 649.42) is 366.09. Also under the 370.40 correction low and back at the 1 May weekly close (360.54), before the May breakout. |
| Distance | 3 Dec: −25.7%, 1.11 weekly ATR. 4 Dec intraday: −22.1%. | 3 Dec: −25.6%, 1.60 weekly ATR. 4 Dec intraday: −19.5%. |

**AMD early warning, not an invalidation:** a weekly close below 420, which breaks the weekly-close shelf near 424 (15 May, 20 Nov, 27 Nov).

## 5. Gap risk

| | MRVL | AMD |
|---|---|---|
| Largest one-day fall | −16.74% (5 Jun 2026); −16.43% (5 Nov) | −17.31% (4 Feb 2026); −17.26% (5 Nov) |
| Largest two-day fall | −22.34% (3→5 Nov) | −20.49% (3→5 Feb); −19.95% (18→20 Nov) |
| Largest gap-down open | −11.38% (29 Oct) | −11.20% (4 Feb) |
| Stated earnings print | **1 Dec:** +6.03%. 2 Dec: open −5.84%, low −6.29%, close +0.16%. | **3 Nov:** +3.65%. 4 Nov: open +0.28%, low −1.53%, close +1.01%. |

- **Reaction sessions.** Treating the next session as the reaction is my inference.
- **AMD's 5 Nov fall (−17.26%).** It came two sessions after the print. On the same day MRVL fell 16.43%, AVGO 10.43% and SPY 4.41%, so it was a common move. The file does not tie it to the print.
- **Unverified earnings candidates** (2× volume or more):
  - MRVL: 3 Dec 2025 +7.87%; 6 Mar 2026 +18.35%; 28 Aug 2026 −10.28%.
  - AMD: 4 Feb 2026 −17.31%; 6 May 2026 +18.61%.
- **A close-basis stop does not protect against gaps.**

## 6. Correlation (daily simple returns)

| Pair | Full window | Last 60 | Last 20 | Window |
|---|---|---|---|---|
| MRVL–AMD | 0.61 | 0.84 | 0.86 | 26 Sep 2025 → 3 Dec 2026 |
| MRVL–AVGO | 0.57 | 0.75 | 0.79 | → 2 Dec 2026 |
| AMD–AVGO | 0.58 | 0.86 | **0.90** | → 2 Dec 2026 |
| MRVL–SPY | 0.58 | 0.75 | 0.80 | → 23 Nov 2026 |
| AMD–SPY | 0.63 | 0.75 | 0.80 | → 23 Nov 2026 |

- **Sources:** AVGO from `scratchpad/avgo/AVGO_daily_webull_2026-12-02.csv`; SPY from `strategy/v6.6/data/SPY.csv` (Webull, pulled 24 Nov).
- **Beta vs SPY, full window:** MRVL 3.29, AMD 3.27.
- **Inference:** either name now carries much the same risk as the AVGO just sold. On 4 Dec intraday, MRVL fell 4.6%, AMD 7.5% and AVGO 7.7%.

## 7. Committee input

**Technical score (judgment):**
- **MRVL 41/100.** Weekly downtrend, with a bearish SMA crossover likely. Against that: RSI divergence and some accumulation.
- **AMD 50/100.** Primary uptrend intact. Against that: lower highs and a thin-volume rebound.

**Limit** (`knowledge/ai-limitations.md`): these are past prices and arithmetic. They do not predict the sessions before 18 Dec.

Research and decision support, not financial advice.
