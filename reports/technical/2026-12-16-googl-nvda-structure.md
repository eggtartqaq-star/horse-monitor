# GOOGL + NVDA: market structure
**Tim Cook, Dept. 5** · 16 Dec 2026 · bars to the 15 Dec close (datapack); hand arithmetic, re-check by script. Research only; no buy or sell call.

## Structural regime
- **GOOGL: downtrend on support.** Swing highs 407.79 (18 May) → 275.28 (14 Dec); floor 262.07–264.02, tested four times since 20 Nov.
- **NVDA: downtrend, support broken.** Swing highs 242.98 (6 Oct) → 129.67 (14 Dec); 15 Dec closed 119.22, under the 20 Nov low (124.30).
- **Market:** QQQ swing highs 762.86 → 650.16; floor 606.23 (20 Nov), 3.2% below the 15 Dec close. SPY closed 0.3% above its 20 Nov low (686.75). Since the 20 Nov close: QQQ +3.0%, NVDA −4.9%, GOOGL −0.9%; others lead (no breadth data).

## Key levels (adjusted bars)
| | Above | Below |
|---|---|---|
| GOOGL | 275.28; 301.45 (failed-rally high) | 262.07 (52-wk low); 259.05 (unfilled gap edge, 27 Oct 2025) |
| NVDA | 124.30 (broken support); 129.67 | 119.11 (52-wk low); 116.17 (unfilled gap edge, 12 May 2025) |

## Breakout / breakdown quality
- **GOOGL: not broken.** 15 Dec closed at its low on 30.0M (20-day mean 37.4M). Valid break: close < 262.07 on above-mean volume, not reclaimed next session. The 30 Nov +7.3% rally (70.5M) failed by 11 Dec.
- **NVDA: valid on structure.** 304.3M is under the 20-day mean (333.3M, inflated by 20/23 Nov) but 3.0× the 1–28 Oct mean (100.5M).
- **Data flag:** NVDA −14.0% on 20 Nov, then opened +33.1% on 23 Nov (QQQ +7.8%, SPY +5.0%). Same vendor: consistent, not verified.

## Gap risk and co-movement
- **Post-earnings opens** (`*_earnings.json` dates): GOOGL −6.1% (23 Jul), −11.7% (29 Oct); NVDA +6.3% (27 Aug), +2.4% (18 Nov).
- **NVDA gaps ignore the calendar:** 6 of 20 sessions (9 Nov–7 Dec) opened ≥ 6.5% off the prior close; none was a report day.
- **MU** reports after the 17 Dec close ([Micron IR](https://investors.micron.com/news/press-release/2026/Micron-Technology-to-Report-Fiscal-First-Quarter-Results-on-December-17-2026/default.aspx), search extract). Fri 18 Dec: reaction, monthly expiry, last close before the Nasdaq-100 reconstitution ([Nasdaq](https://ir.nasdaq.com/news-releases/news-release-details/nasdaq-announces-annual-reconstitution-nasdaq-100-indexr), search extract; site unreachable). NVDA, MU, AMD, AVGO: 15.62% of QQQ.
- **β vs SPY** (datapack): GOOGL 1.246 (Blume 1.165, corr 0.596); NVDA 2.043 (1.698, 0.724). 3–15 Dec: QQQ and SPY −6.8%, GOOGL −9.9%, NVDA −20.8%, beyond β. β vs QQQ not computed.

## QQQ concentration
- NVDA 5.14% (Webull top 10, 16 Dec). **Alphabet absent**: each line ≤ 2.98% (AVGO, #10). Possible cause [estimate]: Alphabet ≈ $3.25tn vs NVDA ≈ $2.92tn (datapack price × shares) → ≈5.7%, ≈2.9% per line (GOOGL, GOOG), just under the cut-off. Unconfirmed (invesco.com blocked). Change column ≈0.172 on every line: likely an artifact.
- This list cannot settle the Owner's 17 Dec look-through (GOOGL + GOOG one name); weights reset 21 Dec.
- Owner's QQQ ≈ US$4,640 (Owner estimate): NVDA ≈ US$239, Alphabet ≤ US$277 [D].

## Liquidity and execution notes for 死潘狗 and Messi
- **Liquidity:** 20-day mean 37.4M GOOGL (≈ $9.8bn) and 333.3M NVDA (≈ $39.7bn) at 15 Dec closes. 1–3 shares is < 0.00001% of a day: cost is spread and gaps, not depth. No bid/ask on file: Messi pulls a read-only quote at ticket time (firm assumes 10 bp/side).
- **Fees:** US$0 commission and platform fee; US$0.00–0.03 regulatory fee per order seen (`reports/risk/2026-11-28-v1-fee-evidence.md`).
- **Gate:** CRO 16 Dec, verbatim: "**GOOGL / NVDA: no room.**" Funding: `reports/risk/2026-12-16-owner-portfolio-cro.md` §3, L-1–L-5, in full (L-009).
- **Window:** none before Mon 21 Dec 09:30 ET (E-2), the reconstitution open. Holidays are thin: 24 Dec 2025 had GOOGL 10.1M, NVDA 65.5M, each file's low.
- **Order:** limit, DAY, regular hours only (5 Nov overnight buy paid US$0.02; regular-hours US$0.00). Avoid the first minutes after a gap open; resting buy limits fill mostly on down-gaps.

*AI limit: cannot predict markets; levels describe the past.*
