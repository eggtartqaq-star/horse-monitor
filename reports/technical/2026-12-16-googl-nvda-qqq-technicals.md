# GOOGL, NVDA, QQQ: technicals and weekly-close levels

**老詹, Dept 5** · Filed 17 Dec 2026 · **Data: 15 Dec 2026 close** (16 Dec not in file) · No prior views to log.

> **Closes, 15 Dec:** GOOGL 262.57 · NVDA 119.22 · QQQ 626.53

| | Weekly close below | Distance | Per-share risk |
|---|---|---|---|
| GOOGL (new position) | **249.00** | −5.17% | 13.57 |
| NVDA (new position) | **108.00** | −9.41% | 11.22 |
| QQQ (held, `stop_required`) | **589.00** | −5.99% | 37.53 = **US$278 on US$4,640** |

- **Both downtrends are intact.** GOOGL: possible base, unconfirmed. NVDA: no base.
- **QQQ:** the level applies only if the Owner accepts it in writing (CRO ruling §2, item 4).
- **Technical levels do not predict prices.** An exit on a close fills at the next open, after any gap (§4).

**Data:** `reports/equity/models/2026-12-16-googl-nvda/webull/{GOOGL,NVDA,QQQ,SPY}_bars.json` (Webull read-only, 520 clean sessions each). Script `technicals.py`, same folder. Last full week: 11 Dec.
- **Unverified bars** (王老吉's flag): NVDA 20 Nov (−14.01%) and 23 Nov (+31.48%) match the 10 Dec pull, same vendor. QQQ 23 Nov (+7.00%) has no second pull.

## 1. GOOGL: downtrend; base unconfirmed (moderate confidence)

**Trend**
- −35.61% from 407.79 (18 May); weekly highs falling to 301.45 (4 Dec).
- Price −21.33% under the falling 40-week average; −12.96% under SMA50 (301.65), −21.41% under SMA200 (334.12). Death cross 29 Oct.
- RSI 34.2. MACD crossed down 14 Dec; weekly histogram narrowing (−9.21, −7.81, −7.49).

**Evidence of a base**
- Lows held three times: 262.53, 262.07, 262.23.
- **Bullish divergence:** lower close than 2 Nov (278.77), higher RSI (34.2 v 21.2) and MACD (−7.74 v −14.36).
- The GOOGL/SPY ratio is 3.45% above its 29 Oct low.

**Evidence against**
- Lowest close since 24 Oct 2025, near the day's low; range highs falling.
- 13 of 20 sessions fell; volume shows no tilt (37.2M up days, 37.5M down days).
- Ratio over 63 sessions: −16.28% v SPY, −13.89% v QQQ.

**Levels**
- Resistance: 279.78; 296.46; **301.45–301.65**.
- Support: 262.07–262.53; 249.62–259.05 (15–24 Oct 2025 closes); 235.05.
- **Base confirmed:** a weekly close above 301.65. **Base void** (logged): a weekly close below 262.07.
- **Stop: 249.00.** Under the Oct 2025 shelf; 0.55 weekly ATR away, so normal swings can trigger it.

## 2. NVDA: downtrend, no base (moderate-high confidence)

**Trend**
- −50.93% from 242.98 (6 Oct); bounce failed at 171.23; 119.11 is the lowest since 9 May 2025.
- Price −39.89% under the 40-week average (198.32). Death cross 27 Nov.
- Weekly MACD histogram widening (−10.26, −10.55, −10.87). ATR 7.90% of price.

**Evidence**
- **Bullish divergence:** RSI 29.5 v 15.0 and MACD −15.49 v −19.80 against 20 Nov's close of 125.33.
- **No base:** no floor tested; MACD crossed down 8 Dec; 14 of 20 sessions fell, on 1.38× 50-day volume.
- Ratios v SPY and QQQ **at 52-week lows** (−39.02% v SPY, 63 sessions).

**Levels**
- Resistance: 124.30–127.53; 136.51–138.81.
- Support: 2025 weekly closes 109.22–117.22; 101.07; 86.26.
- **First turn signal:** a weekly close above 138.81.
- **Stop: 108.00.** It sits under the 2025 shelf, 0.53 weekly ATR away.

## 3. QQQ: level for the holding (moderate confidence on the level, low on direction)

**Trend**
- −17.87% from 762.86 (6 Oct). Lower high 675.47 (3 Dec), lower low 606.23 (20 Nov).
- Death cross 15 Dec (683.75 v 685.50). Price −8.62% under a flat-to-rising 40-week average (685.59).
- RSI 39.3. MACD crossed down 15 Dec.

**Levels**
- Support: 606.23–608.45; 599.02 (78.6% retracement of the 554.41 → 762.86 rally); 589.32–597.02 (weekly lows, 6 Feb–13 Mar 2026); 554.41.
- Resistance: 634.04; 640.57; 675.47.

> **QQQ: weekly close below 589.00 → sell at the next US open.**
> - The Owner places the order by hand, 09:30 ET (22:30 HKT).
> - Weekly close = the week's last session (Thursday in the weeks of 25 Dec and 1 Jan).
> - The level is never lowered. Only 老詹 raises it, by a new dated report.

- **Basis:** under the 20 Nov low, the 78.6% retracement and the 6 Feb–13 Mar weekly lows; 1.11 weekly ATR away.
- **Loss at 589.00: US$277.94**, if the Owner's US$4,640 estimate (not broker-verified) is valued at 626.53. From the 11 Dec weekly close: −8.05%.

## 4. Gaps, and location for Zac (no buy or sell call)

If a trigger week matched the file's worst week, from the level (illustration, not forecast):

| | Worst week | Close | Loss |
|---|---|---|---|
| GOOGL | −12.61% | 217.61 | 44.96/share |
| NVDA | −22.92% | 83.25 | 35.97/share |
| QQQ | −10.51% | 527.11 | **US$736.29** |

- **The CRO finds no room for GOOGL or NVDA.**
- GOOGL: the stop is closest at the floor; a weekly close above 301.65 is better evidence, with a wider stop. NVDA: nothing to time below 138.81.

## 5. Technical score (my judgement)

**GOOGL 31 / 100 · NVDA 18 / 100** (weekly trend, daily trend, momentum, volume, location: 4/5/9/6/7 and 2/2/7/3/4).

Past prices and arithmetic only (`knowledge/ai-limitations.md`); not financial advice.

*CEO note, 23 Dec: the QQQ weekly-close level of 589.00 was **declined by the Owner in writing** on 23 Dec ("I don't accept to sell QQQ because it is a long-term investment over 20 years"). It is not in force, and `stop_required` is recorded as an Owner-accepted breach (`memory/decisions/2026-12-23-qqq-hold-owner-exception.md`; `reports/risk/2026-12-23-qqq-owner-exception-cro.md`).*
