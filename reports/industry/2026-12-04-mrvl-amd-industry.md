# MRVL vs AMD: AI accelerator stack, capex cycle, correlation

**Analyst:** Elon Musk, Industry Research · **Date:** 2026-12-04 (intraday; the 4 Dec close is not final)
**Builds on:** `reports/industry/2026-07-19-mrvl-custom-silicon.md` · `memory/decisions/2026-07-28-five-name-review-no-action.md` · `reports/macro/2026-12-04-regime-semis.md`

**Tags:**
- **[P]** Company or filing text *as returned by web search*. Direct fetches of investor.marvell.com and sec.gov failed because those hosts are not in the allowed network list. They need to be allowed before these figures can be re-verified.
- **[S]** Press.
- **[D]** Webull read-only, pulled 2026-12-04, or a firm data file.
- **[C]** My computation.
- **[E]** Estimate.

The session's web-search budget ran out, so items marked **NOT OBTAINED** are still open.

## 1. Sector view
**AI accelerators & interconnect: NEUTRAL, confidence 60%. This is a downgrade from July's OVERWEIGHT (65%).**
- **Why I downgraded:** my July trigger for an automatic downgrade was "any hyperscaler capex-guidance cut". Microsoft has trimmed calendar-2026 capex from ~$175B to ~$170B [P7]. Management blames delayed third-party capacity, which makes it a timing slip, but I am applying my own rule.
- **Why not UNDERWEIGHT:** no hyperscaler has cut 2027, and both suppliers raised their guidance this quarter.
- **Neither name diversifies away from AVGO.** Both are the same capex bet with a higher beta (§6).

## 2. Position in the stack
| | AMD | MRVL |
|---|---|---|
| Sells | Merchant GPUs (MI450 series; MI455X volume shipments began in Q3; Helios racks) and EPYC CPUs [P6] | Custom XPUs, the I/O attached to them, electro-optic DSPs and interconnect. Lumentum (lasers, transceivers) is pending [S5] |
| Competitors | NVIDIA, the leader. AVGO/MRVL custom ASICs as substitutes. Intel and the hyperscalers' own Arm CPUs | AVGO (~70% of custom ASICs vs MRVL ~20–25%, July report). Alchip, GUC, MediaTek. Hyperscalers' in-house teams. After the deal, its own DSP customers (module makers) [S5] |
| Pricing power | NVIDIA sets it; AMD is the second source | Hyperscalers. They rotate design partners: MRVL lost two compute dies in 2025–26 |
| Life-cycle | Growth (data center +97% y/y) | Custom ASIC: early-to-mid growth. Scale-up optics: emerging, from zero this fiscal year to a $1B run-rate by end-FY28 [P3] |

## 3. Capex dependence and customer concentration
| | AMD Q3'26 (quarter to 26 Sep) | MRVL FQ3'27 (quarter to 31 Oct) |
|---|---|---|
| Revenue | $13.377B, +45% y/y [P6] | $3.155B, +52% y/y [P1] |
| Data center | $8.546B, +97%; **63.9%** of revenue [P6, C] | $2.650B, +75%; **84.0%** of revenue [P1, C] |
| Next-quarter guide | ~$17B ±3% [P6] | $3.9B ±5% [P1] |
| Cash | FCF $554M, vs $1.53B a year earlier [P6] | Record operating cash flow, $775.5M [P1] |
| Named customers | Helios running at Anthropic, Meta, Microsoft, OpenAI, OCI [P6] | XPU-attached programs at all four US hyperscalers [P3] |
| Concentration in filings | **NOT OBTAINED** | FY26 10-K: top-10 customers 82% of revenue, two ≥10% (July report). Q3 update **NOT OBTAINED** |

- **MRVL is the purer capex play.** AMD's ~36% of revenue outside the data center [C] is in client and gaming, which face a squeeze on real incomes.
- **AMD's buyers include frontier labs.** Today's WSJ report puts OpenAI's revenue ~20% below its internal target [S11]. Intraday, AMD is −7.5% and MRVL −4.6% [D].

## 4. MRVL since July: is there a documented re-rating?
**For: the fundamentals are up, and documented.**
- FY28 revenue outlook: ~$16.5B (July basis), then ~$18B, then $20B (Investor Day), now **>$22B** [P3, S4]. That is ≥33% above the July basis [C].
- Custom silicon: >$12B in FY29, up from >$10B. A new tier-one XPU program starts ramping in 2H FY28 [P3].
- From FQ1 to FQ3, revenue rose from $2.418B to $3.155B and GAAP operating margin from 14.0% to 20.4% [D, C].

**Against: the price and the per-share base are down.**
- **Lumentum deal, all-stock, ~$115B enterprise value** (2 Nov). After the deal, MRVL holders own ~67% [S5], which implies ~49% more shares [E]. The deal is targeted to close by end-2027 [P1]. MRVL fell 31.9% between the 28 Oct and 2 Nov closes [D, C].
- At $154.03, MRVL is 18% below the July veto price of $188.68 [D, C], even though the outlook rose ≥33%. It is +0.2% net across the print (1 Dec close to now) [D, C].
- **Management's own model has hyperscaler capex growth slowing to 15–20% from 2028** [P3].
- Status of the three binding sockets (Trainium 4, Maia 300, Merope): **NOT OBTAINED**. I found no third loss, but that is not confirmation.

**My read:** the business inputs are documented upward. The per-share base is not, because of the Lumentum share issuance. Whether the re-rating clause is met is for 𢦀鳩仔 and John to decide, after a valuation on the post-deal share count. Until then the CRO veto stands.

## 5. The cycle: 2027 capex
| Company | 2026 guide (October round) | 2027 signal |
|---|---|---|
| Amazon | ~$220B, held | "Significantly"/"meaningfully" more [S8] |
| Alphabet | $195–205B, held | "Increase significantly"; no figure [S9] |
| Microsoft | Calendar 2026 ~$170B (July ~$175B); Q2 FY27 ">$50B" | NOT OBTAINED [P7] |
| Meta | $135–145B (was $130–145B) | No figure; new non-voting stock, partly to fund the AI build [P10] |

- **No top end was raised in October.** The sum is $720–740B [C].
- **For a 2027 slowdown:**
  - Funding strain. Alphabet's Q3 FCF was −$9.1B [S9]. Amazon's trailing-twelve-month FCF is −$42.4B [S8]. Microsoft's Q1 FCF fell 27%, with capex at 69% of operating cash flow [P7].
  - Wider spreads for AI-related borrowers (Fed minutes) [S11].
  - The OpenAI revenue shortfall [S11].
  - 2026 capex grew ~77% (July report), so even "significant" 2027 growth is slower growth [E].
- **Against a slowdown:** all four hyperscalers point up and none has cut. AMD guides +27% quarter on quarter, and MRVL has raised its FY28 outlook three times.
- **My call: slower growth in 2027, not lower dollars [E].** The figures come with Q4 results in late Jan–Feb. The stocks trade on the *rate of change* of capex, which is now falling. That part is **cyclical**. The **secular** shift (ASIC share gains, optics moving into scale-up) is intact.

## 6. Correlation
| Window | MRVL–AMD | MRVL–AVGO | AMD–AVGO |
|---|---|---|---|
| Monthly, 14 returns, Sep 2025–23 Nov 2026 | 0.74 | 0.40 | 0.65 |
| Daily, 21 returns, 26 Oct–23 Nov 2026 | 0.82 | 0.75 | 0.90 |

These are [C], from the Webull bars and `strategy/v6.6/data/AVGO.csv` (last bar 23 Nov). In the daily window, the daily standard deviation was MRVL 8.7%, AMD 8.2%, AVGO 5.2%. Beta to AVGO was 1.25 for MRVL and 1.41 for AMD.
- **Sell-offs hit all three:**

  | Date | MRVL | AMD | AVGO |
  |---|---|---|---|
  | 5 Nov | −16.4% | −17.3% | −10.4% |
  | 20 Nov | −11.7% | −13.3% | −12.2% |
- **MRVL's low monthly correlation with AVGO comes from its own events:** June +45% vs −15%, July −37% vs +3%, Lumentum week −32% vs −8% [C]. That is extra single-name risk. It is not a hedge.
- **Swapping AVGO for either name adds risk per dollar in the same cluster.** MRVL is also AVGO's direct competitor.
- **The samples are small:** 0.40 from 14 points has a 95% band of about −0.2 to 0.8 [C]. 賭馬狗 should re-run this on full daily data.

## 7. Swing trade vs long-term holding (industry lens only)
**Swing trade:**
- Both stocks trade on rates and the capex outlook, not on their own results; MRVL's in-line quarter with a raised FY28 outlook netted +0.2% (corrected 2026-12-06; was "beat-and-raise").
- The catalysts are macro: FOMC 9 Dec, MU 17 Dec (after the close), and the hyperscalers' 2027 guides in late Jan–Feb.
- Next prints are ~early Feb (AMD) and ~early Mar (MRVL) [E].
- With a daily standard deviation of 8–9%, stops must be wide.
- Industry work offers little edge at this horizon.

**Long-term holding:** the thesis must be secular and must survive a 2027–28 slowdown.
- **AMD** is broader: ~36% of revenue outside the data center and five named Helios customers. It is the second source to NVIDIA, so it does not set prices.
- **MRVL** has stronger guidance momentum and the stickier interconnect layer. Against that, 84% of revenue is data center, the top-10 customers took 82%, and a share-issuing merger stays open through end-2027.
- On structure alone, AMD's revenue base suits a long holding with fewer single events; MRVL's is more event-driven.
- The committee and the Owner decide.

## 8. What would change this view
- **Upgrade to OVERWEIGHT:** 2027 capex guided at +30% or more with FCF stabilising, and MU confirming AI demand on 17 Dec.
- **Downgrade to UNDERWEIGHT:**
  - any hyperscaler guides 2027 at or below 2026 in dollars;
  - a frontier lab cuts its compute commitments;
  - MRVL loses a third socket;
  - the Lumentum terms change.

**AI limits:** the AI cannot predict markets. Several primary documents were seen only through search extracts.

## Sources
1. Marvell FQ3 FY27 release, 1 Dec: [IR](https://investor.marvell.com/news-events/press-releases/detail/1045/marvell-technology-inc-reports-third-quarter-of-fiscal-year-2027-financial-results-and-provides-update-on-lumentum-transaction) · [Ex. 99.1](https://investor.marvell.com/sec-filings/all-sec-filings/content/0001104659-26-133339/tm2630963d1_ex99-1.htm)
2. Webull read-only data pack, 2026-12-04
3. Marvell Q3 call: [Motley Fool transcript](https://www.fool.com/earnings/call-transcripts/2026/12/02/marvell-mrvl-q3-2027-earnings-call-transcript/) · [Form 425](https://www.sec.gov/Archives/edgar/data/0001835632/000110465926133817/tm2630233d7_425.htm)
4. [GuruFocus call highlights](https://www.gurufocus.com/news/9233788/marvell-technology-inc-mrvl-q3-2027-earnings-call-highlights-record-316-billion-revenue-data-center-surge-and-a-raised-22-billion-fiscal-2028-outlook)
5. Lumentum: [SiliconANGLE](https://siliconangle.com/2026/11/02/marvell-to-acquire-optical-component-maker-lumentum-in-massive-115b-deal/) · [HPCwire (company release)](https://hpcwire.com/off-the-wire/marvell-to-acquire-lumentum-in-all-stock-transaction) · [Light Reading](https://lightreading.com/optical-networking/marvell-lumentum-deal-tests-whether-ai-optics-go-single-vendor)
6. AMD Q3, 3 Nov: [8-K Ex. 99.1](https://www.sec.gov/Archives/edgar/data/0000002488/000000248826000188/q32026991.htm) · [Constellation Research](https://www.constellationr.com/insights/news/amd-q3-shines-data-center-revenue-nearly-doubles)
7. [Microsoft FY27 Q1 call, 28 Oct](https://www.microsoft.com/en-us/investor/events/fy-2027/earnings-fy-2027-q1), via `reports/equity/2026-11-25-msft-financials-update.md`
8. Amazon Q3, 29 Oct: [AP/NY1](https://ny1.com/nyc/all-boroughs/ap-top-news/2026/10/29/amazons-3q-results-miss-analysts-estimates-but-posts-solid-sales-gains-in-cloud-computing-unit) · [Constellation Research](https://www.constellationr.com/insights/news/aws-q3-revenue-growth-surges-39-capex-stings-amazons-cash-flow)
9. Alphabet Q3, 28 Oct: [9to5Google](https://9to5google.com/2026/10/28/alphabet-q3-2026-earnings/) · [Neoteo](https://www.neoteo.com/en/alphabets-q3-2026-results-search-and-cloud-grow-free-cash-flow-is-negative)
10. Meta Q3 release: [Finviz](https://finviz.com/news/405782/meta-reports-third-quarter-2026-results) · [MediaPost](https://www.mediapost.com/publications/article/418930/meta-q3-boosts-ai-spend-ad-biz-users.html)
11. Via `reports/macro/2026-12-04-regime-semis.md`: [CNBC/WSJ on OpenAI](https://www.cnbc.com/2026/12/04/openai-revenue-target-wsj.html) · [Fed minutes](https://www.federalreserve.gov/monetarypolicy/fomcminutes20261028.htm)

Research and decision support, not financial advice.
