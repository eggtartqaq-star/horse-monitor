# Valuation-rules review: Tom's method and re-run check (2026-12-13)

**Reviewed:** prereg `089ff3c`, Part 1 `5d00fff`, erratum `58d363c`, ranking `4b161f5`, CRO addendum `45ff387`, Part 2 `dd974da`. Scripts: `reports/committee/models/2026-12-12-rules-review/part1.py`, `part2.py`.
**Method:** I reran both scripts on a `git archive` copy of HEAD; the repo was not touched. I also ran my own beta code, independent root checks and a rerun of the META model. *This is an agent review, not an independent one (prereg L51).*

## Verdict: VALIDATED WITH CONCERNS
The numbers reproduce, and the NOT COMPUTABLE cells are honest. Five labels overstate (item 5). The most important is the ranking order.

## Findings
1. **Both reruns reproduce.** Every figure in Part 1's and Part 2's tables matches the script output at the printed precision. The META saved model rerun is byte-identical to `val_model_run_reissue.txt`.
2. **Part 1's beta method follows the prereg and the erratum.**
   - Steps: weekly closes (Mon–Fri, last common close), simple returns, OLS, then 0.67β + 0.33, then the 0.80 floor.
   - Only META has 104 weeks (13 Dec 24 to 10 Dec 26): raw 1.601, final 1.403. My ISO-week code gives the same result. Windows of 100 and 103 weeks give 1.41 and 1.40.
   - Every other bar file on disk, tracked or not, has 300 rows (62 weeks). No longer file was left out.
   - No split jumps. Returns are price-only, without dividends (minor).
   - The 62-week betas are used nowhere downstream. Part 2 takes META only and asserts `used == 104`.
3. **Part 2.**
   - **Option A** reproduces all six figures in force within $1. The cited lines and review closes match their sources.
   - **NOT COMPUTABLE cells are honest.** No V is ever evaluated at a B, C or D rate. The B margins apply the rule; they are not fills.
   - **Break-even rates.** I re-solved all 24 r\* independently (residual < 1e-12). V is monotone with a single root in every case, so "passes iff rf + 4.75β ≤ r\*" holds. META's 0.31%, −1.42% and 5.34% are correct.
4. **Commit order.**
   - The prereg was never edited. The erratum is a separate file and changes no criterion and no option.
   - It struck the 52-week line after Part 1 was filed. That makes the test stricter, and it changes no Part 2 result, because rf alone blocks every B and D cell.
   - The ranking names no stock.
   - Timeline: ranking committed 14:26:58; CRO addendum 14:29:21; first trace of Part 2 computation (saved-model bytecode) 14:29:23. This fits "no leak", but timestamps cannot prove it.
5. **Overstated.**
   - **a. The ranking order is stale.** The CRO addendum (before Part 2) rules that guaranteed minimums govern: B > D. By the CIO's own crux 1, the pre-registered order is now **B, D, C, A**, not "D, B, C, A". The recommendation also still cites VB-1, which the CRO withdrew. The CIO can re-issue cleanly, since nothing from Part 2 is needed.
   - **b. Part 1's "hurdle rate".** After the erratum, this label rests on the prereg's default clause ("otherwise… hurdle rate"), not on a measurement. The 62-week spreads are context only. The accurate wording is "not shown to be a cost of capital".
   - **c. Rounding.** Part 2 notes rounding only for AMD and MRVL. The figures in force for INTU ($188) and MDT ($39) sit above the unrounded rule ($187.43 and $38.47), and so does AMD's recorded ≤ $75 ($74.83). That is the non-conservative direction. The CRO should rule which figure governs.
   - **d. D without add-ons.** Prereg L27 applies add-ons under every option. Showing D at 25% and 60% for AMD, MRVL and META is a deviation, not an "ambiguity". It is moot while those cells are NOT COMPUTABLE.
   - **e. C's central value V** was defined in the ranking, after the CRO's plain-reading fail. Ai 管理層 should log it as a change to the option.

## What would make this fail live
- B and D cannot run until rf is fetched and 2-year betas exist. The 62-week standard errors are 0.20–0.54.
- AMD's and MRVL's r\* sit only 0.3–2.2 points above the 4% terminal growth, so they are very sensitive to it.
- The rf and Q1 data hosts are still refused from this session (checked 13 Dec).

*Research only. The committee and the Owner decide.*
