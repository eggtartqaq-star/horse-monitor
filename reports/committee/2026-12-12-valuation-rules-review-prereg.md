# Valuation-rules review: pre-registration (phase 1)

*CIO, 12 Dec 2026, before any computation. The CEO commits this file alone before phase 2. No philosophy or config changes. Until the Owner rules, the CRO's interim 12% buy-below binds.*

**Already seen** (decision records only): implied rates META 8.1%, INTU 13.75%; own-β rates 8.8–9.7%. 12%, β 1.5 and 25–60% appear in no governing file. Mid-cycle margins stay fixed in every option (out of scope).

## Questions and tests
- **Q1, SPY** (rate only), S&P 500 at the 10 Dec close:
  - (i) operating earnings yield + 10y breakeven inflation;
  - (ii) dividend + buyback yield + 10y yield.
  - Pass: ≥ 12%. "The market fails our gate" only if both fail; a split result is "mixed". Each reading is also shown against rf + 4.75%.
- **Q2, rate.**
  - **β:** weekly Webull returns on disk against SPY, 2 years, Blume-adjusted (0.67β + 0.33), floor 0.80. Under 52 weeks is NOT COMPUTABLE.
  - **rf:** the 10y Treasury yield on the review date (Treasury, else FRED). This rule supersedes 4.9% and 5.0%.
  - **ERP:** 4.75%, an unsourced convention, held fixed and flagged.
  - 12% is a *cost of capital* only if every CAPM rate is within ±1 point of it. Otherwise it is labelled a *hurdle rate*.
- **Q3, margin of safety.** Consistent only if it traces to a governing file or an Owner ruling and widens as the moat narrows. The CRO rules whether it duplicates the stop and 1% rules.

## Options
| | Rate | Margin of safety |
|---|---|---|
| A, keep | 12% | 25–60% |
| B | rf + β × 4.75% | wide 20%, narrow 30%, none or eroding 40% |
| C, index-relative | ≥ the higher Q1 reading + 2/3/4 points by moat, and ≥ 10y + 3 | the spread |
| D (added) | as B | 25–60%: separates the rate lever from the schedule |

Rates under B to D reset quarterly. 菲比斯's conditional add-ons apply under all four options.

## Criteria (a lower criterion only breaks ties)
1. **Protection against permanent loss.** An option fails if it can approve a price at or above central value, or a required return below the 10y yield. The CRO then ranks the cushion each option leaves.
2. **Philosophy fit:** an absolute margin of safety, scaled by moat.
3. **Consistency:** the rate means what it is called. A hurdle above the market is legitimate if it is named as one.
4. **Practicality for a small account:** reachable data, one rule, reproducible.
5. **Explainable** in one line.

## Anti-tuning
- 𢦀鳩仔 files Part 1 (Q1 to Q3) and Part 2 (per-name results). The CEO commits my ranking before Part 2 is opened. Part 2 is descriptive only.
- No option refers to a named stock.
- Every parameter is fixed. A missing input is NOT COMPUTABLE, never substituted.
- Prices are the closes in the decision records (META 649.34). No later prices and no analyst targets.
- Ai 管理層 lists every deviation from this file.

## Work split
𢦀鳩仔 computes (reverse DCF on saved base cases; Q1; each option) · Tom: method and re-run · CRO: risk effects · Ai 管理層: audit · CIO: options paper and recommendation · **the Owner decides**.

## Data limits
- **Webull needs re-authorising.** Bars on disk cover only SPY and four AI-cluster names (AMD, MRVL, AVGO, META), so Q2 is not generalised from them. INTU, MDT and WFC betas: NOT COMPUTABLE.
- **Saved models:** MRVL, AMD, INTU, MDT, WFC and META only. KLAC, MU, INTC and BE are not recomputed.
- **sec.gov and IR sites are blocked:** filing figures stay unverified.
- **Q1 data** come from S&P DJI or SSGA only; otherwise Q1 is NOT COMPUTABLE.
- Tom's check is an agent review, not an independent one. Nothing here shows that any option earns more.
