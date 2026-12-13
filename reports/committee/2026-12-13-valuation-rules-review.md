# Valuation-rules review: options paper

*CIO, 13 Dec 2026. Sources: pre-registration `089ff3c`, erratum `58d363c`, Part 1 `5d00fff`, CRO ruling `de7dbaf` and addendum `45ff387`, CIO ranking `4b161f5`, Part 2 `dd974da` (descriptive; opened after the ranking). Tom's method check (`reports/quant/2026-12-13-rules-review-method-check.md`): **pending**, not on disk. Recommendation only; no philosophy or config file changed.*

## 1. The Owner's three decisions

| # | Decision | CIO recommendation |
|---|---|---|
| 1 | Which option: A, B, C or D | **B** |
| 2 | Approve the CRO's VB-2 as a config line | **Yes.** It binds only once you give the firm your liquid net worth |
| 3 | Allow the data that B or D needs | **Yes:** home.treasury.gov or fred.stlouisfed.org (10-year yield), and Webull read-only re-authorised (2-year price histories). spglobal.com or ssga.com matter only for C |

## 2. What changes in practice

**Most likely, still no buys at the review prices** (the decision-record closes, Part 2 L20):
- **Under A**, today's rule, all six saved names fail, even at A's lowest margin, 25% (Part 2).
- **Under B**, for any β, a name passes only if the 10-year yield is at most 0.82% to 3.93%, depending on the name [D: Part 2 break-even rate minus 3.80, B's minimum premium over the 10y, CRO §5]; META needs 0.31% at its measured β (Part 2). The only 10y readings on disk, 4.91–5.01% (8–10 Dec), are above all six (superseded search extracts: context, not input).
- **Under D**, five names still fail. INTU, at D's 25% floor, needs a 10y of at most 5.49% at the lowest β [D]; at those readings it could pass if its 2-year β is about 0.9 or lower (the non-governing 62-week reading is 0.84). Under B its narrow, eroding moat gets 40% and needs at most 3.93%: the CRO's guaranteed-minimum point, live. It played no part in the ranking.
- Other names, including KLAC, MU, INTC and BE, are unvalued under every option.

**What B changes.** Required return = 10-year yield + 2-year β × 4.75% (an unsourced convention, flagged). The buy price is then 20%, 30% or 40% below value as the moat is wide, narrow, or none/eroding, plus 菲比斯's conditional add-ons. Quarterly resets can move a buy price while the stock stands still (VR-2).

**The interim 12% if you pick B or D before the data exists.** Its own terms: "The interim 12% buy-below binds until the Owner rules" (CRO ruling L3). Your ruling ends it and nothing replaces it: B's inputs are NOT COMPUTABLE and never substituted (pre-registration), and "The trigger in force is the last committed reset" (VR-2), of which there is none. So **no new buy can be recommended until the first B reset is committed.** Price alerts set at 12% become prompts to re-value, not buy triggers. I advise against keeping 12% as a fallback: that is option A, which fails criterion 1. The CRO should confirm.

**If you decline decision 3 again,** B and D can never run. The choice becomes a standing freeze on new buys (adopt B anyway) or keeping A, which fails criterion 1. A third, unranked route is a new pre-registration: a 10y source reachable here, or A with a 10y floor.

## 3. The options and the final order

| Rank | Option | Required return | Margin of safety | Criterion 1 |
|---|---|---|---|---|
| 1 | **B** | 10y + β × 4.75% | 20/30/40% by moat | Pass; most cushion |
| 2 | D | as B | 25–60%, no written mapping | Pass |
| 3 | C | market's implied return + 2/3/4 points, and ≥ 10y + 3 | the spread | Pass, as the ranking defines it |
| — | A | 12% | 25–60% | **Fail** |

Ranking rule unchanged: criterion 1 is pass/fail plus the CRO's cushion ranking; lower criteria break ties. The addendum makes the guaranteed minimum per moat class govern (¶1), giving B > D > C (¶2), and fails A (¶3). That swaps B and D and closes my crux 1: cushion and philosophy fit both put B first. Q1 being NOT COMPUTABLE stops C running and leaves open whether 12% beats the market's return; B's and D's places are untouched.

## 4. CRO conditions (quoted or pointed to, per L-009)
- **VB-2**, now under every option (addendum ¶4): "Tail across all open positions ≤ 5% of LNW (my proposal: a quarter of the drawdown budget). A-8 covers only Tier A/B." (CRO ruling §4). The firm holds no positions (`config/portfolio.yaml` L27) and your liquid net worth is undisclosed (L31–32), so it changes nothing today.
- **VR-1 and VR-2** stand (CRO ruling §4, verbatim there); **VB-1** is withdrawn (addendum ¶4).

## 5. Dissent (travels intact)
- **菲比斯, on mapping** (expected; nothing on file). The 25–60% range was 菲比斯's; B replaces judgement inside it with a fixed schedule. 菲比斯's route: a D with a written minimum per moat class, which is a new option needing a new pre-registration. Minimums at or above B's would match or beat B's cushion.
- **The CRO, on A:** "The test is "can": nothing in A stops a required return below the 10y. Remoteness is not a pass." (addendum ¶3). Anyone proposing to keep 12% must answer this.

## 6. Research agenda changes
- Add: if decision 3 is allowed, run B at the first quarterly reset (pre-registered work split).
- Add: the Owner to supply liquid net worth; VB-2 and every percentage limit depend on it.
- Hold: C until Q1 data is reachable; KLAC, MU, INTC and BE until models are saved.

*Limits of the AI: break-even rates are model values, not forecasts; the AI cannot predict prices. Tom's check is an agent review, not independent. Nothing here shows any option earns more.*
