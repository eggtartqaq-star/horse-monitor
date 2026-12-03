# AVGO: Broadcom, close-basis stop (CRO G-2)

**Analyst:** 老詹, Technical Analysis (Dept 5)
**Report date:** 2026-12-03 · **Data as of:** 2026-12-02 US close
**Subject:** Live position. The Owner holds **2 AVGO** at an average cost of **US$353.16**
(`reports/risk/2026-11-25-webull-readonly-snapshot.md`, as quoted in `reports/risk/2026-12-03-avgo-price-check.md`).
**Purpose:** issue the close-basis stop that CRO G-2 requires before the **9 Dec 2026** earnings
(`reports/risk/2026-11-25-v66-4-verification.md:302`, "AVGO has no stop — FAIL until 老詹's stop is filed").
**Prior AVGO view from me:** none filed, so there is nothing to log as stopped out.

> **Last price: AVGO US$340.36, 2026-12-02 close** (Webull daily bar).
> Position at that close: US$680.72 against a cost of US$706.32, which is **−US$25.60 (−3.6%)**.

---

## 1. The stop

> **AVGO daily close below US$300.00 → sell both shares at the next US open.**
>
> - **Close basis.** Only the 16:00 ET closing print counts (05:00 HKT the next morning). An intraday trade below 300.00 that closes at or above 300.00 does **not** trigger it.
> - **Executed by hand by the Owner.** This is not a resting order: the Owner's stops are DAY-only and placed manually. On a trigger, sell both shares at the next US regular-session open, 09:30 ET = **22:30 HKT** (US is on EST).
> - **The line is never lowered. Only 老詹 may raise it,** and only by filing a new dated report. Until then, US$300.00 stands.
> - **Confidence:** moderate that 300.00 is the level that matters on this chart. Low on direction: the primary trend is down and a binary print is four sessions away (§3).

**Order of authority.** This stop does not replace any CRO condition. If the other G-2 items are not met, John's recommendation to exit before the 9 Dec print stands, and reducing risk is allowed at any time (`reports/risk/2026-12-03-avgo-price-check.md`).

**First review:** after the 10 Dec close, the first session after the print. Indicative only, and not in force until filed: a daily close above **369.82** (the 12 Nov high, above SMA200) would make **330.00** (the 1 Dec low) the candidate for a raised line.

---

## 2. Basis

### 2.0 Data

| Item | Detail |
|---|---|
| File | `/tmp/claude-0/-home-user-horse-monitor/54e44e17-7784-559b-835e-2acd5a9d7af1/scratchpad/avgo/AVGO_daily_webull_2026-12-02.csv` |
| Origin | Webull read-only daily bars, as supplied by the CEO. No web prices were used, per instruction. |
| Span | 300 sessions, 2025-09-24 → 2026-12-02 |
| SHA-256 | `7623a8da92621f8485502d3557fd6cfc436885b988031889631415053aabce24` (read only, not modified) |
| Integrity | No duplicate dates, no nulls, no OHLC violations, no zero-volume rows. The 11 missing weekdays are all US exchange holidays: 27 Nov 2025, 25 Dec, 1 Jan, 19 Jan, 16 Feb, 3 Apr, 25 May, 19 Jun, 3 Jul, 7 Sep, 26 Nov 2026. |
| Cross-check | All eight recent closes in the brief (19 Nov → 2 Dec) match the file exactly, including the 25 Nov intraday low of 278.00. |
| Format note | Rows up to 2026-09-17 carry 6 decimals and rows from 2026-09-18 carry 2. That fits a dividend back-adjustment of the older bars. **This is an inference; the file does not say.** Every level used for the stop comes from Nov–Dec 2026 bars (2 decimals). A proportional adjustment would not change the % moves in §3. |
| Not done | No independent price check. The figures rest on the Webull pull alone. |

**Method.** Computed by me in pandas from the CSV:
- SMA 20/50/200 on closes;
- RSI(14) and ATR(14) with Wilder smoothing (α = 1/14);
- MACD = EMA12 − EMA26, with a 9-EMA signal.

### 2.1 Trend verdict

> **DOWNTREND on the weekly chart. On the daily chart, a counter-trend rally inside a 278–370 range.**
> Confidence: **moderate.**

- **Weekly (primary):**
  - Peak to trough: 493.32 (3 Jun 2026) → 278.00 (25 Nov) = **−43.6%**.
  - The highs are lower: 493.32 → 431.94 (10 Aug) → 380.84 (6 Oct) → 369.82 (12 Nov) → 369.26 (19 Nov).
  - Price is below the 40-week SMA (365.27).
  - SMA50 has been below SMA200 since **15 Oct 2026**.
- **Daily (intermediate):**
  - Price is +22.4% off the 278.00 low and +13.1% off the 25 Nov close of 300.86.
  - It has reclaimed SMA20 and SMA50, but both are still falling. It is still below a flat SMA200.

| Measure (2 Dec) | Value | Read |
|---|---|---|
| SMA20 | 326.66 · price **+4.19%** · −1.39% over 10 sessions | Reclaimed, but falling |
| SMA50 | 338.29 · price **+0.61%** · −1.73% over 10 sessions | Barely reclaimed, falling |
| SMA200 | 366.41 · price **−7.11%** · −0.04% over 10 sessions | Overhead and flat |
| ATR(14), Wilder | **18.71 (5.50% of price)**; simple-average ATR 20.74 | Very high |
| Realised volatility (annualised) | 20d 86.9% · 60d 59.0% · 252d 50.1% | |
| Daily moves of ±4% or more | 6 of the last 20 sessions; the largest was −12.19% (20 Nov) | |

### 2.2 Key levels

| Level (US$) | Distance from 340.36 | What it is |
|---|---|---|
| 369.26 – 369.82 | +8.49% / +8.66% | 19 Nov / 12 Nov highs. These are the lower highs. |
| 366.41 | +7.65% | SMA200 |
| 346.06 | +1.67% | 1 Dec high. **Nearest resistance.** |
| 330.00 / 326.66 | −3.04% / −4.03% | 1 Dec low / SMA20. **Nearest support.** |
| 313.13 – 318.80 | −6.3% to −8.0% | Unfilled 27→30 Nov gap; 38.2% retracement of 369.82 → 278.00 at 313.08 |
| **299.67 – 301.08** | **−11.5% to −12.0%** | **Closing shelf:** 24 Nov close 301.08, 20 Nov low 301.02, 25 Nov close 300.86; 23.6% retracement at 299.67. **Stop at 300.00.** |
| 289.77 – 291.53 | −14.4% to −14.9% | 6 Nov low / 5 Nov close (the 52-week closing low) |
| 278.00 | −18.32% | 25 Nov low (the 52-week low) |

### 2.3 Why 300.00

The only constructive read on this chart is a **higher closing low**: 291.53 (5 Nov) → 300.86 (25 Nov).
- The 25 Nov bar was a reversal: it opened at 286.98, traded down to 278.00, and closed at 300.86.
- **A daily close below 300.00 erases that higher low.** It also breaks a level touched three times: 301.08, 301.02 and 300.86.
- Once that happens, the bounce has failed inside a primary downtrend, and the next stops on the chart are 291.53 and then 278.00.
- I put the line at the round 300.00, under the shelf, rather than at 300.86. The 0.86 between them is 0.05 ATR, which is noise.

| | Level | Distance | In ATRs | Loss on 2 sh vs 2 Dec close | Loss vs cost |
|---|---|---|---|---|---|
| **Chosen** | **300.00** | **−11.86%** | **2.16** | **−US$80.72** | **−US$106.32 (−15.05%)** |
| Mechanical 2.0 × ATR | 302.94 | −11.0% | 2.00 | | |
| Mechanical 2.5 × ATR | 293.58 | −13.7% | 2.50 | | |

The chosen level sits inside the normal 2–2.5 ATR band and on structure.

**Why not tighter:**
- 330.00 / 326.66 (1 Dec low / SMA20) is 0.55–0.73 ATR away. That is less than one average day's range, in a stock that moved ±4% or more on 6 of the last 20 days.
- 313–319 (gap / 38.2% retracement) is 1.15–1.46 ATR away. A normal gap-fill after a 22% bounce would trigger it.
- Either one would be a whipsaw stop. It would also likely fire on any earnings reaction, whichever way the print goes.

**Why not looser:**
- 291.53 (2.61 ATR, −US$123.26 vs cost) and 278.00 (3.33 ATR, −US$150.32 vs cost) both sit *after* the read is already broken.
- Holding below 300 means waiting through a re-test of the lows in a downtrend. No chart reason supports it, and it adds US$17–44 of loss on 2 shares.

**Not used:** the Owner's cost of 353.16. Cost basis is not a chart level.

### 2.4 Indicators and divergences

| Measure (2 Dec) | Value | Read |
|---|---|---|
| RSI(14) | **53.3** (40.75 on 25 Nov) | Neutral |
| MACD (12,26,9) | **−3.05**, signal −4.73, histogram **+1.69** | Bullish signal-line cross on 1 Dec, but still below zero |
| Volume | 2 Dec: 18.2M = 0.56× the 20-day average (32.7M) · 20 Nov breakdown: 60.1M | The bounce has come on lighter volume than the decline |
| Up-day vs down-day volume, last 20 sessions | 31.7M vs 34.0M = **0.93×** | No accumulation |

- **Bullish divergence at the low, logged.** On 25 Nov, price made a lower intraday low (278.00 vs 289.77 on 6 Nov). RSI made a higher low: 40.75 vs 31.48 on 5 Nov. So did MACD: −7.33 vs −11.92 on 6 Nov.
  - This supports the bounce and the 300 line.
  - It does not reverse the primary trend.
- **Caution:** the volume does not confirm the bounce.

### 2.5 For Zac

- **No entry zones.** CRO G-2 says **no adds**.
- **Risk at the stop:** US$80.72 from the 2 Dec close, or US$106.32 from cost.
- **Reward to risk:** to the 369.82 high it is 29.46 / 40.36 = **0.73**, below 1. This is a hold-or-cut chart, not an add chart.
- **Sizing:** John's G-2 LNW thresholds stand. This note does not change them.

### 2.6 Technical score: **40 / 100** (committee input)

| Component | Weight | Score | Basis |
|---|---|---|---|
| Primary trend | 25 | 5 | Weekly downtrend, lower highs, SMA50 < SMA200 |
| Intermediate structure | 25 | 13 | Higher closing low; SMA20/50 reclaimed but falling; below SMA200 |
| Momentum | 20 | 12 | Bullish RSI/MACD divergence; MACD crossed up below zero |
| Volume | 15 | 5 | Bounce on lighter volume; 20 Nov distribution day |
| Location / risk-reward | 15 | 5 | Mid-range; R:R 0.73 to the 300 stop; binary print in 4 sessions |

---

## 3. The earnings gap risk

**A close-basis stop does not protect against a gap on 9–10 Dec.**
- If the 10 Dec session opens below 300, the loss is already taken.
- The rule then sells at the **11 Dec open**, at a price nobody knows in advance.
- A gap that recovers to close at or above 300.00 does not trigger the stop.

### 3.1 Observed moves in the file

Event dates are as given by the CEO from the Webull earnings calendar. I did not see the calendar myself.

| Event | Session | Close | Open gap vs prior close | Intraday low vs prior close | Close-to-close | Volume vs 20d |
|---|---|---|---|---|---|---|
| **3/4 Jun 2026** | 3 Jun (before the print) | 477.60 | +2.74% | −1.85% | −0.49% | 2.17× |
| | **4 Jun (reaction)** | 417.49 | **−14.66%** | **−15.90%** | **−12.59%** | 3.10× |
| | 5 Jun | 384.42 | −2.70% | −7.95% | −7.92% | — |
| | **3 → 5 Jun, two days** | | | | **−19.51%** | |
| **2/3 Sep 2026** | 2 Sep (before the print) | 366.57 | 0.00% | −1.36% | −0.66% | — |
| | **3 Sep (reaction)** | 356.51 | **−4.22%** | **−6.78%** | **−2.74%** | 2.68× |
| | 4 Sep | 357.24 | +0.71% | −0.97% | +0.21% | — |
| | **2 → 4 Sep, two days** | | | | **−2.55%** | |

**Unverified candidates.** The two sessions below have earnings-reaction volume, but **no calendar I saw confirms their dates.** Treat them as unverified:
- **12 Dec 2025:** gap −6.50%, low −12.60%, close −11.43%, 3.22× volume. The next session was −5.59%; the two days together were −16.38%.
- **5 Mar 2026:** gap +3.98%, close +4.80%, 2.25× volume.

**What the file shows.**
- After both confirmed prints, the reaction session traded **6.8% to 15.9% below** the prior close.
- After the June print, the slide continued the next day.
- AVGO's realised volatility is now higher than it was before either print: 86.9% annualised over 20 days.

### 3.2 Loss on 2 shares if AVGO gaps

Fill at the stated price, before fees.

| Scenario | Price | vs 2 Dec close (680.72) | vs cost (706.32) |
|---|---|---|---|
| Gap to the stop | 300.00 | **−US$80.72** | **−US$106.32 (−15.05%)** |
| Gap 15% below the 2 Dec close (CRO planning gap) | 289.31 | **−US$102.11** | **−US$127.71 (−18.08%)** |
| *Illustration, not a forecast:* the June reaction gap (−14.66%) applied to 340.36 | 290.46 | −US$99.79 | −US$125.39 |
| *Illustration, not a forecast:* the June two-day move (−19.51%) applied to 340.36 | 273.96 | −US$132.81 | −US$158.41 |

**Limit of the AI** (`knowledge/ai-limitations.md`): none of this predicts the 9 Dec print. These are past moves and arithmetic. The June-sized reaction in the file would have gapped straight through this stop.

---

## 4. Owner's checklist line (Cantonese)

> **AVGO 收市低過 US$300.00 → 下一個美股交易日開市（美東 09:30／香港 22:30）賣晒 2 股 AVGO；條線只升唔降，只有老詹可以升。**

*Research and decision support, not financial advice. No agent of this firm places orders. The Owner executes.*
