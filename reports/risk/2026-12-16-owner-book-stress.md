# Stress test: the Owner's book, 16 Dec 2026

**Mario for John (CRO). CRO ruling 16 Dec §2, §4; filed 17 Dec.** Book (`config/portfolio.yaml`, Owner estimates, not broker-verified): QQQ US$4,640 (71.8%), cash US$1,820.40, LNW US$6,460. Data: 520 Webull daily bars to 15 Dec. Script: `reports/risk/models/2026-12-16-owner-book-stress.py`. **Severe scenarios, not forecasts.**

## 1. Results [my arithmetic]

| Scenario | QQQ | Current: US$ (% LNW) | QQQ 40% | QQQ 35% | Recovery, sessions |
|---|---|---|---|---|---|
| (a) 20 Nov 2026 | −5.67% | −263 (−4.07%) | −2.27% | −1.99% | 1 |
| (b) Drawdown trigger | −28% | **−1,299 (−20.11%)** | −11.20% | −9.80% | — |
| (c) Worst day, 5 Nov 2026 | −6.49% | −301 (−4.66%) | −2.60% | −2.27% | 27+ |
| (c) Worst 5 days, 1–8 Apr 2025 | −11.98% | −556 (−8.61%) | −4.79% | −4.19% | 14 |
| (c) Worst 20 days, 7 Mar–4 Apr 2025 | −13.93% | −646 (−10.00%) | −5.57% | −4.87% | 25 |
| (d) Peak to trough, 19 Feb–8 Apr 2025 | −22.77% | −1,056 (−16.35%) | −9.11% | −7.97% | 86 from peak |
| (e) Nasdaq-100, 2022 (context) | −34% or worse | **−1,578 (−24.42%)** | −13.60% | −11.90% | — |

- Alternative books: US$ = % × 6,460.
- At intraday lows: 10 Apr 2025 −7.16% (−5.14% of LNW); 2025 low −25.31% (−18.18%).
- Cash stays ≥ 29.4% of LNW: the floor holds. Trimming cuts depth, not recovery time.
- (e): [Nasdaq, Q3 2022](https://www.nasdaq.com/articles/whats-in-store-for-q4-for-the-nasdaq-100), "the 34% drawdown from highs". Search excerpt only; unverified. 2000–02: no primary source reachable.

## 2. Limit breaches

- **20% drawdown:** breached when QQQ falls 27.84% (current book), 50.0% (QQQ at 40%) or 57.1% (QQQ at 35%).
- **VB-2 tail floor, a correction:** 20 Nov is only the third-worst day. On 5 Nov's −6.49% (as in Mo Peter's VaR), the floor is **4.66%** (0.34% left), not 4.07%. 40%: 2.60%; 35%: 2.27%.

## 3. Kill scenario

**An AI-led fall that takes QQQ 28–34% below its 16 Dec level** costs the current book 20.1–24.4% of LNW. It is plausible. QQQ fell 19.90% from 6 Oct to 20 Nov and was still 17.52% below that high on 15 Dec. On 20 Nov its holdings fell together (NVDA −14.01%).

## 4. Trims and hedges

- **Trim to 40%** (sell US$2,056): kill loss 11.2–13.6%. **To 35%** (sell US$2,379): 9.8–11.9%.
- Cost: on a +7.00% day like 23 Nov, the book gains US$144 (40%) or US$166 (35%) less. Fees and tax are not on file.
- **Puts:** impractical. One contract covers about US$62,653 of QQQ, 13.5× the position.

## 5. Margin debit at Futu

Futu's margin cannot be switched off (Owner, 17 Dec). **A price fall alone cannot create a debit:** the QQQ is fully paid, so the most it can lose is US$4,640. A debit arises only from:
1. a buy larger than settled USD cash (buying power includes margin);
2. a USD buy paid for with HKD that has not been converted (the AVGO case, CRO §3);
3. a fee charged when there is no USD cash.

Once a debit exists, a QQQ fall can trigger a margin call. L-1 to L-5 apply.

## 6. Assumptions

- Unknown: share count, purchase date, cash currency (treated as fixed USD).
- Drawdown is measured from 16 Dec. If QQQ was bought before 6 Oct, the book is already in drawdown.
- Webull is the only price source. 27 Nov is present (650.99); 26 Nov was Thanksgiving.
- No 2000–02, 2008 or 2020 in the data: tails understated.

*The AI cannot predict markets. Research, not advice.*

*CEO corrections, 17 Dec, from Ai 管理層's audit (`reports/committee/2026-12-17-googl-nvda-audit.md`, PASS WITH CORRECTIONS):*
- *F4 (:25): VB-2 was not approved by the Owner on 17 Dec; the "0.34% left" line is information only (CRO addendum §A).*
