# Valuation-rules review: Tom's method and re-run check (2026-12-13)

**Reviewed:** `089ff3c`, `5d00fff`, `58d363c`, `4b161f5`, `45ff387`, `dd974da`; scripts in `reports/committee/models/2026-12-12-rules-review/`. Rerun on a `git archive` copy (repo untouched), plus my own beta code and root checks. *Agent review, not independent (prereg L51).*

## Verdict: VALIDATED WITH CONCERNS
The numbers reproduce and the NOT COMPUTABLE cells are honest. Five labels overstate (item 5). Item 5a is already fixed by the CIO options paper; 5b–5e are open.

## Findings
1. **Reruns reproduce.** Every table figure in Part 1 and Part 2 matches the script output at printed precision. The META model rerun is byte-identical to `val_model_run_reissue.txt`.
2. **Part 1 beta follows the prereg and the erratum.**
   - Steps: weekly Mon–Fri closes, OLS, 0.67β + 0.33, floor 0.80.
   - Only META has 104 weeks: raw 1.601, final 1.403. My ISO-week code agrees; 100- and 103-week windows give 1.41 and 1.40.
   - Every other bar file on disk, tracked or not, has 300 rows (62 weeks). No hidden longer file; no split jumps.
   - The 62-week betas feed nothing downstream: Part 2 asserts `used == 104`, META only.
3. **Part 2.**
   - **Option A** reproduces all six figures in force within $1. The cited lines and review closes match their sources.
   - **NOT COMPUTABLE cells are honest.** No V is evaluated at any B, C or D rate.
   - **Break-even rates.** I re-solved all 24 r\* (residual < 1e-12). Each is a single root on a monotone curve, so "passes iff rf + 4.75β ≤ r\*" holds. META's 0.31%, −1.42% and 5.34% are correct.
4. **Commit order.**
   - The prereg was never edited. The erratum changes no criterion and no option.
   - It struck the 52-week line after Part 1. That is stricter, and changes no Part 2 result, because rf alone blocks B and D.
   - The ranking names no stock.
   - Timeline: ranking 14:26:58, CRO addendum 14:29:21, first Part 2 trace (saved-model bytecode) 14:29:23. This fits "no leak" but cannot prove it.
5. **Overstated.**
   - **a. The ranking file's order is superseded.** Its "D, B, C, A" and its reference to VB-1 (since withdrawn) no longer hold.
     - The CRO addendum, filed before Part 2, ranks B above D on guaranteed minimums. Under crux 1, that makes the order **B, D, C, A**.
     - The CIO options paper (`ffa03e8`) already applies this. The re-order uses no Part 2 input, so it is clean.
     - I checked the options paper's derived figures (0.82–3.93%, 5.49%, β ≈ 0.90): all correct.
   - **b. Part 1's "hurdle rate".** After the erratum, this rests on the prereg's default clause, not a measurement; the 62-week spreads are context. Accurate wording: "not shown to be a cost of capital".
   - **c. Rounding.** Part 2 notes it only for AMD and MRVL. INTU's $188, MDT's $39 and AMD's recorded ≤ $75 all sit above the unrounded rule ($187.43, $38.47, $74.83), the non-conservative direction. The CRO should rule which governs.
   - **d. D without add-ons.** Prereg L27 applies add-ons under all options, so D at 25%/60% for AMD, MRVL and META is a deviation, not an "ambiguity". It is moot while those cells are NC.
   - **e. C's central value V** was defined in the ranking, after the CRO's plain-reading fail. Ai 管理層 should log it as an option change.

## What would make this fail live
- B and D need a fetched rf and 2-year betas; the 62-week standard errors are 0.20–0.54.
- AMD's and MRVL's r\* sit 0.3–2.2 points above the 4% terminal growth, so they are very sensitive to it.
- The rf and Q1 data hosts are still refused from this session (checked 13 Dec).

*Research only. The committee and the Owner decide.*
