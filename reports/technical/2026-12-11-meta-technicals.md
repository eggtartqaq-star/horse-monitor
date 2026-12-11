# META: technicals for a long-term entry (`/analyze` stage)

**Analyst:** 老詹, Technical Analysis (Dept 5) · **Report date:** 2026-12-11 · **Data as of:** 2026-12-10 US close · **Prior META view from me:** none.

> **Last close: META 649.34 (10 Dec).** 11 Dec intraday about 664 (`datapack.md`) is **not a close** and sets no level.

**Data:** `reports/equity/models/2026-12-11-meta/{META,SPY}_daily_webull_2026-12-11.csv`. These are Webull read-only bars, 500 sessions, 12 Dec 2024 → 10 Dec 2026. SHA-256 `5443c0b6…f724` / `866372dc…4145`.
- **Checks:** no duplicates, nulls or OHLC errors, and the 21 missing weekdays are all market closures. The 10 Dec close and the 519.37–779.82 range match `datapack.md`. There is no second source.
- **Format:** rows to 17 Sep 2026 carry 6 decimals, probably a dividend back-adjustment (*inference*).
- **Method:** pandas. Wilder RSI and ATR (14); MACD 12/26/9. Weeks end Friday, and the current week is partial, to 10 Dec.

## 1. Structure

**Verdict: RANGE on the weekly chart. On the daily chart, a young uptrend sitting under resistance.** Confidence: moderate.
- **Weekly:** a two-year range, with weekly closes from 499.06 (Apr 2025) to 782.05 (Aug 2025). The Sep 2026 peak (779.82) stopped below the Aug 2025 high (793.02). The Nov low (558.68) is a higher low than March's (519.37).
- **Daily:** since 20 Nov, closing highs have risen (641.69 → 647.97 → 660.62), and so have closing lows (589.82 → 625.70). Price sits on the 50% retracement of the Mar–Sep rally (649.59).

| Measure (10 Dec) | Value |
|---|---|
| SMA50 | 655.27. Price is −0.91%; the SMA fell 2.55% in 10 sessions |
| SMA200 | 626.69, flat. Price is +3.61%; the 4 Dec close (625.70) tested it and held |
| 40-week SMA | 620.36, flat (−0.54% over 5 weeks). Price is +4.67% |
| SMA50 vs SMA200 | Golden cross on 6 Oct 2026; the gap has narrowed to 4.6% |
| ATR(14) | 24.93 (3.84%) daily · 56.65 (8.7%) weekly |
| Drawdown from 779.82 (24 Sep) | **−16.73%**; −14.85% at 664 intraday |

**Closing resistance:**
- 650.60–660.62 (7–9 Dec), with the SMA50 inside it.
- 669.25, the 50% retracement of the 779.82 → 558.68 fall. On 10 Dec price traded to 673.42, was rejected and closed at 649.34.
- **681.07–689.68**, the unfilled 22 Oct earnings gap.
- 694.25–697.52 (20–21 Oct closes); 777.59 (closing high).

**Closing support:**
- **618.86–627.51 cluster:** the 3–4 Dec closes, SMA200, SMA20 (625.15), the 40-week SMA and the 61.8% retracement.
- **605.08–614.99:** six closes, 28 Oct–25 Nov.
- 589.82–597.60, then 560.84 (20 Nov close), then 519.37 (52-week low).

## 2. Long-term invalidation (weekly close)

> **A Friday close below 555.00 invalidates the long-term read.**

- **Basis:** this is under the 20 Nov low (558.68), under the leg's lowest weekly close (560.84) and under the 78.6% retracement (575.10). A close there means November was not the turn, the Mar–Sep rally is fully given back, and only 519.37 stands above the 2025 floor (477.49).
- **Distance:** −14.53% from 649.34, or 1.67 weekly ATRs.

## 3. Daily close-basis stop

> **META daily close below US$600.00 → sell at the next US open.**
> - Only the 16:00 ET close counts. The Owner executes by hand at 09:30 ET (22:30 HKT).
> - **Never lowered. Only 老詹 may raise it,** by filing a new dated report.
> - It applies to any position opened on or after 21 Dec. A close below 600 before then voids this read, and a new report is needed.
> - **Confidence:** moderate on the level, low on direction.

- **Basis:** 600 is under the 605–615 shelf and the whole 619–628 cluster. Below it, the next closing levels are 589.82 and then 560.84.
- **Distance:** −7.60% from 649.34 (1.98 ATR, at the low end of the house 2–2.5 ATR band). From 664 it would be −9.64% (2.57 ATR); *estimate*, because 664 is not a close.
- **Why not tighter:** 615–618 is 1.3–1.4 ATR away, which would whipsaw in a stock with a 3.8% ATR.

## 4. Indicators and divergences

- **RSI(14) 54.0, neutral.** There is no RSI divergence at the low. RSI made a lower low (30.27 on 20 Nov vs 30.69 on 28 Oct), which confirms the price low.
- **MACD 2.63 vs signal −3.58,** histogram +6.22. It crossed its signal on 27 Nov and went above zero on 8 Dec. The histogram has eased since 8 Dec (7.19).
- **Bullish MACD divergence (logged):** the 20 Nov closing low (560.84) was below 5 Nov's (605.08), but MACD made a higher low (−19.87 vs −23.66). This supports the turn. It does not lift the weekly chart out of its range.
- **Weekly:** RSI 51.8. MACD is 1.48, below its signal of 4.74, but the gap is narrowing.
- **Volume:** up-day volume is 1.19× down-day volume over 20 sessions. The bounce averaged 14.7M a day, against 22.3M during the decline.
- **Market:** SPY closed at 703.50, **4.04% below its SMA200** (733.13), and has been below it since 4 Dec. Beta is 1.32 (`datapack.md`).

## 5. Gap risk

| Worst fall | Move | Session(s) |
|---|---|---|
| 1-day | −11.33% (gap −10.98%) | 30 Oct 2025 |
| 2-day | −13.75% | 30–31 Oct 2025 |
| Calendar week | −12.60% | week to Fri 20 Nov 2026 |
| 5-session | −16.52% | 29 Oct–4 Nov 2025 |

The report dates are the `publish_date` values in `webull/META_is_q.json`. **Which session reacted is my inference** from the gap and the volume.

| Report | Reaction | Gap | Intraday low | Close | Vol × 20d |
|---|---|---|---|---|---|
| Jan 2025 | 30 Jan | +3.01% | −0.06% | +1.55% | 2.08 |
| Apr 2025 | 1 May | +7.85% | +3.92% | +4.23% | 1.42 |
| Jul 2025 | 31 Jul | +11.51% | +10.11% | +11.25% | 3.52 |
| Oct 2025 | 30 Oct | −10.98% | −13.50% | −11.33% | 7.19 |
| Jan 2026 | 29 Jan | +10.27% | +6.55% | +10.40% | 4.01 |
| Apr 2026 | 30 Apr | −7.44% | −10.33% | −8.55% | 3.68 |
| Jul 2026 | 30 Jul | −10.18% | −10.44% | −7.95% | 2.22 |
| Oct 2026 | 22 Oct | −3.04% | −8.29% | −6.98% | 2.08 |

- The average absolute reaction was 7.78%. The last three were all falls.
- **3 of the 8 reaction closes fell further than the 7.60% to the stop.**
- The next print is estimated for late January 2027. A gap like 30 Oct 2025's, from any close below 674.0, would open under 600. **A close-basis stop does not protect against a gap.**

## 6. For Zac (location only, not advice)

- **Risk per share to the stop:** 49.34 from 649.34; about 64 from 664 (*estimate*).
- **Reward to risk** from 649.34: 0.64 to the gap at 681.07; 2.60 to 777.59.
- **Location:** 649–664 is the middle of the range, under resistance at 655–690. The 619–628 cluster is the better technical location, but from there the stop is only 0.8–1.1 ATR away.
- **Indicative only, not in force:** a weekly close above 697.52, which fills the gap, would make 625 the candidate for a raised stop.
- **Review:** after the 18 Dec close, before 21 Dec.

## 7. Technical-location score: **51 / 100** (committee input)

| Component | Score |
|---|---|
| Primary trend (weekly range, flat 40-week SMA, higher low) | 12/25 |
| Intermediate trend (higher highs and lows; below a falling SMA50) | 14/25 |
| Momentum (MACD divergence; RSI neutral) | 12/20 |
| Volume (bounce on lighter volume) | 8/15 |
| Location / reward to risk (mid-range, earnings ahead, SPY gate closed) | 5/15 |

These are past prices and arithmetic, not a forecast (`knowledge/ai-limitations.md`).

Research and decision support, not financial advice.
