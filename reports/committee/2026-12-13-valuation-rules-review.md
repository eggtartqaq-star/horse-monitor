# Valuation-rules review: options paper

*CIO, 13 Dec 2026. Sources: pre-registration `089ff3c`, erratum `58d363c`, Part 1 `5d00fff`, CRO `de7dbaf`, `45ff387` (addendum) and `635a438` (confirmation), CIO ranking `4b161f5`, Part 2 `dd974da` (opened after the ranking), Tom's method check `f69d24c` (agent review, not independent), 菲比斯's position (`reports/equity/2026-12-13-moat-position-on-rules-review.md`), Ai 管理層's audit (PASS WITH CORRECTIONS). Recommendation only; no philosophy or config file changed; corrections listed at the end.*

## 1. The Owner's three decisions

| # | Decision | CIO recommendation |
|---|---|---|
| 1 | Which option: A, B, C or D; if B, whether to attach 菲比斯's two conditions (§5) | **B, with both conditions** |
| 2 | Approve the CRO's VB-2 as a config line | **Yes.** It binds only once you give the firm your liquid net worth |
| 3 | Allow the data that B or D needs | **Yes:** home.treasury.gov or fred.stlouisfed.org (10-year yield), and Webull read-only re-authorised (2-year price histories). spglobal.com or ssga.com matter only for C. sec.gov would let condition 1's labels be checked against filings |

## 2. What changes in practice

**Under A and B, most likely still no buys at the review prices** (the decision-record closes, Part 2 L20). **Under D, INTU could pass if its margin is set at the 25% floor and its 2-year β is about 0.9 or lower (the only reading, 62 weeks, is 0.84).**
- **Under A**, today's rule, all six saved names fail, even at A's lowest margin, 25% (Part 2).
- **Under B**, for any β, a name passes only if the 10-year yield is at most 0.82% to 3.93%, depending on the name [D: Part 2 break-even rate minus 3.80, B's minimum premium over the 10y, CRO §5]; META needs 0.31% at its measured β (Part 2). The only 10y readings on disk, 4.91–5.01% (8–10 Dec), are above all six (superseded search extracts: context, not input).
- **Under D**, the other five still fail. INTU at D's 25% floor needs a 10y of at most 5.49% at the lowest β [D]. Under B its narrow, eroding moat gets 40% and needs at most 3.93%: the CRO's guaranteed-minimum point, live. It played no part in the ranking.
- Other names, including KLAC, MU, INTC and BE, are unvalued under every option.

**What B changes.** Required return = 10-year yield + 2-year β × 4.75% (an unsourced convention, flagged). The buy price is then 20%, 30% or 40% below value as the moat is wide, narrow, or none/eroding, plus 菲比斯's conditional add-ons. Quarterly resets can move a buy price while the stock stands still (VR-2).

**The interim 12% if you pick B or D before the data exists.** The CRO's 12 Dec restatement, which governs (`635a438`): "The interim 12% buy-below binds until the Owner rules" (CRO ruling L3). Your ruling ends it and nothing replaces it: B's inputs are NOT COMPUTABLE and never substituted (pre-registration), and "The trigger in force is the last committed reset" (VR-2), of which there is none. So **no new buy can be recommended until the first B reset is committed** (CRO confirmation, quoted in full in §4). Price alerts set at 12% become prompts to re-value, not buy triggers. I advise against keeping 12% as a fallback: that is option A, which fails criterion 1.

**If you decline decision 3 again,** B and D can never run. The choice becomes a standing freeze on new buys (adopt B anyway) or keeping A, which fails criterion 1. A third, unranked route is a new pre-registration: a 10y source reachable here, or A with a 10y floor.

## 3. The options and the final order

| Rank | Option | Required return | Margin of safety | Criterion 1 |
|---|---|---|---|---|
| 1 | **B** | 10y + β × 4.75% | 20/30/40% by moat | Pass; most cushion at narrow and none/eroding; less than D at wide (20 v 25) |
| 2 | D | as B | 25–60%, no written mapping | Pass |
| 3 | C | market's implied return + 2/3/4 points, and ≥ 10y + 3 | the spread | Fails as pre-registered (CRO §5); passes only as later defined |
| — | A | 12% | 25–60% | **Fails** because the 10y could exceed 12% |

Ranking rule unchanged: criterion 1 is pass/fail plus the CRO's cushion ranking; lower criteria break ties. The addendum makes the guaranteed minimum per moat class govern (¶1), giving B > D > C (¶2), and fails A (¶3). That swaps B and D and closes my crux 1: cushion and philosophy fit both put B first. As pre-registered, C fails alongside A (audit F2); it ranks third only under the central value my ranking added after the CRO's fail, an option change (Tom 5e). Q1 being NOT COMPUTABLE stops C running and leaves open whether 12% beats the market's return; B's and D's places are untouched.

**B's schedule takes its source from the Owner's ruling (until then, 20/30/40% is as unsourced as 25–60%), and B and D lower the rate below 12% for β under about 1.5** [D: (12 − 4.91…5.01)/4.75; audit F9].

**Tom's open items** (`f69d24c`, 5b–e):
- (b) After the erratum, 12% is "not shown to be a cost of capital"; "hurdle rate" rests only on pre-registration L16's default clause.
- (c) Rounding of the filed INTU, MDT and AMD buy-belows ran in the non-conservative direction. The CRO's ruling `e318ddf` resolved it (audit F6).
- (d) D without add-ons is a deviation from pre-registration L27. Moot while those cells are NOT COMPUTABLE.
- (e) C's central value is an option change, as above.

## 4. CRO conditions (quoted or pointed to, per L-009)
- **VB-2**, now under every option (addendum ¶4): "Tail across all open positions ≤ 5% of LNW (my proposal: a quarter of the drawdown budget). A-8 covers only Tier A/B." (CRO ruling §4). The firm holds no positions (`config/portfolio.yaml` L27) and your liquid net worth is undisclosed (L31–32), so it changes nothing today.
- **VR-1 and VR-2** stand (CRO ruling §4, verbatim there); **VB-1** is withdrawn (addendum ¶4).
- **CRO confirmation 2026-12-13 (`635a438`), in full:** "Confirmed, one correction. The interim's 10 Dec terms (§5) ended it on the CIO's written ruling; my 12 Dec restatement (L3) moved that to the Owner's ruling, which governs; the CIO's paper does not end it. If the Owner picks B or D before the data exists, the interim and every 12% trigger lapse as buy triggers; my veto stands at any price until the first reset is committed, then VR-2. No 12% fallback."

## 5. 菲比斯's position, and dissent
- **菲比斯 (filed; his L3):** "**I support B.** The CIO's anticipated dissent (paper §5) is not my position. I withdraw the 25–60% schedule." This is not a dissent. A and D now rest on a schedule that its author has withdrawn. His two conditions go to the Owner with decision 1:
  1. **A written "eroding" test** (his L11–14): "after-tax ROIC or gross margin down over the last two reported years, or measured share loss"; "Ai 管理層 checks each label." **CIO: yes, once the exact wording is fixed.** The test runs on filing figures, which stay unverified while sec.gov is blocked. His META example (40%, L14) differs from Part 2 L35 (45%, with the add-on). This needs reconciling, but it is moot while B is NOT COMPUTABLE.
  2. **The add-ons stay** (his L15): "They move the margin up only and are written in each report." **CIO: yes.** Pre-registration L27 already applies them.
- **The CRO, on A (filed):** "The test is "can": nothing in A stops a required return below the 10y. Remoteness is not a pass." (addendum ¶3). Anyone proposing to keep 12% must answer this.
- **No dissent against B is on file.** The CIO, the CRO, Tom and 菲比斯 all back it. The strongest case against B is the audit's (Bias; F9): the review began after 12% vetoed every name, and B lowers the rate for β under about 1.5. The philosophy treats unanimity as a warning sign (belief 5).

## 6. Research agenda changes
- Add: if decision 3 is allowed, run B at the first quarterly reset (pre-registered work split).
- Add: if condition 1 is approved, 菲比斯 drafts the exact "eroding" test for the Owner.
- Add: the Owner to supply liquid net worth; VB-2 and every percentage limit depend on it.
- Hold: C until Q1 data is reachable; KLAC, MU, INTC and BE until models are saved.

*Limits of the AI: break-even rates are model values, not forecasts; the AI cannot predict prices. Tom's check is an agent review, not independent. Nothing here shows any option earns more.*

## Corrections 2026-12-13
Made per Ai 管理層's audit (`reports/committee/2026-12-13-valuation-rules-review-audit.md`) and the coordinator. The order and the recommendation are unchanged.
1. **Header:** Tom's check cited (`f69d24c`) instead of "pending". The confirmation, 菲比斯's position and the audit added (fix 5).
2. **§2:** headline qualified for D in the audit's wording; the D bullet trimmed (fix 4, F7).
3. **§2:**
   - "Its own terms" changed to "The CRO's 12 Dec restatement, which governs (`635a438`)".
   - "The CRO should confirm." deleted (fix 5, F8).
4. **§3:**
   - B's cushion qualified.
   - C now reads "fails as pre-registered (CRO §5); passes only as later defined".
   - A now reads "fails because the 10y could exceed 12%".
   - The source-and-rate line and Tom's items 5b–e added (fixes 5–6; F2, F9).
5. **§4:** confirmation `635a438` quoted in full (fix 5, F8).
6. **§1, §5, §6:**
   - The 菲比斯 dissent I had drafted is replaced by his filed position, which supports B.
   - His two conditions are put to the Owner, and sec.gov is added to decision 3.
   - "(travels intact)" dropped (fix 7, F10).
7. **Not applied:**
   - Fix 5's watchlist L155 is a config file; on 13 Dec it already cites `635a438`.
   - Fixes 1–3 concern other files.
