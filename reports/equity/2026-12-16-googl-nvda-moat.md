# GOOGL + NVDA: Economic Moat
**菲比斯** (Dept 2, Moat) · 16 Dec 2026, finished 17 Dec · Input: [W] `models/2026-12-16-googl-nvda/`. No score uses price. The targets and rating files were not opened.

## Top block
| | GOOGL | NVDA |
|---|---|---|
| Moat | **Wide** (Search narrowing, Cloud/TPU widening) | **Wide** (narrowing among the largest buyers) |
| Draft eroding test | **ERODING** (ROIC 28.7% → 15.9%) | **ERODING** (ROIC 80.5% → 66.2%) |
| **Option B margin** | **40%**, or 45% with an add-on | **40%**, or 45% with an add-on |

- **Option B with both conditions** is the Owner's ruling of 16–17 Dec, relayed by the CEO. It is not yet filed on disk.
- **The test is a draft, pending the Owner's approval.** I apply ERODING already, because both names also fail the filed wording ("ROIC … down over the last two reported years").
- **No buy price.** No 10-year yield is available ("Not now"), so the margins feed the break-even calculation only.

**Sources.** investor.nvidia.com, abc.xyz and s206.q4cdn.com did not resolve from this session.
- (s) is a search extract of the cited primary document.
- (2nd) is a secondary source.
- "calc" is my own arithmetic.

## DRAFT eroding test (pending the Owner's approval)
> A moat is **ERODING** if any one of R, G or S is met. Window: from the second-latest completed fiscal year (start) to the latest four reported quarters (end).
> - **R:** after-tax ROIC at the end is at least 2 points below the start on **both** bases: (i) equity + debt; (ii) equity + debt, less cash and marketable securities. ROIC = GAAP operating income × (1 − effective tax rate) ÷ capital at period end.
> - **G:** GAAP gross margin at the end is at least 1 point below the start.
> - **S:** share of the main market is at least 2 points below its level 24 months earlier, using one named source that the public cannot edit.
> - If no measure trips and any measure is NOT COMPUTABLE, the label is ERODING until that measure is computed.
> - Ai 管理層 recomputes every label.

- **Data each measure needs.**
  - R needs balance sheets for the start year. Webull's `bs_q` file holds only two quarters.
  - G must use GAAP. Webull books NVDA's $4.5B Q1-FY26 charge below gross profit [W].
  - S has no 24-month series on disk.
- **Disclosure.** I drafted the test after seeing these figures. The thresholds and basis (ii) are my own proposals and have no source. Without the thresholds, NVDA would also trip G (−0.07 points). Neither choice changes either label.
- **What R catches.** R also trips when capital arrives faster than profit, so every AI-capex name reviewed so far fails it. Its errors raise margins, never lower them.

## The draft applied ([W]; calc)
| | GOOGL FY24 | FY25 | TTM Sep-26 | NVDA FY25 | FY26 | TTM Oct-26 |
|---|---|---|---|---|---|---|
| Operating income $B | 112.4 | 129.0 | 156.4 | 81.5 | 130.4 | 237.1 |
| Tax rate | 14.2% | 16.8% | 18.1% | 13.3% | 15.1% | 16.5% |
| **R(i)** | **28.7%** | 23.3% | **15.9%** | **80.5%** | 66.8% | **66.2%** |
| **R(ii)** | **40.1%** | 32.1% | **23.6%** | **158%** | 107% | **98%** |
| **G** | 58.2% | 59.7% | 60.9% | 75.0% | 73.2% | 74.9% |

R trips for both names. G trips for neither. S is NOT COMPUTABLE.

**Capital** ($B, start / middle / end; end figures [W]):

| | Equity | Debt | Cash |
|---|---|---|---|
| GOOGL | 325.1 (2nd) / 415.3 (2nd) / 677.5 | 10.9 / 46.5 (s) / 129.8 | 95.7 (s) / 126.8 (2nd) / 265.1 |
| NVDA | 79.3 / 157.3 (s) / 266.7 | 8.5 / 8.5 (s) / 32.4 | 43.2 / 62.6 (2nd) / 97.7 |

GOOGL also fails with its $135.2B of investments removed [W]: 31.5% at the end, against 40.1% at the start (calc).

## GOOGL
- **Search (scale, data, defaults): WIDE, narrowing.**
  - Q3 Search revenue rose 12% to $63.35B, and query growth was its fastest in five years [GQ3](2nd).
  - Worldwide share is about 90–91% [SC](s).
  - *Counter:* growth was 19% in Q1 and 17% in Q2. US share fell from 87.3% to 84.2% between February 2025 and February 2026 [SC](2nd).
- **DOJ remedies: no divestiture** [DOJ](s)(2nd).
  - Exclusivity is barred, deals are reportedly limited to one year, and Google must share data with rivals.
  - Both sides are appealing.
  - Defaults are still bought, so the moat is narrower but not gone.
- **YouTube: WIDE.** Ad revenue grew 9% (calc), from $10.26B to $11.21B [GQ3](2nd).
- **Android: NARROW.**
- **Cloud and TPU: NARROW, widening.**
  - Cloud revenue was $30.7B, up 103%. Its margin was 36.2% against 23.7% a year earlier [GQ3](2nd).
  - Anthropic has agreed to use up to 1M TPUs [TPU](2nd).
  - *Counter:* capex is 33.9% of revenue, against 15.0% in FY2024. Q3 free cash flow was −$9.1B (calc [W]).
  - *Counter:* Alphabet raised $84.75B of equity in 2026, and guides capex of $180–190B [GR](s).
- **Threats.**
  1. ChatGPT has about 74% of US chatbot use [SC](2nd), and its ads reached a $1B annual run-rate [OA].
  2. The remedies, on top of the rising capital intensity.
- **Steel-man.** AI answers replace paid clicks, and Search ends up earning returns like a cloud utility.

## NVDA
- **CUDA, full-stack systems, switching costs: WIDE, narrowing among the largest buyers.**
  - Data Center revenue was $107.6B, up 110%, at a gross margin of 74.8% [NQ3](s). AMD's gross margin is 53.9% [AMD].
  - *Counter:* Broadcom's AI revenue was $22.3B, up 245%, about 75% of it custom chips [AV](s).
  - *Counter:* across NVDA data center + AVGO AI + AMD data center revenue, NVDA's share fell from 82.6% to 77.7% (calc, estimate).
- **NVLink and networking: NARROW to WIDE.** No revenue split was found.
- **TSMC priority: NARROW, eroding.** NVDA has an estimated 53.4% of TSMC's CoWoS advanced-packaging capacity in 2026, falling to 45.6% in 2027 [CW](2nd).
- **Other.**
  - Q4 gross margin is guided at 71–72%, assuming no China compute sales [NQ3](s).
  - Jensen Huang resigned on 11 Nov [N8K](s).
- **Threats.**
  1. Custom silicon: TPU, Trainium, MTIA, and ASICs from Broadcom and Marvell.
  2. AMD, and the loss of China.
- **Steel-man.** Inference ports cheaply, and PyTorch and JAX hide CUDA from developers. Lock-in shrinks to the long tail of smaller customers.

## Margin of safety (option B)
- **GOOGL: 40%.** It is **45%** if 𢦀鳩仔's central value does either of these:
  - counts the 2026 gains on equity stakes ($136.8B [W]) as earnings power;
  - assumes capex falls below 20% of revenue within five years.
- **NVDA: 40%.** It is **45%** if the central value does either of these:
  - treats the current run-rate as mid-cycle;
  - assumes gross margin above 72% after FY2029.
- Add-ons do not stack, and they only ever raise the margin.

## What would change the class
- **GOOGL.**
  - Not eroding: R stops tripping.
  - Narrow, on any one of these:
    - Search growth below 5% for four quarters;
    - a lost Safari default;
    - share below 85%;
    - a structural remedy on appeal.
- **NVDA.**
  - Not eroding: R stops tripping, with gross margin at 74% or more.
  - Narrow, on any one of these:
    - GAAP gross margin below 65%;
    - share below 70%;
    - a top-four customer training frontier models on other chips.
- **Ten-year test.**
  - GOOGL: AI answers monetise like links did.
  - NVDA: CUDA stays the default for frontier models.

**Limits.**
- The AI cannot predict prices.
- The agents share one data pack.
- This desk runs on a model from Anthropic, which is a TPU customer.

## Sources
- **[W]** Webull read-only data, 16 Dec.
- **[AMD]** `reports/equity/2026-12-04-mrvl-amd-moat.md`.
- **NVIDIA**
  - [NQ3] [Q3-FY27 results](https://investor.nvidia.com/news/press-release-details/2026/NVIDIA-Announces-Financial-Results-for-Third-Quarter-Fiscal-2027/default.aspx).
  - [N8K] [8-K on the CEO](https://www.sec.gov/Archives/edgar/data/0001045810/000104581026000082/nvda-20261111.htm).
  - Capital: [10-K](https://sec.gov/Archives/edgar/data/1045810/000104581026000021/nvda-20260125.htm); [Finviz](https://finviz.com/news/323210/nvidia-q4-earnings-crush-estimates-revenues-increase-73-yy).
- **Alphabet**
  - Capital: [10-K](https://www.sec.gov/Archives/edgar/data/1652044/000165204426000018/goog-20251231.htm); [GB&F](https://www.globalbankingandfinance.com/markets/googl/annual-report/); [Q4-24 release](https://www.sec.gov/Archives/edgar/data/1652044/000165204425000010/googexhibit991q42024.htm); [StockAnalysis](https://stockanalysis.com/stocks/googl/financials/balance-sheet/).
  - [GQ3] [9to5Google](https://9to5google.com/2026/10/28/alphabet-q3-2026-earnings/); [MediaPost](https://www.mediapost.com/publications/article/419068/); [Neoteo](https://www.neoteo.com/en/alphabets-q3-2026-results-search-and-cloud-grow-free-cash-flow-is-negative).
  - [GR] [Capital-raise release](https://s206.q4cdn.com/479360582/files/doc_news/2026/Jun/01/attachments/2026-June-Alphabet-Equity-Capital-Raise-Press-Release-PDF.pdf).
  - [DOJ] [Final judgment](https://www.justice.gov/atr/media/1470911/dl); [PPC Land](https://ppc.land/google-files-appeal-challenging-six-year-search-remedies/).
  - [SC] [StatCounter](https://gs.statcounter.com/search-engine-market-share); [WebFX](https://www.webfx.com/data/google-vs-bing/).
  - [TPU] [TheNextWeb](https://thenextweb.com/news/google-ironwood-tpu-inference-cloud-next).
- **Others**
  - [AV] [Broadcom 8-K](https://www.sec.gov/Archives/edgar/data/0001730168/000173016826000089/avgo-11012026x8kxex99.htm).
  - [CW] [Wccftech](https://wccftech.com/nvidia-alone-has-tsmc-advanced-packaging-lines-booked-for-several-years-ahead/); [TechNews](https://finance.technews.tw/2026/11/27/nvidias-share-of-tsmcs-cowos-capacity-is-set-to-decrease/).
  - [OA] [OpenAI](https://openai.com/index/expanding-access-to-ai-with-chatgpt-ads/).

Research and decision support, not financial advice.

*CEO corrections, 17 Dec, from Ai 管理層's audit (`reports/committee/2026-12-17-googl-nvda-audit.md`, PASS WITH CORRECTIONS):*
- *F1 (:70): "$180–190B" is April's capex guidance; Alphabet raised it to $195–205B in July (news :38; management :19). Equity raised in 2026: $61.9B net equity issued Jan–Sep ($49.6B in Q2, $12.4B in Q3; Webull cash flow).*
- *F2 (:85): NVDA's CEO resigned 11 Nov (8-K date); the reinstatement was announced 23 Nov.*
- *F3 (:8): both ERODING labels rest only on the return-on-capital measure, which any heavy AI-capex name trips; the gross-margin measure trips for neither. Owner-facing wording: "capital grew faster than profit", not "lead shrinking".*
- *F14: the Owner's B ruling was on disk before this report (d9ecb12, memory/decisions/2026-12-17-valuation-option-b.md); "$136.8B" does not reproduce from Webull (9-month other income $128.1B) and is withdrawn in favour of the Webull figure; the disclosure line should also name Alphabet's reported Anthropic stake.*
