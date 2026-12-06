# MRVL vs AMD: structure, candidate stops, gap risk

**Analyst:** 老詹, Technical Analysis (Dept 5) · **Report date:** 2026-12-04 · **Data as of:** 2026-12-03 US close

**Data:** Webull read-only daily bars, pulled 2026-12-04: 300 sessions, 2025-09-25 → 2026-12-03 (`scratchpad/mrvl_amd/`; SHA-256 `93854c4a…` MRVL, `866408de…` AMD).
- **Checks:** clean, no duplicates, nulls, OHLC errors or non-holiday gaps. The 52-week ranges match Webull's snapshot.

**Method:** pandas.
- Indicators: SMAs on closes; Wilder RSI(14) and ATR(14); MACD 12/26/9.
- Weekly bars end on Friday.
- Shelf: three or more closes within about 1%, cross-checked against Fibonacci levels.

> **3 Dec close:** MRVL 161.45 · AMD 490.43.
> **4 Dec intraday (not a close):** MRVL 154.03 · AMD 453.60.
>
> **Logged: my 2026-07-19 MRVL views were stopped out.**
> - Intermediate-downtrend view: 21 Jul close 207.91, above the 206.26 line.
> - Primary-uptrend view: 6 Nov weekly close 141.20, below the 147.84 line.
>
> I have no prior AMD view.

## 1. Structure (3 Dec)

| | MRVL | AMD |
|---|---|---|
| Weekly | **Downtrend.** Weekly-close high 275.28 (9 Oct), lower than 310.44 (19 Jun). Below the 40-week SMA (194.14). | **Uptrend in correction.** Above the rising 40-week SMA (448.58). Lower highs: 649.42 → 585.30. |
| Daily | +32.0% off the 122.28 close (20 Nov). Higher closing low at 130.93. | Double closing bottom: 404.40 (5 Nov) / 406.03 (25 Nov). Now at resistance. |
| SMA50 · SMA200 | 204.78, falling (price −21.2%) · 191.14, rising (price −15.5%) | 534.46, falling (price −8.2%) · 439.13, rising (price +11.7%) |
| ATR(14) | 14.75 (9.1%) | 40.47 (8.3%) |
| RSI · MACD histogram | 48.6 · +5.43; MACD below zero | 50.7 · +2.35, crossed up on 3 Dec; MACD below zero |
| 52-week high, close / intraday | 316.28 (4 Jun) / 329.73 | 649.42 / 658.52 (6 Oct) |
| Drawdown vs close / intraday high | 3 Dec: −49.0% / −51.0%. 4 Dec intraday: −51.3% / −53.3% | 3 Dec: −24.5% / −25.5%. 4 Dec intraday: −30.2% / −31.1% |

**Verdict (moderate confidence)**
- **MRVL:** downtrend, with a counter-trend rally under way. *Estimate:* SMA50 crosses below SMA200 in about 6 sessions if price holds 154.
- **AMD:** primary uptrend. Intermediate range is 404–585, with lower highs.

**Divergences**
- **MRVL, bullish.**
  - Price made a lower closing low: 122.28 on 20 Nov vs 133.55 on 5 Nov.
  - RSI made a higher one: 27.90 vs 22.65.
  - Up/down-day volume was 1.16× over the last 20 sessions.
- **AMD, bullish but unconfirmed.**
  - RSI rose from 29.75 to 38.01 at equal closing lows.
  - Up/down-day volume was only 0.79×.

## 2. Closing shelves (US$)

| MRVL | Basis | AMD | Basis |
|---|---|---|---|
| R 185.2–196.4 | 38.2% retracement of 286.95→122.28; SMA200 | R 527.7–534.5 | 50% retracement of 649.42→406.03; SMA50 |
| **R 164.5–172.0** | closes 2, 3, 11, 12 Nov | **R 483.9–499.0** | closes 3, 4, 19 Nov; 38.2% retracement |
| S 152.2–154.6 | closes 9, 10 Nov and 1, 2 Dec | S 438.3–458.2 | closes 6, 23 Nov and 2 Dec; SMA200 |
| S 144.7–146.8 | four closes 16–30 Nov; SMA20 | S 424.4–427.8 | closes 20, 27, 30 Nov |
| **S 130.9–133.6** | closes 5, 24, 25 Nov; 78.6% retracement of the rebound | **S 404.4–413.3** | double bottom; 24 Nov close |
| Low | 122.28 close / 117.80 intraday | Low | 370.40 intraday |

## 3. Swing horizon (earliest entry: Mon 21 Dec open — see CRO pre-review §2)

**No setup today in either name.** Both closed on 3 Dec into resistance and gave most of that back intraday on 4 Dec. A setup would need:

| | MRVL | AMD |
|---|---|---|
| Entry zone | **145–155**: a pullback that holds 144.7 on closes, then a close above the prior day's high | **440–460**: a pullback that holds SMA200 / 448, with the same confirmation |
| **Candidate stop** | **Daily close below 130.00 → sell at next US open** | **Daily close below 400.00 → sell at next US open** |
| Basis | Under the 130.9–133.6 shelf and the 130.93 higher low | Under the 404.40 / 406.03 double bottom |
| Distance from mid-zone | −13.3%, 1.36 ATR (1.02–1.69 across the zone); US$20/share | −11.1%, 1.24 ATR (0.99–1.48 across the zone); US$50/share |
| Reward:risk | 1.10 to 171.97; 1.76 to 185.18 | 0.98 to 499.0; 1.69 to 534.46 |

- **Never lowered.** Only 老詹 may raise a stop, by filing a new report. A close below the stop line before entry voids the setup.
- **Not set by ATR.** A 2–2.5 ATR stop would sit at 113–120 (MRVL) / 349–369 (AMD). That is below the lows of the whole move, where the read is already broken.
- **Cost:** the stops are only 1.0–1.7 ATR away, while there were ±4% days on 13 (MRVL) and 15 (AMD) of the last 20 sessions. The risk of a whipsaw is high.
- **Confidence:** moderate on the levels, low on direction. Re-check ATR on the 17 Dec close.

## 4. Long-term horizon (weekly close)

| | MRVL | AMD |
|---|---|---|
| **Invalidation** | **Weekly close below 120.00** | **Weekly close below 365.00** |
| Basis | Under the 122.28 weekly closing low; more than 80% of the Feb–Jun rally (73.66 → 316.28) gone | 61.8% retracement of the Mar–Oct rally (190.95 → 649.42) = 366.09; under the 370.40 low; back at the pre-breakout 1 May weekly close (360.54) |
| Distance | −25.7% from 3 Dec (1.11 weekly ATR); −22.1% from 4 Dec intraday | −25.6% from 3 Dec (1.60 weekly ATR); −19.5% from 4 Dec intraday |

**AMD early warning (not an invalidation):** a weekly close below 420, which breaks the weekly-close shelf around 424.

## 5. Gap risk

| | MRVL | AMD |
|---|---|---|
| Largest 1-day fall | −16.74% (5 Jun 2026); −16.43% (5 Nov) | −17.31% (4 Feb 2026); −17.26% (5 Nov) |
| Largest 2-day fall | −22.34% (3→5 Nov) | −20.49% (3→5 Feb); −19.95% (18→20 Nov) |
| Largest gap-down open | −11.38% (29 Oct) | −11.20% (4 Feb) |
| Stated earnings print | 1 Dec +6.03%. 2 Dec: open −5.84%, low −6.29%, close +0.16% | 3 Nov +3.65%. 4 Nov: open +0.28%, low −1.53%, close +1.01% |

- **Reaction timing** (the session after the print) is my inference.
- **AMD's 5 Nov −17.26%** came two sessions after its print. MRVL (−16.43%), AVGO (−10.43%) and SPY (−4.41%) fell the same day, so it was a common move, not a reaction to the print.
- **Unverified earnings candidates** (2× volume or more):
  - MRVL: 3 Dec 2025 +7.87%; 6 Mar 2026 +18.35%; 28 Aug 2026 −10.28%.
  - AMD: 4 Feb 2026 −17.31%; 6 May 2026 +18.61%.
- **A close-basis stop does not protect against gaps.**

## 6. Correlation (daily simple returns)

| Pair | Full | Last 60 | Last 20 | Window |
|---|---|---|---|---|
| MRVL–AMD | 0.61 | 0.84 | 0.86 | 26 Sep 2025 → 3 Dec 2026 |
| MRVL–AVGO | 0.57 | 0.75 | 0.79 | → 2 Dec |
| AMD–AVGO | 0.58 | 0.86 | **0.90** | → 2 Dec |
| MRVL–SPY | 0.58 | 0.75 | 0.80 | → 23 Nov |
| AMD–SPY | 0.63 | 0.75 | 0.80 | → 23 Nov |

- **Data:** AVGO from `scratchpad/avgo/AVGO_daily_webull_2026-12-02.csv`; SPY from `strategy/v6.6/data/SPY.csv` (Webull).
- **Beta to SPY:** MRVL 3.29, AMD 3.27.
- **Inference:** either name carries much the same risk as the AVGO just sold. On 4 Dec intraday: MRVL −4.6%, AMD −7.5%, AVGO −7.7%.

## 7. Committee input

**Technical score (judgment)**
- **MRVL: 41/100.** Weekly downtrend; RSI divergence.
- **AMD: 50/100.** Primary uptrend; lower highs and a rebound on thin volume.

**Limit** (`knowledge/ai-limitations.md`): this is past prices and arithmetic, not a prediction.

Research and decision support, not financial advice.

---

**Correction 2026-12-06 (CEO, per Ai 管理層 audit `reports/committee/2026-12-04-mrvl-amd-research-audit.md`):** the earliest entry is set by the CRO, not here. E-2 ends at the 18 Dec close because MU reports on 17 Dec after the close, so the earliest entry is **Mon 21 Dec, 09:30 ET** (`reports/risk/2026-12-04-mrvl-amd-cro-prereview.md` §2). An 18 Dec close can still serve as a confirmation close. Final 4 Dec closes (Webull read-only, pulled 6 Dec): MRVL 151.91, AMD 451.14. MRVL closed just below the 152.2 shelf, inside the 145–155 zone.
