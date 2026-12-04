# Regulatory Brief: MRVL vs AMD

**The dictator (Dept. 4, Regulatory) · 2026-12-04.** Neither name is held. MRVL: the CRO veto of 2026-07-19 stands. AMD: watchlist only. This assesses investment impact; it is not legal advice. All probabilities are my estimates.

**Sourcing limit.** `www.sec.gov` and `ir.amd.com` did not resolve from this session (DNS). Following the session rule, I made no further direct fetches, so `investor.marvell.com` was not tried. Filing language below comes from search-engine extraction of the EDGAR and IR copies, not from a full reading. Both hosts need to be allowed before committee.

## Bottom line
- **AMD has the larger *direct* export-control exposure.** Its China AI-GPU revenue exists only under licence, the government takes a cut (15% or 25%), and Congress is fighting over it now. The dollars at stake are small next to Data Center revenue of US$8.5B in Q3'26 (AMD release, 3 Nov 2026, via press).
- **MRVL's direct product exposure is low, but its China ship-to share is high (36–44%).** Its largest regulatory item is now the **Lumentum merger review**, where Beijing's approval is the gating risk.
- **Four dated items fall in the next 7 weeks:** NDAA conference text (Dec), HSR expiry (~21 Dec, unverified), the truce/Affiliates Rule cliff (10 Jan), and IFR comments (19 Jan).

## 1. Export controls

| | AMD | MRVL |
|---|---|---|
| China share | ~22.4% (~US$7.8B) of FY2025 revenue billed to China incl. HK. Source: 10-K, via FourWeekMBA/TIKR. The CFO says billing location is not end use | **FY26:** ~36% (~US$2.97B) ship-to China (10-K; firm file 2026-07-19). **FQ1'27:** ~US$1.06B, ≈43.8% (Zacks/YCharts, from the 10-Q). **FQ3'27 10-Q:** Asia ≈86% of the quarter; China split **NOT OBTAINED** |
| Controlled items | Licence needed for China/D1/D4/D5 on certain Instinct GPUs, EPYC "Venice" CPUs and Versal FPGAs (Q3'26 10-Q) | Custom ASICs go to US hyperscalers. The Jan 2026 rule removed "interconnect bandwidth" as a parameter (firm file) |
| Licence status | **MI308:** licences held; shipping since end-FY2025. China MI308 revenue ~US$390M in Q4'25; Q1'26 guide ~US$100M (AMD release, 3 Feb 2026). **MI325:** some China licences granted (2026 10-Q) | No licence-dependent revenue disclosed |
| Government take | **MI308:** "15% of the revenue generated from licensed MI308 sales to China" (Mar 2026 10-Q). **MI325X:** effectively 25%, via the Sec. 232 tariff on import for US testing (Proclamation 11002 and BIS rule, both effective 15 Jan 2026; Covington, WSGR) | 10-Q: the arrangement did not affect Marvell, but extending it to China revenue would erode gross margin |
| Past hit | ~US$440M net MI308 inventory charges, FY2025 (10-K/A) | none disclosed |

**Mechanism.** For AMD the licence is an on/off revenue switch: licences can be conditioned or revoked, and China can refuse the imports (the 10-Q cites China's import rules). House Foreign Affairs records released 19 Nov 2026 show 879,868 H200/MI325X chips approved by 11 May 2026, against ~3.4M requested. Entries are reported as "approved, not shipped", and AMD's share is not disclosed. For MRVL the exposure is indirect: China ship-to is largely ODM and assembly, so end-demand exposure is smaller but unquantified. The tails are retaliation and the government take spreading to more products.

**New rule, an interim final rule (IFR) in force:** BIS, "Addressing Remote Access to Advanced Semiconductors".
- Released 16 Nov, effective on Federal Register publication 19 Nov 2026; comments due 19 Jan 2027.
- Requires licences for advanced-computing items to Indonesia, Malaysia, Singapore, Thailand and Brazil. End users headquartered in the US are excluded if they report monthly.
- Rescinds the AI Diffusion Rule.

**Effect.** AMD gets licence friction on Southeast Asian neocloud sales; magnitude **NOT OBTAINED**. MRVL's hyperscaler ASICs appear to fall within the US-HQ exclusion (my reading); the classification of its networking and DSP parts was not verified.

## 2. Dated items through Q1 2027

| Date | Item | Stage | Exposed | Estimate |
|---|---|---|---|---|
| Dec 2026 | FY27 NDAA: AI OVERWATCH, Chip Security, GAIN AI, MATCH Acts | Senate version only; **no conference text**. Reports conflict: CNBC (late Oct) says likely dropped; Politico/Semafor (1 Dec) say alive. AMD and Nvidia reportedly lobbied against OVERWATCH | AMD (licence pathway) | Any provision enacted by Q1 2027: ~40–60% |
| ~21 Dec 2026 | Initial HSR waiting period ends, MRVL–LITE (filed ~19 Nov) | Single aggregator, **unverified** | MRVL | Second request ~40–60% (vertical overlap: DSPs plus lasers) |
| 10 Jan 2027 | Busan truce extension ends; BIS Affiliates (50%) Rule suspension expires | Final rule (suspension) | Both | Further extension ~60–70% |
| 19 Jan 2027 | IFR comment deadline. A 90-day transition is reported (single source) | Interim final | AMD | Low chance of loosening |
| Undated | Sec. 232 Phase 2 | Commerce has recommended it; **no proclamation found** | Both (fabless, so no offset) | — |
| ~Feb / ~Mar 2027 | AMD Q4 and FY2026 10-K (China share); MRVL Q4 | Not yet listed by Webull (estimates) | Both | — |

## 3. Other open matters

**MRVL: Lumentum merger.** Lumentum is an optical-components maker; the deal is the main open matter.
- **Terms:** agreement signed 1 Nov 2026; 4.500 MRVL shares per LITE share; implied EV ~US$115B; ~67/33 ownership split. Close guided for 1H CY2028 (joint release, 2 Nov).
- **Process:** needs both shareholder votes, HSR clearance and "Required Regulatory Approvals" listed in a non-public schedule. The S-4 was filed 1 Dec 2026 with meeting dates still blank.
- **Break fee:** a reported US$3.2B reverse fee if regulators block the deal (secondary; verify against the merger agreement).
- **China (SAMR) is the gating approval.** Bernstein puts completion at ~70% and calls that too high. SAMR cleared Cavium (2018) and Inphi (2021). Its 2025 preliminary finding against Nvidia over the Mellanox conditions shows SAMR uses deal conditions as leverage.
- **Timeline conflict:** one secondary source says the 1 Dec update pulled the close forward to end-2027. Unverified.

**MRVL: litigation.** No open securities case is confirmed. The 2026 class-action settlement 8-K flagged in July is still unverified. Note 9 of the latest 10-Q was not read.

**AMD.**
- **M&A:** World Labs (~US$8.2B in stock, announced 28 Sep) **completed 16 Nov 2026** (AMD release, via HPCwire). No open merger review found.
- **Litigation:** Note 11 (legal proceedings) was not read. Docket aggregators list 2026 patent suits (Nextech, Nex-X Silicon, Mobility Workx); none were found disclosed as material.
- **Antitrust:** no probe found in the US, EU or China.

## 4. Tripwires
1. **NDAA conference text:** any licence-revocation, congressional-review or blanket-denial language would flip AMD's China switch.
2. **MRVL/LITE 8-K:** HSR expiry or a second request; SAMR acceptance of the filing.
3. **10 Jan:** truce renewal or lapse; any Chinese retaliation naming US chipmakers.
4. **Federal Register:** more countries added to the IFR, or networking ECCNs brought into scope.
5. **AMD Q4 release:** China MI308/MI325 revenue and how guidance treats it.
6. **Sec. 232 Phase 2** proclamation.

## Sources (accessed 2026-12-04; search extraction)
- AMD 10-Qs [Q1'26](https://www.sec.gov/Archives/edgar/data/0000002488/000000248826000076/amd-20260328.htm), [Q3'26](https://www.sec.gov/Archives/edgar/data/2488/000000248826000191/amd-20260926.htm); [10-K/A FY25](https://www.sec.gov/Archives/edgar/data/2488/000000248826000021/amd-20251227.htm); [Q4'25 release](https://ir.amd.com/news-events/press-releases/detail/1276/amd-reports-fourth-quarter-and-full-year-2025-financial-results); [FourWeekMBA geography](https://fourweekmba.com/amd-revenue-by-geography/); [Newsquawk CFO](https://www.newsquawk.com/headlines/amd-amd-cfo-says-roughly-22-of-revenue-was-billed-to-china-and-hong-kong-but-billing-location-does-not-indicate-where-end-customers-are-or-products-are-ultimately-used-via-ubs-tech-conference); [World Labs close](https://www.hpcwire.com/aiwire/2026/11/16/amd-completes-acquisition-of-world-labs/); [Justia dockets](https://companyprofiles.justia.com/company/amd/dockets/case)
- MRVL [10-Q FQ3'27](https://investor.marvell.com/sec-filings/all-sec-filings/content/0001835632-26-000034/mrvl-20261031.htm); [YCharts China](https://ycharts.com/indicators/marvell_technology_mrvl_china_revenue); [Lumentum release](https://investor.marvell.com/news-events/press-releases/detail/1040/marvell-and-lumentum-to-combine-creating-a-category-leader-in-ai-connectivity); [S-4](https://investor.marvell.com/sec-filings/all-sec-filings/content/0001104659-26-133358/tm2630233-1_s4.htm); [Breakingviews](https://www.breakingviews.com/columns/breaking-view/china-adds-latency-marvells-optical-mega-deal-2026-11-02/); [Bernstein via KuCoin](https://www.kucoin.com/news/flash/bernstein-report-marvell-s-s-4-filing-accelerates-lumentum-merger-but-three-major-risks-remain); [break fee](https://corp-intl.com/news/marvell-lumentum-deal); [HSR dates](https://wiseek.ai/ticker/mrvl/marvell-files-s-4-for-52b-all-stock-lumentum-deal-seeking-votes-on-408m-share-issuance-and-charter-amendment-000110465926133358/)
- BIS [Jan 2026 policy](https://bis.gov/press-release/department-commerce-revises-license-review-policy-semiconductors-exported-china); [Covington Jan](https://www.cov.com/news-and-insights/insights/2026/01/us-commerce-department-revises-license-review-policy-for-exports-of-certain-advanced-computing-commodities-to-china-and-macau); [WSGR](https://www.wsgr.com/en/insights/a-mixed-bag-of-chips-significant-new-import-and-export-changes-for-advanced-semiconductors.html); IFR: [Akin](https://www.akingump.com/en/insights/alerts/bis-issues-interim-final-rule-restricting-remote-access-to-advanced-semiconductors-adding-five-countries-to-advanced-computing-license-requirements-and-formally-rescinding-ai-diffusion-rule), [Willkie](https://www.willkie.com/publications/2026/11/bis-moves-to-close-the-remote-access-gap-for-advanced-chips), [DLA Piper](https://www.dlapiper.com/en/insights/publications/2026/11/bis-addresses-remote-access-gap); Affiliates: [Nixon Peabody](https://www.nixonpeabody.com/insights/alerts/2026/11/06/bis-formally-suspends-the-affiliates-rule-until-january-10-2027), [ECD](https://exportcompliancedaily.com/article/2026/09/25/uschina-trade-truce-including-bis-affiliates-rule-extended-2-months-us-says-2609240049?BC=bc_6ab6546dc1470)
- Congress: [HFAC licence records (Korea JoongAng)](https://www.koreajoongangdaily.com/world/us-signed-off-on-sales-of-nearly-900000-ai-chips-to-china-in-six-months-house-committee-says/12982240); [Banks](https://www.banks.senate.gov/news/press-releases/banks-secures-ai-overwatch-act-in-senate-ndaa/); [CASRAI](https://casrai.org/news/house-speaker-johnson-backs-ai-chip-export-bills-2026); [Cryptobriefing/CNBC](https://cryptobriefing.com/nvidia-chip-restrictions-unlikely-final-ndaa/); [RIDS](https://dset.tw/en/research/000516/)
- Sec. 232: [EY](https://globaltaxnews.ey.com/news/2026-0209-us-section-232-proclamation-imposes-25-percent-tariff-on-certain-semiconductors). SAMR/Nvidia: [TechCrunch](https://techcrunch.com/2025/09/15/china-says-nvidia-violated-antitrust-regulations)

Research and decision support, not financial advice.
