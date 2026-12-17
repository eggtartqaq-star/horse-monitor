# GOOGL + NVDA — Order Flow Note
**Analyst:** 王老吉 (Dept. 5) · **Date:** 2026-12-16 (completed 17 Dec) · **Data:** Webull daily bars to 15 Dec close, `reports/equity/models/2026-12-16-googl-nvda/webull/{GOOGL,NVDA}_bars.json`; 52-week lows per `datapack.md`

## Flow verdict
- **GOOGL: mild distribution, low confidence.** More volume trades on down days. The slide into the low came on ordinary volume, with no capitulation and no confirmed accumulation.
- **NVDA: distribution, moderate confidence.** 70% of volume traded on down days, and participation rose as price fell. No capitulation signal has held.

## Volume character
60 sessions, 22 Sep–15 Dec. Up or down = close vs prior close. Totals were added up by hand (no shell), so treat them as estimates and re-check with a script.

| | Price | Up days / total / avg | Down days / total / avg | Down share |
|---|---|---|---|---|
| GOOGL | 350.89 → 262.57 (−25.2%) | 27 / 845.6M / 31.3M | 33 / 1,225.1M / 37.1M | 59% |
| NVDA | 228.50 → 119.22 (−47.8%) | 22 / 4,001.8M / 181.9M | 38 / 9,163.9M / 241.2M | 70% |

**GOOGL**
- **Heaviest day:** 29 Oct, −12.6% on 139.7M, the session after the Q3 report (`GOOGL_earnings.json`). Without that day, down days average 33.9M against 31.3M on up days.
- **Strongest up day:** 30 Nov, +7.3% on 70.5M. Fully given back by 15 Dec.
- **2–15 Dec:** 8 down days averaging 34.0M, about the 60-session mean of 34.5M. Volume is not expanding into the low, and there is no climax.
- **Three tests of the 262.07 low:**
  - 25 Nov: low 262.53, close at 95% of the day's range, 41.3M
  - 11 Dec: low 262.07, close at 89% of range, 44.9M
  - 15 Dec: low 262.23, close at 4% of range, 30.0M
- **Read:** the first two tests were defended. The third came on lighter volume but closed weak, so the signal is mixed.

**NVDA**
- **Participation shift:** from 22 Sep to 29 Oct, no session traded more than 142.3M. Every session from 5 Nov to 15 Dec traded at least 180.2M.
- **12 Nov looked like a selling climax but failed.** It opened −13.1% and closed at 95% of its range on 747.7M. On 20 Nov it closed lower, at 125.33.
- **15 Dec set a new closing low:** 119.22, at 2.5% of the day's range, on 304.3M. That is about half of 20 Nov's 633.4M: less selling volume, but no reversal.
- **2–15 Dec:** up days averaged 274.2M and down days 271.0M. With only 2 up days, this is an anecdote, not a pattern.
- **Data flag, unverified:**
  - 20 Nov fell −14.0%, then 23 Nov rose +31.5% on 782.6M (opened 166.77 against a prior close of 125.33).
  - Neither date is the report date (17 Nov, `NVDA_earnings.json`).
  - Cross-check these two days with a second source before using their price levels.

## Options flow read
**Not obtained.** www.cboe.com and www.theocc.com did not resolve. There are no open interest, put/call or skew figures. The monthly expiry is Friday 18 Dec; its gamma and pin risk are unknown.

## Institutional footprint (13F, as of 30 Sep 2026)
**Not obtained.** efts.sec.gov did not resolve.
- A search limited to sec.gov returned only NVIDIA's and Alphabet's own manager filings ([1](https://www.sec.gov/Archives/edgar/data/1045810/000104581026000084/0001045810-26-000084-index.htm), [2](https://www.sec.gov/Archives/edgar/data/1652044/000165204426000086/0001652044-26-000086-index.html); search extract, not opened). These show what the companies own, not who owns them, so they are not used.
- Even if obtained, 30 Sep holdings come before most of both declines.

## Data limitations: what daily bars cannot show
- **Not visible:** who traded, which side started each trade, block prints, dark-pool/ATS share, intraday timing, short interest, and hedging or index flows. "Distribution" is inferred from closes, not observed.
- **Price adjustment:** prices switch from adjusted to rounded figures around 1–4 Dec, likely a dividend adjustment (unverified). The effect on up/down tags is negligible.
- **16 Dec close:** not in the files.
- **Hosts to allow:** efts.sec.gov, www.sec.gov, www.theocc.com, www.cboe.com.
- **AI limit:** the AI cannot predict markets. Volume describes the past.

Research only; no buy or sell call.

*CEO check, 17 Dec, on the two data flags (script over the same Webull files):*
- *20–23 Nov is market-wide in this pull: QQQ −5.67% then +7.00%, GOOGL −2.70% then +6.34%, NVDA −14.01% then +31.48%. It is therefore not an NVDA-only artefact, but no second source has been checked; it stays flagged.*
- ~~*The bar for Fri 27 Nov (the half-day session after Thanksgiving) is missing from all three files.*~~ **Withdrawn (CEO, 17 Dec):** the 27 Nov bar is present in all files (QQQ 650.99); my script's date filter skipped it. Only 26 Nov (Thanksgiving, market closed) is absent. Caught by Mo Peter.
- *The switch from long decimals to 2-decimal prices is per ticker (CEO re-check, 17 Dec): last long-decimal close QQQ 18 Sep, SPY 17 Sep, NVDA 30 Nov, GOOGL 3 Dec (corrected from "1–4 Dec in all three files"; caught by Mo Peter). This is consistent with an adjustment factor stopping at a recent date. It does not change up/down tags, but levels before 1 Dec may be adjusted.*
