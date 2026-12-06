# MRVL vs AMD research: pre-committee audit

**Ai 管理層 (Dept 9).** This audits the 2026-12-04 pack; the audit was written on 2026-12-06.

**Scope:** the 11 research reports, the CRO pre-review, both model folders and the Webull data pack.

**Method:**
- Numbers were recomputed by hand, because this session cannot run code.
- The Webull CSVs were re-read line by line.
- Three web searches were run.

**Prices.** The final 4 Dec closes are MRVL 151.91 and AMD 451.14 (Webull read-only, pulled 6 Dec, as supplied by the CEO; I did not pull them again).

## Verdict: PASS WITH CORRECTIONS
- The arithmetic recomputes.
- No source the firm bars was used.
- No report gives buy or sell advice.
- Every conclusion survives every flag below, and survives the final closes.
- Six fixes are needed before the committee meets. None of them is a FAIL.

## Claims checked
| Claim | Checked against | Result |
|---|---|---|
| AMD base case: $106 with no warrants, $95 with 192M vested | `val_model.py`, by hand | ✓ 105.9 / 95.1 |
| MRVL standalone base case $62 | same | ✓ 61.5 |
| AMD central value $115 | the stated rule: ⅔ × 103 + ⅓ × 139.7 | ✓ 115.2 |
| MRVL post-deal central value $60 | the stated rule: standalone central × 61/64 | ✗ ≈ $61 from the script; $62 from the report's own figures |
| Multiples, margins of safety, buy-below prices | `xcheck.py` | ✓ |
| Normalised EPS 0.58/2.31 and 1.52/6.07; SBC-adjusted 3.29/7.26 | financials §2 | ✓ |
| Stop distances 1.36 / 1.24 ATR, reward:risk, falls, gaps, 21-day SD 8.7% | CSVs | ✓ (ATR approximated) |
| CRO minimum LNW = 100 × (E − T), all 8 cells; caps; scores 35/34/43/42 | `size.py`, by hand | ✓ every cell |
| CRO planning gaps: daily −16.74% / −17.31%; weekly −28.11% / −20.54% | CSVs | ✓ worst in the sample |
| MU reports 17 Dec, after the close | Micron release, via finviz | ✓ |
| The S-4 targets closing the Lumentum deal by end-2027 | search | Not found. A search summary gives an outside date of 1 Nov 2027, extendable to 1 Aug 2028 (unverified) |
| Bloomberg headline "Marvell miss" | search | Article not found |

## Flags
1. **MEDIUM: the entry date.** 老詹 still writes "entry no earlier than 18 Dec". John's §2 is correct: E-2 ends at the 18 Dec close, and the earliest entry is Mon 21 Dec, 09:30 ET. The dates agree across his §1, §2, A-2 and A-9. Under L-009, the Owner pack must carry only John's wording.
2. **MEDIUM: Lumentum closing date.**
   - Financials, moat and regulatory say H1 2028, from the 2 Nov release.
   - News, industry, management and the valuation model say end-2027, from Murphy on 1 Dec (search extract).
   - This is an update, not a contradiction. But 修大哥 labels the "S-4 end-2027 target" as [FACT], and I found no such target. The effect on value is negligible.
3. **MEDIUM: "beat".**
   - Revenue beat consensus by $3M (+0.1%). Non-GAAP EPS was $1.11 against $1.10 expected.
   - The GAAP EPS beat (0.75 vs 0.542) rests on about $185M of non-operating gains; normalised EPS is 0.58.
   - The stock opened −5.84% on 2 Dec, the morning of Bloomberg's headline.
   - "Beat-and-raise" (Elon Musk) should read: "in line on revenue and EPS; FY28 outlook raised".
4. **MEDIUM: weak sources carry these numbers.**
   - geminiq blog: MRVL FCF → 58% conversion → a −6 score.
   - An unnamed third party: the 120.1 gain.
   - corp-intl.com: the $3.2B reverse fee.
   - wiseek.ai: 408M shares; the HSR date.
   - vcpscanner: β 2.2–2.3, undated. Replace it with a Webull-computed β with a stated window; 老詹's 3.29/3.27 states no window.

   No Wikipedia, publicly editable site or tradingkey.com appears in any of the 12 reports.
5. **MEDIUM: reproducibility.** The Webull CSVs exist only in the session scratchpad (`…/scratchpad/mrvl_amd/`), although the data pack says they are "in this folder". The valuation cites its model at a scratchpad path. The CRO's weekly falls depend on these files.
6. **LOW: MRVL post-deal central.** It is reported as $60; the rule gives ≈ $61 (it looks like undisclosed rounding to the nearest $5). The buy-below becomes $36.6. CRO §1 and §7 inherit the $60.
7. **LOW: the "2–3× peer multiples" claim.**
   - On a like-for-like non-GAAP basis, MRVL trades at 1.45× AVGO.
   - `xcheck.py` computes MRVL at 26.2× its Q4-guide EPS, but the report leaves this out.
   - Normalised EPS is after amortisation; the peer multiples are before it.
8. **LOW: dilution basis.** Both figures are right on their own basis; the gap moves post-deal value by about 3%. State which basis is used.
   - **Fully diluted:** 454M shares (+49%), from Lumentum's diluted count, consistent with the 67/33 split.
   - **Basic:** 408M shares (+46.5–47%).
9. **LOW: CRO pre-review.**
   - (a) The weekly-gap planning rule for long-term stops is tagged only [D]. The 16 Nov standard method uses the worst single day, so this should be labelled as a new CRO method, used here for the first time.
   - (b) A-1 to A-10 are consistent with each other and stricter than `risk-limits.yaml`. But cash_floor, max_sector and max_adv_participation are not conditions, and ADV is missing from §4.
   - (c) "[Q] Tom/corr-vol": the corr-vol report was run by the CEO, not Tom.
10. **LOW: minor slips.**
    - `syn_pv` skips one year of run-rate synergies (about $0.5B).
    - The valuation cites [N] for the MU date, but the news report gives none.
    - The moat report says the other analysts have not filed on AMD; they have.

## Final 4 Dec closes
- **Day moves:** MRVL −5.9% (not −4.6%); AMD −8.0% (not −7.5%).
- **Margin of safety:** AMD −292%; MRVL post-deal −153%.
- **Price ÷ central value:** 2.53× (MRVL) and 3.92× (AMD). Bull cases sit 28% and 63% below the price.
- **CRO minimum LNW at the close:** US$4,367 (MRVL) and US$12,040 (AMD), with a cap of 3.75%. The binding top-of-zone figures, US$4,676 and US$12,926, are unchanged.
- **Chart:** MRVL closed below 老詹's 152.2 shelf, inside his 145–155 zone.

**No verdict, gate, veto or condition depends on the difference.** Update the prices in the Owner pack.

## Bias
- **Shared inputs.** One data pack, pulled by the CEO, feeds every report.
  - The valuation draws on financials (EPS), moat (margin of safety), macro (the 10Y) and technicals (β).
  - The CRO draws on both the valuation and technicals.
  - So their agreement shows consistency, not independent confirmation. The 49% figure in four reports traces mainly to one input, the 67/33 split.
- **The chair produced evidence.** The CEO ran corr-vol and says it "matches" 老詹 and Elon Musk. Both use the same price data, so the match is expected.
- **Groupthink check.** Every report lands on "expensive, clustered with AVGO, no setup now". Dissent does exist:
  - Peterson argues against his own view.
  - 老詹 calls AMD's primary trend up.
  - The valuation concedes MRVL's business has re-rated.

  But no report tests whether the firm's DCF conventions sit structurally below AI-semis prices. MRVL traded between $71 and $330 against a July central value of $70.
- **AMD vs MRVL decisions.** The CRO approves an AMD swing trade at 3.94× central value while vetoing MRVL at 2.53×. The stated reason is MRVL's standing July veto, and A-1 records the dissent. The committee should read the AMD approval as a risk-envelope approval, not a valuation one.
- **No advice.** No report gives buy or sell advice.

## What the committee can rely on
- **Reliable:**
  - Webull statement lines and prices; TTM EPS of 1.58 and 4.60 reconcile to P/Es of 97.5 and 98.6.
  - Price facts derived from the CSVs.
  - The model and sizing arithmetic.
  - The finding that both prices sit above every modelled scenario.
- **Unverified (search extracts):**
  - Lumentum's financials, share count, the $115B EV, the reverse fee, and the HSR and closing dates.
  - The Google warrant terms; World Labs.
  - AMD's >80% 2027 guide.
  - Both companies' cash-flow lines.
  - The 185 non-operating split.
  - Peer EPS and growth.
  - Macro releases; β and ERP.

## Required before committee
1. **老詹:** replace "18 Dec" with a pointer to CRO §2.
2. **修大哥, 巴爺爺, 菲比斯, The dictator, Elon Musk:** use one wording for the closing date. 修大哥 drops the [FACT] label on the end-2027 target. Elon Musk changes "beat" to "in line".
3. **𢦀鳩仔:** report $61, or state the rounding rule. Replace the vcpscanner β. Report the 26.2× forward P/E.
4. **John:** label the weekly-gap method as new. Add cash floor, sector and ADV to A-4. Carry through 𢦀鳩仔's $61 if it changes.
5. **CEO:** commit the CSVs to the repo. Update the pack to the final closes.
6. **巴爺爺:** replace the geminiq FCF with the 10-Q figure once sec.gov can be reached.

**For 床狗, recurring patterns:**
- [FACT] labels on search extracts.
- Paraphrased CRO windows (L-009).
- Data files left in the scratchpad.

**My own sources** (search extracts, not opened):
- [Micron release via finviz](https://finviz.com/news/425476/micron-technology-to-report-fiscal-first-quarter-results-on-december-17-2026)
- S-4 summaries: [247wallst](https://247wallst.com/cards/the-s-4-filing-puts-hard-numbers-behind-the-lumentum-takeove-mrvl-quote-01m8srzzzbmsg72qcm2gtmhat8), [crowdfundedwealth](https://www.crowdfundedwealth.com/articles/lumentum-marvell-merger-4-5-mrvl-shares-what-lite-holders-get-2026)

*Limit of the AI: this audit checks arithmetic and sources. It does not forecast prices. Research and decision support, not financial advice.*
