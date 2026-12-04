# MRVL vs AMD: structure, candidate stops, gap risk

**Analyst:** 老詹, Technical Analysis (Dept 5) · **Report date:** 2026-12-04 · **Data as of:** 2026-12-03 US close

**Data.** Webull read-only daily bars, pulled 2026-12-04. 300 sessions, 2025-09-25 → 2026-12-03 (`scratchpad/mrvl_amd/`; SHA-256 `93854c4a…` MRVL, `866408de…` AMD).
- **Checks:** no duplicates, nulls, OHLC errors or non-holiday gaps. The 52-week intraday ranges match Webull's snapshot.
- **Method:** pandas.
  - SMAs on closes; RSI(14) and ATR(14) with Wilder smoothing; MACD 12/26/9.
  - Weekly bars end on Friday.
  - A shelf is three or more closes within about 1% of each other, cross-checked against Fibonacci levels.

> **3 Dec close: MRVL 161.45 · AMD 490.43.** 4 Dec intraday (**not a close**): MRVL 154.03 · AMD 453.60.
>
> **Logged: my 2026-07-19 MRVL calls were stopped out.**
> - Intermediate-downtrend view: invalidated 21 Jul, close 207.91 vs line 206.26.
> - Primary-uptrend view: invalidated by the 6 Nov weekly close, 141.20 vs line 147.84.
>
> I had no prior AMD view.

## 1. Structure (3 Dec)

| | MRVL | AMD |
|---|---|---|
| Weekly | **Downtrend.** Lower weekly-close high: 275.28 (9 Oct) vs 310.44 (19 Jun). Below the 40-week SMA (194.14). | **Uptrend in correction.** Above the rising 40-week SMA (448.58). Lower highs: 649.42 → 585.30. |
| Daily | Rebound of +32.0% off the 122.28 close (20 Nov). Higher closing low: 130.93. | Rebound off a double closing bottom: 404.40 (5 Nov) and 406.03 (25 Nov). Now at resistance. |
| SMA50 · SMA200 | 204.78, falling (price −21.2%) · 191.14, rising (price −15.5%) | 534.46, falling (price −8.2%) · 439.13, rising (price +11.7%) |
| ATR(14) | 14.75 (9.1%) | 40.47 (8.3%) |
| RSI · MACD histogram | 48.6 · +5.43, positive since 25 Nov, MACD still below zero | 50.7 · +2.35, crossed up 3 Dec, MACD still below zero |
| 52-week high | 316.28 close (4 Jun) / 329.73 intraday | 649.42 close / 658.52 intraday (6 Oct) |
| Drawdown, close / intraday high | 3 Dec: −49.0% / −51.0%. 4 Dec intraday: −51.3% / −53.3% | 3 Dec: −24.5% / −25.5%. 4 Dec intraday: −30.2% / −31.1% |

**Verdict** (moderate confidence):
- **MRVL:** in a downtrend, with a counter-trend rally under way. *Estimate:* SMA50 falls below SMA200 in about 6 sessions if price holds 154.
- **AMD:** primary uptrend; the intermediate trend is a 404–585 range with lower highs.

**Divergences.**
- **MRVL, bullish.**
  - RSI: 20 Nov close 122.28 < 5 Nov close 133.55, but RSI 27.90 > 22.65. MACD held above its −26.83 trough.
  - Up/down-day volume over 20 sessions: 1.16×.
- **AMD, bullish but unconfirmed.**
  - RSI rose from 29.75 to 38.01 across equal closing lows.
  - Up/down-day volume: 0.79×. Rebound days ran at about 0.5–0.6× average volume.

## 2. Closing shelves (US$)

| MRVL | Basis | AMD | Basis |
|---|---|---|---|
| R 185.2–196.4 | 38.2% retracement of 286.95→122.28; SMA200 | R 527.7–534.5 | 50% retracement of 649.42→406.03; SMA50 |
| **R 164.5–172.0** | closes 2, 3, 11, 12 Nov | **R 483.9–499.0** | closes 3, 4, 19 Nov; 38.2% retracement |
| S 152.2–154.6 | closes 9, 10 Nov and 1, 2 Dec | S 438.3–458.2 | closes 6, 23 Nov and 2 Dec; SMA200 |
| S 144.7–146.8 | four closes 16–30 Nov; SMA20 | S 424.4–427.8 | closes 20, 27, 30 Nov |
| **S 130.9–133.6** | closes 5, 24, 25 Nov; 78.6% retracement of the rebound | **S 404.4–413.3** | double bottom; 24 Nov close |
| Low | 122.28 close / 117.80 intraday | Low | 370.40 intraday |

## 3. Swing horizon (entry no earlier than 18 Dec)

**No setup today in either name.** Both closed on 3 Dec into resistance and gave most of that back intraday on 4 Dec. A setup would need:

| | MRVL | AMD |
|---|---|---|
| Entry zone | **145–155**: a pullback that holds 144.7 on closes, then a close above the prior day's high | **440–460**: a pullback that holds SMA200 and 448, then the same confirmation |
| **Candidate stop** | **Daily close below 130.00 → sell at the next US open** | **Daily close below 400.00 → sell at the next US open** |
| Basis | below the 130.9–133.6 shelf and the 130.93 higher low | below the 404.40 / 406.03 double bottom |
| Distance from mid-zone | −13.3%, or 1.36 ATR (1.02–1.69 across the zone); US$20/share | −11.1%, or 1.24 ATR (0.99–1.48 across the zone); US$50/share |
| Reward:risk | 1.10 to 171.97; 1.76 to 185.18 | 0.98 to 499.0; 1.69 to 534.46 |

- **The lines are never lowered.** Only 老詹 may raise them, by filing a new report. A close below a line before entry voids that setup.
- **Why not 2–2.5 ATR.** That would put the stop at 113–120 (MRVL) or 349–369 (AMD), below the lows of the whole move, where the read is already broken.
- **What the tighter stop costs.** The structural stops sit 1.0–1.7 ATR away. Moves of ±4% or more came on 13 of the last 20 sessions for MRVL and 15 for AMD, so the stop could be hit by noise rather than a real break (whipsaw risk).
- **Confidence:** moderate on the level, low on direction. Re-check ATR on the 17 Dec close.

## 4. Long-term horizon (weekly close)

| | MRVL | AMD |
|---|---|---|
| **Invalidation** | **Weekly close below 120.00** | **Weekly close below 365.00** |
| Basis | Below the 122.28 weekly closing low. More than 80% of the Feb–Jun rally (73.66 → 316.28) would be given back. | 61.8% retracement of the Mar–Oct rally (190.95 → 649.42) = 366.09. Below the 370.40 low, and back at the 1 May weekly close (360.54), before the May breakout. |
| Distance | −25.7% from the 3 Dec close (1.11 weekly ATR); −22.1% from 4 Dec intraday | −25.6% from the 3 Dec close (1.60 weekly ATR); −19.5% from 4 Dec intraday |

**AMD early warning, not an invalidation:** a weekly close below 420, which would break the weekly-close shelf at about 424.

## 5. Gap risk

| | MRVL | AMD |
|---|---|---|
| Largest one-day fall | −16.74% (5 Jun 2026); −16.43% (5 Nov) | −17.31% (4 Feb 2026); −17.26% (5 Nov) |
| Largest two-day fall | −22.34% (3→5 Nov) | −20.49% (3→5 Feb); −19.95% (18→20 Nov) |
| Largest gap-down open | −11.38% (29 Oct) | −11.20% (4 Feb) |
| Stated earnings print | 1 Dec +6.03%. 2 Dec: opened −5.84%, low −6.29%, closed +0.16% | 3 Nov +3.65%. 4 Nov: opened +0.28%, low −1.53%, closed +1.01% |

- I infer that the earnings reaction came in the session after each print; I have not seen the report times.
- **AMD's −17.26% on 5 Nov** came two sessions after its print. On the same day MRVL fell 16.43%, AVGO 10.43% and SPY 4.41%. That points to a market-wide move, not a reaction to the print.
- **Unverified earnings candidates** (sessions on at least 2× normal volume):
  - MRVL: 3 Dec 2025 +7.87%; 6 Mar 2026 +18.35%; 28 Aug 2026 −10.28%.
  - AMD: 4 Feb 2026 −17.31%; 6 May 2026 +18.61%.
- A close-basis stop does not protect against a gap.

## 6. Correlation (daily simple returns)

| Pair | Full | Last 60 | Last 20 | Window |
|---|---|---|---|---|
| MRVL–AMD | 0.61 | 0.84 | 0.86 | 26 Sep 2025 → 3 Dec 2026 |
| MRVL–AVGO | 0.57 | 0.75 | 0.79 | → 2 Dec |
| AMD–AVGO | 0.58 | 0.86 | **0.90** | → 2 Dec |
| MRVL–SPY | 0.58 | 0.75 | 0.80 | → 23 Nov |
| AMD–SPY | 0.63 | 0.75 | 0.80 | → 23 Nov |

- **Sources.** AVGO: `scratchpad/avgo/AVGO_daily_webull_2026-12-02.csv`. SPY: `strategy/v6.6/data/SPY.csv` (Webull).
- **Beta to SPY:** MRVL 3.29, AMD 3.27.
- **Inference:** either name carries much the same risk as the AVGO just sold. On 4 Dec intraday, MRVL was −4.6%, AMD −7.5% and AVGO −7.7%.

## 7. Committee input

**Technical score (judgment):**
- **MRVL: 41/100.** Weekly downtrend. Partly offset by the RSI divergence and mild accumulation.
- **AMD: 50/100.** Primary uptrend still intact. Held back by lower highs and a rebound on thin volume.

**Limit** (`knowledge/ai-limitations.md`): this is past prices and arithmetic, not a prediction.

Research and decision support, not financial advice.
