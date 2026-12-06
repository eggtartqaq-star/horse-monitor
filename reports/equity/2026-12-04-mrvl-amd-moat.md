# MRVL vs AMD — Economic Moat Comparison
**Analyst:** 菲比斯 (Dept 2, Moat) · **Date:** 2026-12-04 · **Prior:** `reports/equity/2026-07-19-mrvl-moat.md`; first moat coverage of AMD.
**Reference prices (4 Dec intraday, not final):** MRVL $154.03, AMD $453.60 [W]. No score below uses price.

**Sourcing.** `www.sec.gov` and `investor.marvell.com` are outside this session's allowed network domains, so no filing was opened directly. The figures are search-engine extractions of the cited primary documents, plus the CEO's Webull read-only pack [W]. "calc" marks my own arithmetic.

## 1. Verdict
| | AMD | MRVL |
|---|---|---|
| Moat | **Narrow, widening** | **Narrow, stable** (July: eroding) |
| Business-quality score (moat input to Axis A) | **60** | **46** |
| Required margin of safety | **30%** | **40%** while the Lumentum deal is pending |

## 2. ROIC gate (GAAP, pre-tax; invested capital = equity + debt)
| | AMD (to 26 Sep 2026) | MRVL (to 31 Oct 2026) |
|---|---|---|
| TTM operating income [W] | $8,050M | $1,847M |
| Invested capital | $68.4B + $7.1B debt = $75.5B [A3][A2] | $19.07B + $4.96B = $24.0B [M2] |
| ROIC, TTM (calc) | **10.7%** | **7.7%** |
| Latest quarter ×4 (calc) | 15.0% | 10.7% |
| Acquisition goodwill (+intangibles) as share of capital | 54% ($25.5B + $15.1B) [A3] | 58% (goodwill $13.98B alone) [M2] |
| GAAP gross margin, year on year [W] (calc) | 51.7% → 53.9% | 51.6% → 52.8% |

The firm's July working cost of capital is about 10–11% (not re-fetched). On that basis AMD now passes, and MRVL has only reached it on the latest quarter. Comparing pre-tax returns with that figure flatters both. On tangible capital AMD earns about 29% pre-tax (calc, estimate, with about $2.1B a year of amortisation added back [A3]). The drag on AMD's return is the Xilinx price, not the business. AMD's equity figure cross-checks against Webull book value (about $68.0B, calc).

**Correction to July:** that report put MRVL goodwill at $13,883.5M on 31 Jan 2026. The 10-Q shows $11,062.2M at that date, with about $2.8B added by Celestial AI and XConn in FQ1'27 [M2]. The July conclusion is unchanged.

## 3. AMD — evidence by source
- **x86 duopoly and EPYC (IP, switching costs): NARROW.** AMD's share is widening, but the x86 market is eroding. AMD had 35.5% of x86 server units in Q3 2026, against 27.8% a year earlier (Mercury Research) [R1]. *Counter:* Arm reached 17.7% of all server CPU units in Q1 2026, up from 11.5% (UBS) [R2], and claims more than half of top-hyperscaler servers (Arm's own claim) [R3].
- **ROCm vs CUDA: NONE.** ROCm is viable for inference, but CUDA leads in training and libraries [O] (secondary source, low confidence). ROCm closes a gap; it is not a moat.
- **MI-series: NONE yet. AMD's place is bought by its customers.** Data Center revenue was $8.5B (+97% year on year), and the segment's operating margin rose from 25% to 34% [A1][A2]. Anthropic plans up to 2 GW of MI450 [A4]. *Strongest counter-evidence:* to win OpenAI's 6 GW order, AMD issued OpenAI a warrant for up to 160M of its own shares [A5]. A supplier with a moat does not pay its customer in equity. NVIDIA's gross margin is 74.8%, against AMD's 53.9% [N1][W].
- **Embedded (Xilinx FPGAs): NARROW.** Q3 operating margin was 41% (calc from [A2]).

## 4. MRVL — evidence by source
- **Custom XPU design wins: NARROW, now stable.** I found **no confirmed socket loss since July.** Google expanded its agreement in August 2026 [M4]. A new tier-1 XPU ramps in the second half of FY28, and XPU-attached programs span all four US hyperscalers [M3]. *Counter:* FY27 custom growth is guided at only >20%, against 75% growth in data center [M1][M3]. The bull case rests on management targets (>2x in FY28, >$12B in FY29), not on booked revenue. The Trainium 3/4 and Microsoft–Broadcom reports remain unresolved [M6]. **The kill trigger (a third lost socket) has not fired.**
- **Electro-optics: NARROW, stable to widening.** Management targets scale-out interconnect revenue to roughly double in both FY27 and FY28, and scale-up optics to pass a $1B run-rate by the end of FY28 [M3]. The Lumentum deal [M5] adds lasers, the scarce input, and hedges against co-packaged optics: $115B implied enterprise value, all stock, about 33% of the combined company to Lumentum holders, closing in the first half of 2028. *Counter:* it multiplies MRVL's invested capital several-fold (calc, approximate), pushing GAAP ROIC further below the cost of capital.
- **Scale: NONE.** Broadcom's AI revenue was $16.7B in the quarter to 2 Aug 2026, 73% of it custom XPUs (about $12.2B, calc) [V1]. That is about 4x MRVL's total quarterly revenue [M1].

## 5. Threats and five-year durability
**AMD.**
- (1) NVIDIA: $107.6B of data-center revenue in one quarter [N1], about 13x AMD's. Its Vera Rubin racks ship with NVIDIA's own Arm CPU, so a lost GPU socket is also a lost CPU socket.
- (2) Hyperscaler in-house silicon: Broadcom's custom XPUs out-sell AMD's whole data-center segment [V1].
- (3) Arm servers (section 3).
- *Disruption case at full strength:* AI data centers become NVIDIA racks plus custom ASICs plus Arm host CPUs. x86 retreats to enterprise. AMD's GPU survives as the second source buyers use to discipline NVIDIA's prices, and AMD pays for that position in warrants.
- *Five years:* the CPU franchise lasts. The GPU position lasts only while buyers want a second merchant supplier.

**MRVL.**
- (1) Broadcom's scale, and customers' buying power: Broadcom's own 10-Q says top customers demand price concessions and leasing of XPUs or racks [V1].
- (2) In-house teams and Taiwanese design houses re-bid every generation.
- (3) Lumentum deal risk: a long regulatory path, dilution, and dependence on synergies [M5].
- *Disruption case at full strength:* custom silicon becomes low-margin design services, and co-packaged optics move inside switches owned by NVIDIA or Broadcom. Marvell gives away a third of itself for lasers at a cycle peak.
- *Five years:* optics last. Custom work must be re-won every generation.

## 6. Ten-year test
- **AMD** must hold enterprise x86 and at least a third of hyperscaler host CPUs, bring ROCm to parity in training, and win GPU orders without warrants.
- **MRVL** must win at least one flagship XPU per generation, win the co-packaged optics socket, and earn post-Lumentum GAAP ROIC above its cost of capital. It has never done the last.

## 7. Scores and margin of safety
| Component (0–20) | AMD | MRVL |
|---|---|---|
| Returns on capital | 11 | 7 |
| Customer captivity | 12 | 10 |
| Pricing power | 12 | 11 |
| Durability vs competitors | 13 | 8 |
| Durability vs technology shift | 12 | 10 |
| **Total** | **60** | **46** |

These are the moat inputs to Axis A. 巴爺爺, Peter and Elon Musk still need to score; none of them have filed on AMD. Calibration anchors: AAPL 76, MSFT 74, 6160.HK 68 (30% margin of safety).
- **AMD: 30%** below 𢦀鳩仔's central value. Raise it to **35%** if that value treats the Q4-2026 run-rate as mid-cycle.
- **MRVL: 40%** below a **pro-forma, post-Lumentum** central value. That is 35% for the improved custom business plus 5 points for the pending deal. Do not value MRVL standalone.
- **Contested calibration.** Both figures sit on the 25–60% schedule disputed in the 2026-07-28 decision record. If the Owner rules, move both. The robust finding is the ordering: AMD needs the smaller margin.
- **Swing vs long-term.** The margin of safety applies to a long-term holding; over a swing horizon the moat does not decide the outcome. Both names trade as one AI-capex bet (4 Dec intraday: AMD −7.5%, MRVL −4.6%, AVGO −7.7% [W]). The AI cannot predict prices (`knowledge/ai-limitations.md`).
- **Anti-anchoring (L-003).** My upgrade of the July erosion call rests on finding no evidence of further losses, from web searches only. A confirmed loss of Trainium 4 or Maia reverses it.

## Sources
[W] Webull read-only pack, pulled 2026-12-04 (CEO). [A1] [AMD Q3-26 8-K ex-99.1, 3 Nov 2026](https://www.sec.gov/Archives/edgar/data/0000002488/000000248826000188/q32026991.htm). [A2] [AMD Q3-26 slides](https://www.sec.gov/Archives/edgar/data/2488/000000248826000188/amdq32026earningsslidesf.htm). [A3] [AMD 10-Q, 26 Sep 2026](https://www.sec.gov/Archives/edgar/data/0000002488/000000248826000191/amd-20260926.htm). [A4] [AMD Q3-26 call (AMD IR)](https://d1io3yog0oux5.cloudfront.net/_3fb1e66d3f389cfdf6714a51b15b1f92/amd/db/841/9247/webcast_transcript/AMD_Q3_2026_Earnings_Call.pdf). [A5] [AMD–OpenAI 8-K, 6 Oct 2025](https://ir.amd.com/financial-information/sec-filings/content/0001193125-25-230895/d28189dex991.htm). [M1] [Marvell Q3 FY27 release, 1 Dec 2026](https://investor.marvell.com/_assets/_ac63ce90d1ff746d1c2ef175708539b7/marvell/news/2026-12-01_Marvell_Technology_Inc_Reports_Third_Quarter_of_1045.pdf). [M2] [Marvell 10-Q, 31 Oct 2026](https://www.sec.gov/Archives/edgar/data/0001835632/000183563226000034/mrvl-20261031.htm). [M3] [Marvell Q3 FY27 call](https://www.fool.com/earnings/call-transcripts/2026/12/02/marvell-mrvl-q3-2027-earnings-call-transcript/). [M4] [Marvell Q2 FY27 call, 27 Aug 2026](https://stockanalysis.com/stocks/mrvl/transcripts/681364-q2-2027/). [M5] [Lumentum 8-K ex-99.1, 2 Nov 2026](https://www.sec.gov/Archives/edgar/data/0001633978/000119312526442758/d163169dex991.htm); [Benzinga](https://benzinga.com/analyst-stock-ratings/price-target/26/12/63800004/marvells-11b-lumentum-synergy-target-divides-analysts-despite-stronger-growth-outlook). [M6] [Sherwood (Benchmark)](https://sherwood.news/markets/marvell-sinks-after-benchmark-cuts-company-saying-that-it-lost-its-amazon/); [Yahoo (Microsoft–Broadcom)](https://ca.finance.yahoo.com/news/marvell-stock-falls-microsoft-broadcom-130614842.html). [V1] [Broadcom Q3 FY26 8-K](https://www.sec.gov/Archives/edgar/data/0001730168/000173016826000076/avgo-08022026x8kxex99.htm); [10-Q](https://www.sec.gov/Archives/edgar/data/0001730168/000173016826000080/avgo-20260802.htm); [Converge Digest](https://convergedigest.com/broadcom-q3-2026-ai-semiconductor-xpu-networking/). [N1] [NVIDIA Q3 FY27 8-K](https://www.sec.gov/Archives/edgar/data/0001045810/000104581026000088/q3fy27pr.htm). [R1] [HotHardware (Mercury)](https://hothardware.com/news/amd-snipes-more-server-cpu-share-intel-rallies-desktop-market). [R2] [Yahoo (UBS)](https://finance.yahoo.com/markets/stocks/articles/amd-arm-extend-server-market-103040309.html). [R3] [TokenPost (Arm claim)](https://www.tokenpost.com/news/business/49567). [O] [Thunder Compute](https://www.thundercompute.com/blog/rocm-vs-cuda-gpu-computing).

Research and decision support, not financial advice.

---

**Correction 2026-12-06 (CEO, per Ai 管理層 audit `reports/committee/2026-12-04-mrvl-amd-research-audit.md`): Lumentum closing date.** The 2 Nov release says **H1 2028**. A 1 Dec search extract has the CEO aiming for end-2027. The S-4 outside date is reportedly 1 Nov 2027, extendable to Aug 2028 (search extract, unverified). Read every closing-date mention in this report this way.

**Also (2026-12-06):** any line saying the other analysts have not yet filed on AMD is out of date. Financials, management, valuation and technicals for AMD were all filed on 4 Dec.
