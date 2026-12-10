# INTU, MDT, WFC: structure, close-basis stops, gap risk

**Analyst:** 老詹, Technical Analysis (Dept 5) · **Report date:** 2026-12-10 · **Data as of:** 2026-12-09 US close

**Data:** Webull read-only daily bars, `reports/quant/models/2026-12-10-scan/data/`: 300 sessions, 1 Oct 2025 → 9 Dec 2026.
- **Checks:** clean. The only gaps in the dates are US holidays. The 9 Dec closes match `pre_close` in `snapshot_102.json`. There is no second source.
- **Method:** pandas. Wilder RSI and ATR (14); MACD 12/26/9; weekly bars end on Friday.
- **Prior views:** none on these names.

> **9 Dec close:** INTU 284.44 · MDT 93.00 · WFC 79.37.
> **10 Dec intraday, 13:06 ET (not a close):** INTU 274.01 · MDT 90.32 · WFC 77.07.

## 1. Structure

| | INTU | MDT | WFC |
|---|---|---|---|
| **Verdict** | **Downtrend.** Base at 270–291 since the 20 Nov gap | **Uptrend, in a pullback.** Higher lows 72.50 → 85.51 | **Range** of 72.6–94.3, in an intermediate downtrend since 11 Sep |
| SMA50 · SMA200 | 311.39 · 337.66. Price is 8.7% and 15.8% below; both falling | 95.59 · 87.06. Price is 2.7% below and 6.8% above | 82.21 · 81.92, flat. *Estimate:* SMA50 crosses below SMA200 in about 8 sessions near 77 |
| ATR(14) | 13.47 (4.7%) | 2.39 (2.6%) | 2.04 (2.6%) |
| RSI · MACD histogram | 42.2 · +0.15 (crossed up, below zero) | 38.7 · −0.73 | 38.6 · −0.23 |
| Resistance (closes) | 284.44; 287.7–290.7 (intraday highs); 294.71 (SMA20); 310–311 | 94.06–94.56; 95.59 (SMA50); 96.1 | 79.4–80.0; 80.6–81.5; 81.7–82.3 (MAs) |
| Support (closes) | **270.44–273.77** (7 closes); 266.79; 252.77 | 93.0 (broken intraday on 10 Dec); **89.24–90.87** (7 closes); 88.73 (50% retracement); 85.51 | 78.62 (broken intraday on 10 Dec); 77.5; 76.25 (78.6% retracement); 74.9–75.5; 72.6–72.9 |
| Drawdown from the 52-week closing high | **−57.4%** from 667.14 (26 Dec 2025); −58.9% at the 10 Dec intraday price | −11.4% from 104.96 (4 Nov); −13.9% intraday | −15.8% from 94.27 (6 Jan); −18.3% intraday |

**Divergences**
- **INTU, bullish but unconfirmed.** Equal closing lows of 270.44 and 270.54 came with RSI rising from 26.8 to 29.8. Up-day volume was only 0.74× down-day volume over 20 sessions.
- **MDT and WFC: none.** *Estimate:* WFC's RSI would be 31.6 at 77.07, a lower low that confirms the price.

## 2. Candidate stops (close basis)

**The rule:** a daily close below X → sell at the next US open (09:30 ET = 22:30 HKT).
- Only the 16:00 ET close counts.
- **The line is never lowered.** Only 老詹 may raise it, by filing a new dated report.

| | **INTU** | **MDT** | **WFC** |
|---|---|---|---|
| **Daily stop** | **265.00** | **88.00** | **75.00** |
| Basis | Under the 270.44–273.77 shelf and the 266.79 closing low (29 Sep). A close below it ends the higher lows | Under the 89.2–90.9 shelf, the 50% retracement and the 9 Oct close (88.48) | Under the 78.6% retracement (76.25) and the 20–22 May closes |
| Distance from 9 Dec close / from 10 Dec intraday | −6.8% (1.44 ATR) / −3.3% | −5.4% (2.09 ATR) / −2.6% | −5.5% (2.14 ATR) / −2.7% |
| Model's stop | No row | 88.23; mine is 0.23 lower, under structure | 75.29; mine is 0.29 lower |
| **Long-term: weekly close below** | **250.00**: a new 52-week low. −12.1% | **85.00**: under the 85.51 higher low and the 61.8% retracement (84.90). −8.6% | **72.00**: under the May shelf. −9.3% |
| **Swing setup?** | **No.** A breakout above 291 has only 0.78 reward:risk to the SMA50 | **Forming, not confirmed.** Zone 89.2–91.0. It needs closes that hold 89.2, then a close above the prior day's high. Reward:risk 1.9–2.6. The stop is 0.88 ATR away, so whipsaw risk is high | **No.** Below all its MAs, with lower highs and lower lows. A close below 77.50 is an early warning, not the stop |

**Confidence:** moderate on the levels, low on direction. Re-check after the 10 Dec close.

## 3. Gap risk

| | INTU | MDT | WFC |
|---|---|---|---|
| Worst 1-day / 2-day fall | **−20.02%** (21 May; gap −18.66%) / **−23.18%** | −5.11% (14 Jul) / −5.45% | −5.70% (14 Apr) / −7.33% |
| Earnings (close-to-close) | 26 Aug −3.24% (gap −9.51%); **20 Nov −12.77%** | 1 Sep +1.53%; 24 Nov −4.56% | 14 Jul −2.71%; 13 Oct −3.10% |
| Next print | Not in the file | Not in the file | **14 Jan 2027** |

- **Sources:** print dates are from `webull/<T>_earnings.json`. Which session reacted is my inference from the gaps and volume.
- **INTU on 20 Nov:** the fall was partly market-wide. SPY fell 3.64% and AVGO 12.19% the same day.
- **21 May is an unverified earnings candidate.** Volume was 8.1× normal.
- **A close-basis stop does not protect against a gap.** INTU's 21 May gap was 2.7× the distance to its 265 stop.

## 4. Correlation (daily returns: full period / last 60 sessions / last 20)

| | SPY | AVGO and NVDA average | Software (ADBE, CRM, NOW) | Beta to SPY |
|---|---|---|---|---|
| INTU | 0.12 / 0.25 / 0.55 | 0.01 / 0.11 / 0.44 | **0.69** / 0.50 / 0.48 | 0.39 |
| MDT | 0.08 / 0.08 / 0.06 | −0.18 / −0.12 / 0.06 | 0.10 / 0.13 / 0.04 | 0.13 |
| WFC | 0.38 / 0.47 / 0.66 | 0.11 / 0.20 / 0.46 | 0.08 / 0.33 / 0.69 | 0.68 |

- **INTU moves with software, not with the AI cluster.**
  - With the SPY effect removed, its correlation with AVGO/NVDA is **negative**: −0.13 over the full period and −0.23 over the last 60 sessions.
  - On 9 Apr, INTU fell 6.86% while AVGO rose 1.22%.
  - This fits the AI-disruption explanation. *Inference only:* prices cannot show the cause.
- **INTU is still no hedge in a sell-off.** It fell with the AI names on 20 Nov.
- **MDT is the diversifier of the three.**
- **WFC is increasingly driven by the market.**

## 5. Committee input

Technical scores (my judgment): **INTU 30 · MDT 55 · WFC 38.**

This is past prices and arithmetic, not a forecast or a buy or sell call (`knowledge/ai-limitations.md`). The SPY gate is closed, and CRO blackouts still apply.

Research and decision support, not financial advice.
