# MRVL vs AMD: AI accelerator stack, capex cycle, correlation

**Analyst:** Elon Musk, Industry Research · **Date:** 2026-12-04 (intraday; the 4 Dec close is not final)
**Builds on:** `reports/industry/2026-07-19-mrvl-custom-silicon.md` · `memory/decisions/2026-07-28-five-name-review-no-action.md` · `reports/macro/2026-12-04-regime-semis.md`

**Tags.** [P] company or filing text, *as returned by web search*: direct fetches of investor.marvell.com and sec.gov failed because those hosts are not in the allowed network list, so they must be allowed before these figures can be re-verified. [S] press. [D] Webull read-only data pulled 2026-12-04, or a firm data file. [C] my computation. [E] estimate. The session's web-search budget ran out, so items marked **NOT OBTAINED** are still open.

## 1. Sector view
**AI accelerators & interconnect: NEUTRAL, confidence 60%.** This is a downgrade from July's OVERWEIGHT (65%).
- **Why I downgraded.** In July I set an automatic downgrade if any hyperscaler cut its capex guidance. Microsoft has trimmed its calendar-2026 figure from ~$175B to ~$170B [P7]. Management blames delayed third-party capacity, which makes it a timing slip rather than a demand cut. I am still applying my own rule.
- **Why not UNDERWEIGHT.** No hyperscaler has cut its 2027 plans; all four still describe 2027 spending as higher. Both suppliers also raised their guidance this quarter.
- **For the Owner's diversification question:** neither name diversifies away from AVGO. Each is the same hyperscaler-capex bet with a higher beta (§6).

## 2. Position in the stack
| | AMD | MRVL |
|---|---|---|
| Sells | Merchant GPUs (Instinct MI450 series; MI455X volume shipments began in Q3; Helios racks) and EPYC CPUs [P6] | Custom XPUs (ASICs) with attached I/O, electro-optic DSPs and interconnect. Lumentum (lasers, transceivers, optical switching) is pending [S5] |
| Competitors | NVIDIA, the merchant leader. AVGO/MRVL custom ASICs compete as substitutes. Intel Xeon and the hyperscalers' own Arm CPUs compete with EPYC | AVGO (~70% of custom ASICs vs MRVL ~20–25%, per the July report). Alchip, GUC and MediaTek. Hyperscalers' in-house teams. AVGO again in optical DSPs. After the deal, also the module makers that buy MRVL's DSPs [S5] |
| Pricing power | NVIDIA sets the price; AMD is the second source | Hyperscalers: they rotate design partners, and MRVL lost two compute dies in 2025–26 (July report) |
| Life-cycle stage | Merchant AI GPU: growth (data center +97% y/y) | Custom ASIC: early-to-mid growth. Scale-up optics: emerging, from zero this fiscal year to a $1B run-rate by end-FY28 [P3] |

## 3. Capex dependence and customer concentration
| | AMD Q3'26 (quarter to 26 Sep) | MRVL FQ3'27 (quarter to 31 Oct) |
|---|---|---|
| Revenue | $13.377B, +45% y/y [P6] | $3.155B, +52% y/y [P1] |
| Data center | $8.546B, +97% y/y; **63.9%** of revenue [P6, C] | $2.650B, +75% y/y; **84.0%** of revenue [P1, C] |
| Next-quarter guide | ~$17B ±3% (+66% y/y) [P6] | $3.9B ±5% [P1] |
| GAAP operating margin | 21.2% [D, C] | 20.4% [D, C] |
| Cash | FCF $554M, down from $1.53B a year earlier (inventory build) [P6] | Record operating cash flow, $775.5M [P1] |
| Named customers | Helios systems are running at Anthropic, Meta, Microsoft, OpenAI and OCI [P6] | XPU-attached programs at all four US hyperscalers [P3] |
| Concentration in filings | **NOT OBTAINED** (10-Q unreachable) | FY26 10-K: top-10 customers 82% of revenue, two customers ≥10% each (July report). Q3 10-Q update **NOT OBTAINED** |

**What this means:**
- **MRVL is the purer capex play.** AMD has ~36% of revenue outside the data center [C], but that is client and gaming, which face the real-income squeeze Peterson flags.
- **AMD's AI customers include frontier labs.** Today the WSJ reported OpenAI's annualised revenue at ~20% below its internal Q4 target [S11]. Intraday, AMD is −7.5% and MRVL −4.6% [D].

## 4. MRVL since July: is there a documented re-rating?
**For: the fundamentals have been revised up, and the revisions are documented.**
- FY28 revenue outlook: ~$16.5B (the July basis), then ~$18B, then $20B (October Investor Day), now **>$22B** (Q3 call) [P3, S4]. That is ≥33% above the July basis [C].
- Custom silicon: >$12B in FY29, up from >$10B. A new tier-one XPU program starts ramping in 2H FY28 [P3].
- Quarterly revenue rose from $2.418B (FQ1) to $3.155B (FQ3), and GAAP operating margin from 14.0% to 20.4% [D, C].

**Against: the share price and the per-share base have been marked down.**
- **Lumentum deal, all-stock, ~$115B enterprise value** (announced 2 Nov). Terms: 4.5 MRVL shares per Lumentum share, with MRVL holders owning ~67% of the combined company [S5]. That implies roughly 49% more shares, ~1.3B in total [E]. Close is now targeted by end-2027 [P1]. MRVL fell 31.9% between the 28 Oct and 2 Nov closes [D, C].
- At $154.03, MRVL is 18% below the July veto price of $188.68, while the FY28 outlook rose ≥33% [D, C]. Across the print (1 Dec close to 4 Dec intraday) it is **+0.2% net** [D, C].
- **Management's own model assumes hyperscaler capex growth slows to 15–20% from 2028** [P3].
- The three sockets named in the decision record (Trainium 4 NPO, Maia 300, Merope): status **NOT OBTAINED**. I found no third loss, but that is not confirmation.

**My read.** The business inputs have been documented upward. The per-share base has not, because of the Lumentum share issuance. Whether this meets the decision record's "documented re-rating" clause is for 𢦀鳩仔 and John to decide, after a valuation re-run on the post-deal share count. Until then, the decision record keeps the CRO veto in force.

## 5. The cycle: what 2027 capex looks like
| Company | 2026 guide (October round) | 2027 signal |
|---|---|---|
| Amazon | ~$220B, held | "Significantly"/"meaningfully" more; press wording differs [S8] |
| Alphabet | $195–205B, held | "Increase significantly"; no figure given [S9] |
| Microsoft | Calendar-2026 ~$170B (July: ~$175B); Q2 FY27 ">$50B" | No figure obtained [P7] |
| Meta | $135–145B (was $130–145B) | No figure; "continue investing aggressively"; new non-voting stock, partly to fund AI build [P10] |

- **The October round raised no top end.** The sum is $720–740B [C].
- **Evidence for a slowdown in 2027:**
  - Free cash flow is under strain: Alphabet's Q3 FCF was −$9.1B [S9]; Amazon's trailing-twelve-month FCF is −$42.4B [S8]; Microsoft's Q1 FY27 FCF fell 27%, with capex at 69% of operating cash flow [P7].
  - Meta is creating new stock partly to raise capital.
  - The Fed's minutes flag wider credit spreads for AI-related borrowers [S11].
  - OpenAI's revenue is reported short of target [S11].
  - 2026 capex grew ~77% (July report), so even a "significant" rise in 2027 means slower growth [E].
- **Evidence against:**
  - All four companies point up for 2027 and none has cut.
  - AMD guides +27% quarter on quarter.
  - MRVL has raised its FY28 outlook three times.
- **My call:** on current evidence, 2027 brings slower growth, not lower dollars [E]. The hard numbers arrive with Q4 results in late Jan–Feb 2027. The stocks trade on the *rate of change* of capex, and that is now falling [E]. This is a **cyclical** call. The **secular** shift, ASICs taking share and optics moving into scale-up, is intact.

## 6. Correlation: the diversification question
| Window | MRVL–AMD | MRVL–AVGO | AMD–AVGO |
|---|---|---|---|
| Monthly: 14 returns, 30 Sep 2025–23 Nov 2026 | 0.74 | 0.40 | 0.65 |
| Daily: 21 returns, 26 Oct–23 Nov 2026 | 0.82 | 0.75 | 0.90 |

These are [C], computed from the Webull bars and `strategy/v6.6/data/AVGO.csv`, whose last bar is 23 Nov. Over the daily window, the daily standard deviation was 8.7% for MRVL, 8.2% for AMD and 5.2% for AVGO. Beta to AVGO was 1.25 for MRVL and 1.41 for AMD.
- **Sell-offs hit all three together:**
  - 5 Nov: MRVL −16.4%, AMD −17.3%, AVGO −10.4%.
  - 20 Nov: MRVL −11.7%, AMD −13.3%, AVGO −12.2% [D, C].
- **MRVL's low monthly correlation with AVGO comes from MRVL's own news, not from hedge value.** In June MRVL was +45% while AVGO was −15%. In July MRVL was −37% against +3%. In Lumentum week it was −32% against −8% [C]. This is extra single-name risk. It does not offset AVGO in a capex drawdown.
- **Conclusion:** swapping AVGO for either name adds risk per dollar within the same cluster. MRVL also competes directly with AVGO, so the underlying business exposure is nearly the same.
- **Limits:** the samples are small. A correlation of 0.40 from 14 points has a 95% band of roughly −0.2 to 0.8 [C]. 賭馬狗 should re-run this on full daily data.

## 7. Swing trade vs long-term holding (industry lens only)
- **Swing trade.**
  - Both stocks are trading on the rates and capex tape, not on their own results: MRVL's beat-and-raise netted +0.2%.
  - The catalysts are macro: FOMC (9 Dec), MU (17 Dec, after the close), hyperscalers' 2027 guides (late Jan–Feb), and the next prints, ~early Feb for AMD and ~early Mar for MRVL [E; Webull lists neither date].
  - With a daily standard deviation of 8–9%, a meaningful stop has to be wide.
  - At this horizon, industry research gives little edge.
- **Long-term holding.** The thesis has to rest on secular change and has to survive a slowdown in 2027–28.
  - **AMD** has the broader base: ~36% of revenue outside the data center and five named Helios customers. But it is NVIDIA's second source, so it does not set prices.
  - **MRVL** has stronger guidance momentum and owns the stickier interconnect layer. But 84% of revenue is data center, its top-10 customers took 82% (FY26), and a share-issuing merger is open through end-2027. A long-term holder is underwriting that integration too.
- **On industry structure alone,** AMD's revenue base fits a long holding period with fewer single events, and MRVL's is more event-driven. The committee and the Owner decide.

## 8. What would change this view
- **Upgrade to OVERWEIGHT:** the Q4 guides put 2027 capex at +30% or more with FCF stabilising, and MU confirms AI demand on 17 Dec.
- **Downgrade to UNDERWEIGHT:** any of the four guides 2027 capex at or below 2026 in dollars; a frontier lab cuts its compute commitments (watch AMD's Helios commentary); MRVL loses a third socket; or the Lumentum terms change.

**AI limits** (`knowledge/ai-limitations.md`): the AI cannot predict markets. Several primary documents here were read only through search extracts. The correlations come from small samples.

## Sources
1. Marvell FQ3 FY27 release, 1 Dec 2026: [IR](https://investor.marvell.com/news-events/press-releases/detail/1045/marvell-technology-inc-reports-third-quarter-of-fiscal-year-2027-financial-results-and-provides-update-on-lumentum-transaction) · [Ex. 99.1](https://investor.marvell.com/sec-filings/all-sec-filings/content/0001104659-26-133339/tm2630963d1_ex99-1.htm)
2. Webull read-only data pack, pulled 2026-12-04, and the daily bars in the same folder
3. Marvell Q3 FY27 call: [Motley Fool transcript](https://www.fool.com/earnings/call-transcripts/2026/12/02/marvell-mrvl-q3-2027-earnings-call-transcript/) · [Form 425, 2 Dec](https://www.sec.gov/Archives/edgar/data/0001835632/000110465926133817/tm2630233d7_425.htm)
4. [GuruFocus call highlights](https://www.gurufocus.com/news/9233788/marvell-technology-inc-mrvl-q3-2027-earnings-call-highlights-record-316-billion-revenue-data-center-surge-and-a-raised-22-billion-fiscal-2028-outlook)
5. Lumentum deal: [SiliconANGLE, 2 Nov](https://siliconangle.com/2026/11/02/marvell-to-acquire-optical-component-maker-lumentum-in-massive-115b-deal/) · [HPCwire (company release)](https://hpcwire.com/off-the-wire/marvell-to-acquire-lumentum-in-all-stock-transaction) · [Light Reading](https://lightreading.com/optical-networking/marvell-lumentum-deal-tests-whether-ai-optics-go-single-vendor)
6. AMD Q3 2026, 3 Nov: [8-K Ex. 99.1](https://www.sec.gov/Archives/edgar/data/0000002488/000000248826000188/q32026991.htm) · [Constellation Research](https://www.constellationr.com/insights/news/amd-q3-shines-data-center-revenue-nearly-doubles)
7. Microsoft FY27 Q1 call, 28 Oct: [Microsoft IR](https://www.microsoft.com/en-us/investor/events/fy-2027/earnings-fy-2027-q1), via `reports/equity/2026-11-25-msft-financials-update.md`
8. Amazon Q3, 29 Oct: [AP via NY1](https://ny1.com/nyc/all-boroughs/ap-top-news/2026/10/29/amazons-3q-results-miss-analysts-estimates-but-posts-solid-sales-gains-in-cloud-computing-unit) · [Constellation Research](https://www.constellationr.com/insights/news/aws-q3-revenue-growth-surges-39-capex-stings-amazons-cash-flow)
9. Alphabet Q3, 28 Oct: [9to5Google](https://9to5google.com/2026/10/28/alphabet-q3-2026-earnings/) · [Neoteo](https://www.neoteo.com/en/alphabets-q3-2026-results-search-and-cloud-grow-free-cash-flow-is-negative)
10. Meta Q3 2026 release: [Finviz](https://finviz.com/news/405782/meta-reports-third-quarter-2026-results) · [MediaPost](https://www.mediapost.com/publications/article/418930/meta-q3-boosts-ai-spend-ad-biz-users.html)
11. `reports/macro/2026-12-04-regime-semis.md`: [CNBC on OpenAI and the WSJ report, 4 Dec](https://www.cnbc.com/2026/12/04/openai-revenue-target-wsj.html) · [Fed minutes, October](https://www.federalreserve.gov/monetarypolicy/fomcminutes20261028.htm)

Research and decision support, not financial advice.
