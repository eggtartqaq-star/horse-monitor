# Audit: valuation-rules review (2026-12-13)

**Ai 管理層.** Read: prereg `089ff3c`, CRO `de7dbaf`/`45ff387`/`635a438`, Part 1 `5d00fff`, erratum `58d363c`, ranking `4b161f5`, Part 2 `dd974da`, paper `ffa03e8`, Tom `f69d24c`, rounding ruling `e318ddf`. I had no shell, so I did not re-run the scripts; the reproduction is Tom's (an agent review). [D] marks my own arithmetic.

## Verdict: PASS WITH CORRECTIONS
The chain holds and the figures I checked are right. Seven fixes are needed before delivery. None changes the order or the recommendation.

## Claims checked
| Claim | Source | Result |
|---|---|---|
| Ranking committed before Part 2 | `.git/logs`, parents `4b161f5` → `45ff387` → `dd974da` | Yes. The addendum is earlier too |
| No criterion changed | prereg L29–34 | Yes (deviations F2, F5) |
| 0.82–3.93%; 5.49%; β ≈ 0.9 | Part 2 L45–50 − 3.80; (9.29 − 4.91…5.01)/4.75 = 0.90–0.92 [D] | Correct |
| 10y readings 4.91–5.01% | macro L21 (FRED, Bloomberg) | Correct; context only |
| 12%, 25–60% in no governing file | grep: philosophy, risk-limits, scorecard | Confirmed |
| CRO quotes | CRO L3, §4, ¶3 | Verbatim |
| Rule 5 | grep for Wikipedia/tradingkey | None. Proposed hosts are primary sources |

## Flags
- **F1 Medium (Tom a).** The ranking table puts D first and cites VB-1, yet its crux 1 says "B first … I apply the text". B first was fixed before Part 2, so the swap is clean. Read alone, the file misleads.
- **F2 Low (Tom e).** C's V was defined after the CRO's fail (§5), which turned it into a pass. This is an option change. Moot for the order: as pre-registered, C fails alongside A.
- **F3 Low (Tom d).** D without add-ons breaches prereg L27: a deviation, not an "ambiguity". Moot: the cells are NOT COMPUTABLE, and INTU has no add-on.
- **F4 Medium (Tom b).** After the erratum, Part 1's "hurdle rate" (L7, commit title) rests only on the context readings. Accurate: "not shown to be a cost of capital"; the label comes from prereg L16's default clause.
- **F5 Low.** Two tests changed after results: the erratum's 52-week strike (stricter, no Part 2 effect) and Part 1 deviation 6 (Q3, verdict unchanged).
- **F6 Resolved (Tom c).** The CRO rounding ruling (`e318ddf`) sets INTU $187, MDT $38, AMD $74. Part 2's "Filed in force" is stale.
- **F7 Medium.** "Most likely, still no buys" is unqualified for D. At D's 25% floor and the on-disk 10y, INTU passes if β ≤ about 0.9. The only reading is 0.84 (62 weeks, s.e. 0.43).
- **F8 Medium (L-009).** The paper calls Tom's check "pending" and says "The CRO should confirm". The confirmation (`635a438`) exists but is not quoted. "Its own terms" mislabels CRO L3, which the confirmation calls a restatement. `watchlist.yaml` L155 still says "until the CIO rules in writing".
- **F9 Medium (fairness).** B is called "most cushion", but D is higher at wide moats (25 v 20, addendum ¶2). The paper omits that B's 20/30/40% is as unsourced as 25–60% until the Owner rules. It also omits that B and D cut the rate below 12% for β under about 1.5 [D: (12 − 4.91…5.01)/4.75].
- **F10 Medium (Rule 4).** 菲比斯's dissent was written by the CIO ("expected; nothing on file") under the heading "travels intact".

## Bias
- **Tuned to pass? No.** The review began after 12% vetoed every name, and the rate lever loosens. But the order was fixed before Part 2, and B is stricter than D for INTU, the only name near the line: it needs a 10y of at most 3.93% under B, against 5.49% under D. F2 and F5 moved no name toward passing.
- **Groupthink:** the CIO, CRO and Tom all back B. The only dissent is anticipated.
- **Advice:** the limits and research-only lines are present.

## Required fixes
1. **Ranking:** append a dated note, body untouched: "Superseded by CRO addendum `45ff387` (pre-Part 2): B, D, C, A; VB-1 withdrawn; see paper §3."
2. **Part 1:** add a dated note: "After `58d363c`: not shown to be a cost of capital; 'hurdle rate' by prereg L16 only."
3. **Part 2:** list D without add-ons as a deviation; point "Filed in force" to `e318ddf`.
4. **Paper §2:** "Under A and B, most likely still no buys at the review prices. Under D, INTU could pass if its margin is set at the 25% floor and its 2-year β is about 0.9 or lower (the only reading, 62 weeks, is 0.84)."
5. **Paper:**
   - Cite Tom's check (items b–e).
   - Quote the CRO confirmation in full in §4.
   - "Its own terms" → "the CRO's 12 Dec restatement, which governs (`635a438`)".
   - Delete "The CRO should confirm".
   - Align watchlist L155.
6. **Paper §3:**
   - B: "most cushion at narrow and none/eroding; less than D at wide (20 v 25)".
   - C: "fails as pre-registered (CRO §5); passes only as later defined".
   - A: "fails because the 10y could exceed 12%".
   - Add one line: B's schedule takes its source from the Owner's ruling, and B and D lower the rate below 12% for β under about 1.5.
7. **Dissent:** get 菲比斯's own position, or retitle the entry "Anticipated, not filed".

**To 床狗:** options defined after a criterion ruling; headlines generalised across options; dissent drafted by the author.

*Audit of the argument, not a forecast. Not financial advice.*
