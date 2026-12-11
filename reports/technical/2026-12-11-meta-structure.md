# META: market structure

**Tim Cook, Dept 5 · 2026-12-11 · long-term horizon**
Data: Webull read-only daily bars to 10 Dec (META, SPY) and to 9 Dec (AVGO, NVDA; `reports/quant/models/2026-12-10-scan/data/`). Dollar volume = close × volume (*estimate*; the bars carry no VWAP or spreads).

## 1. Liquidity

| | 20 sessions | 60 sessions |
|---|---|---|
| Average volume | 14.66M shares | 20.39M shares |
| Average $ volume (est.) | US$9.13B | US$13.67B |

- **Confirmed trivial:** one share (US$649.34) is 0.000007% of 20-day dollar volume. The 5% cap (`config/risk-limits.yaml`) is about US$456M.
- 20-day volume is 28% below 60-day: participation has faded since the Oct–Nov sell-off.
- What binds is cash (US$660.40 settled vs the 664.00 quote) and the CRO's 12% buy-below, not liquidity.

## 2. Structure

**Premise check:** the swing low is **558.68 (20 Nov)**. 567.75 (25 Nov) was the first higher low.

| Horizon | Regime | Evidence |
|---|---|---|
| Long-term | **Range** | 52-week 519.37–779.82. Lows rising since Apr 2025 (479.58 → 519.37 → 558.68) under a 742–793 top. 649.34 is the midpoint. |
| Intermediate | **Downtrend, not reversed** | Lower highs 779.82 → 771.27 → 673.42. The 22 Oct gap (681.07–689.68) is unfilled. |
| Short-term | **Uptrend** | Higher lows 567.75 → 622.45 → 639.75. Closes above the 647–648 November shelf since 7 Dec. |

- **Range quality:** wide (50%) and loose, but the edges hold. The 21 Sep break above 742 (48.7M shares) lasted three closes.
- **Is the bounce structural?** Short-term, yes. Long-term, no: bottom third to midpoint is range behaviour (*judgment*).
- **Breakout quality (7–10 Dec): low to moderate.** Volume no more than 1.15× the 20-day average; no breadth confirmation. On 10 Dec it reversed from 673.42 to close at 649.34, onto the broken shelf.
- **Levels:** R 669–681 (50% of the Sep–Nov fall; 22 Oct open and high) · R 681–690 (gap) · S 640–643 · **S 622–625 (last higher low; a close below ends the short-term uptrend)** · S 559–568.

## 3. Link to the market

| | 20 Nov→9 Dec | 1→9 Dec |
|---|---|---|
| META | +16.1% | +0.5% |
| SPY | +5.1% | −1.9% |
| AVGO | +3.9% | −7.5% |
| NVDA | +6.0% | −15.1% |

- On 20 Nov META fell with the cluster (−5.9%; NVDA −14.0%). In December it decoupled: 7 Dec META +4.0%, NVDA −5.7%; 10 Dec META −0.3%, SPY −2.9%.
- SPY is making lower highs (781.62 → 775.64 → 741.32) and sits 2.4% above its 20 Nov low.
- *Inference:* a week of decoupling does not cancel a beta of 1.32–1.60. A SPY break of 686.75 would test it.

## 4. Execution notes (死潘狗, Messi)

- 18 Dec, the last E-2 close, is quad-witching. The last two printed 49.0M and 50.0M shares, about 3× normal, so treat that close as noisy.
- 24 Dec closes at 13:00 ET and 25 Dec is a holiday ([NYSE](https://www.nyse.com/trade/hours-calendars)). Last year 24 and 26 Dec traded 5.6–7.1M shares. Thin sessions carry gap risk: the 27 Nov +3.0% gap came in a half-session.

**Limit:** this is past prices and arithmetic, not a prediction.

Research and decision support, not financial advice.
