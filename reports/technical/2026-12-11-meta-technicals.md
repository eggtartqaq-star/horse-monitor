# META: technicals for a long-term entry (`/analyze` stage)

**Analyst:** 老詹 (Dept 5) · **Report date:** 2026-12-11 · **Data as of:** 10 Dec US close · **Prior META view:** none.

> **Last close: 649.34 (10 Dec).** 11 Dec intraday about 664 is **not a close** and sets no level.

**Data:** `reports/equity/models/2026-12-11-meta/{META,SPY}_daily_webull_2026-12-11.csv`. Webull read-only, 500 sessions (12 Dec 2024 → 10 Dec 2026).
- Clean; matches `datapack.md`; no second source. Wilder RSI/ATR(14), MACD 12/26/9, weeks end Friday (this week is partial, to 10 Dec).

## 1. Structure

**Weekly: RANGE. Daily: a young uptrend under resistance.** Confidence: moderate.
- **Weekly:** a two-year range, with weekly closes from 499.06 (Apr 2025) to 782.05 (Aug 2025).
  - The Sep 2026 peak (779.82) stopped short of 793.02 (Aug 2025).
  - The Nov low (558.68) is above March's (519.37).
- **Daily:** since 20 Nov, both closing highs and closing lows have risen. Price sits on the 50% retracement of the Mar–Sep rally (649.59).

| Measure | Value |
|---|---|
| SMA50 | 655.27, falling. Price is −0.91% |
| SMA200 | 626.69, flat. Price is +3.61%; the 4 Dec close slipped 0.13% under it, then recovered |
| 40-week SMA | 620.36, flat. Price is +4.67% |
| ATR(14) | 24.93 (3.84%) · weekly 56.65 |
| Drawdown from 779.82 | **−16.73%** (−14.85% at 664) |

**Resistance:**
- 650.60–660.62 (closes), with the SMA50 inside the zone.
- 669.25, the 50% retracement of the fall. The 10 Dec high of 673.42 was rejected.
- **681.07–689.68**, the unfilled 22 Oct gap.
- 694.25–697.52, then 777.59.

**Support:**
- **618.86–627.51:** the 3–4 Dec closes, SMA200, SMA20, the 40-week SMA and the 61.8% retracement.
- **605.08–614.99:** six closes.
- 589.82, then 560.84, then 519.37.

## 2. Long-term invalidation

> **A weekly (Friday) close below 555.00.**

- **Basis:** below the 20 Nov low (558.68), the decline's lowest weekly close (560.84) and the 78.6% retracement (575.10). November would then not be the turn.
- **Distance:** −14.53% from the last close, which is 1.67 weekly ATRs.

## 3. Daily close-basis stop

> **META daily close below US$600.00 → sell at the next US open.**
> - Only the 16:00 ET close counts. The Owner executes by hand at 09:30 ET (22:30 HKT).
> - **Never lowered. Only 老詹 may raise it**, by filing a new dated report.
> - It applies to positions opened from 21 Dec. A close below 600 before that voids this read.

- **Basis:** 600 sits under the 605–615 shelf and the whole support cluster.
- **Distance:** −7.60% from the 10 Dec close (1.98 ATR). From 664 it would be −9.64% (*estimate*).
- **Why not tighter:** 615 is only 1.4 ATR away, so ordinary daily swings would trigger it.
- **Confidence:** moderate on the level, low on direction.

## 4. Indicators

- **RSI 54.0, neutral.** No divergence: RSI made a lower low on 20 Nov (30.27), which confirms the price low.
- **MACD 2.63** against a signal of −3.58. It crossed up on 27 Nov and went above zero on 8 Dec.
- **Bullish MACD divergence, logged:** price closed lower on 20 Nov (560.84 vs 605.08) while MACD made a higher low (−19.87 vs −23.66).
- **Weekly** MACD is still below its signal. The bounce averaged 14.7M shares a day, against 22.3M in the decline.
- **SPY** is 4.04% below its SMA200. Beta is 1.32.

## 5. Gap risk

| Worst fall | Move | Session |
|---|---|---|
| 1-day | −11.33% | 30 Oct 2025 |
| 2-day | −13.75% | 30–31 Oct 2025 |
| Calendar week | −12.60% | week to 20 Nov 2026 |

**Earnings reactions.** Report dates come from `webull/META_is_q.json`. Which session carried the reaction is my inference from the gap and the volume.

| Report | Session | Gap | Close | Vol × 20d |
|---|---|---|---|---|
| Jan 2025 | 30 Jan | +3.01% | +1.55% | 2.08 |
| Apr 2025 | 1 May | +7.85% | +4.23% | 1.42 |
| Jul 2025 | 31 Jul | +11.51% | +11.25% | 3.52 |
| Oct 2025 | 30 Oct | −10.98% | −11.33% | 7.19 |
| Jan 2026 | 29 Jan | +10.27% | +10.40% | 4.01 |
| Apr 2026 | 30 Apr | −7.44% | −8.55% | 3.68 |
| Jul 2026 | 30 Jul | −10.18% | −7.95% | 2.22 |
| Oct 2026 | 22 Oct | −3.04% | −6.98% | 2.08 |

- **3 of the 8 reaction closes fell further than the stop distance (7.60%).**
- The next report is *estimated* for late January 2027.
- A −10.98% gap from any close below 674 would open under 600. **A close-basis stop does not protect against gaps.**

## 6. For Zac (location only)

- **Risk per share to the stop:** 49.34. Reward to risk is 0.64 to 681.07 and 2.60 to 777.59.
- **Location:** price is mid-range, under resistance. The 619–628 cluster is the better location, but from there the stop is only about 1 ATR away.
- **Raising the stop (indicative only):** a weekly close above 697.52 would make 625 the candidate.
- **Next review:** after the 18 Dec close.

## 7. Technical-location score: **51 / 100**

| Component | Score |
|---|---|
| Weekly trend | 12/25 |
| Daily trend | 14/25 |
| Momentum | 12/20 |
| Volume | 8/15 |
| Location (mid-range, earnings ahead, SPY gate) | 5/15 |

These are past prices and arithmetic, not a forecast (`knowledge/ai-limitations.md`).

Research and decision support, not financial advice.
