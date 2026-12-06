# Decision Record — FIVE-NAME REVIEW — NO ACTION TAKEN — 2026-07-28

**Status:** CLOSED (no position initiated in any name)
**Type:** negative decision (a decision *not* to act is still a decision and is journalled)
**Raised by:** code review 2026-07-28 — five verdicts had been delivered to the Owner with
zero decision records, leaving every re-entry trigger only inside a binary PDF.
**This record is append-only.**

## Thesis
The Owner asked the firm to research five names. All five were researched, audited and
ruled on. **None was approved.** Four carry a formal CRO veto; one (MU) is
approved-with-conditions but priced far above the firm's fair value. The unifying reason
is price, not business quality — see the firm-level finding below.

## The five, with their binding triggers

| Name | Verdict | Risk | Price at review | Firm fair value | **Re-entry trigger (binding)** |
|---|---|---|---|---|---|
| KLAC | CRO veto — valuation only | 31 | $212.75 | $95–160 | Watch **~$130**; size toward **~$95–105**. Strongest candidate of the five. |
| MU | Watch; approved w/ conditions, ≤6.5% | 38 | $806.46 | $250–400 | Zone **$780–805 only on a daily close >$830**; deeper **$680–705**. Q4-26 HBM contract repricing. |
| MRVL | CRO VETO | 24 | $188.68 | $55–105 | **~$70**, or a documented re-rating. A third lost socket (Trainium 4 / Maia 300 / Merope) kills it. |
| INTC | CRO VETO | 28 | $91.68 | $22–55 | **Hard gate: nothing at or above $45.** Two committed 14A customers by mid-2027 AND DCAI ≥35% margins post-shortage. |
| BE | CRO VETO | 18 | $214.96 | $35–59 | Related-party revenue **falling as a share of total** in the FY2026 10-K. Cap 1.25% NAV if ever cleared. |

## Key assumptions behind the "no"
1. Fair values are built on **normalised mid-cycle economics**, not peak-cycle margins — owner: 𢦀鳩仔 / 菲比斯.
2. The AI-capex boom funding all five is **cyclical in its rate of change**, even if secular in direction — owner: Peterson / Elon Musk.
3. The firm's required margin of safety (25–60% by moat quality) is **correctly calibrated** — owner: 菲比斯. **This assumption is contested; see dissent.**

## Dissent (recorded verbatim — the most valuable part of this record)
- **John (CRO):** *"Risk has not been the binding constraint in any of the five — the valuation gate has. If the intent is to hold positions rather than cash, the conversation is about the required margin of safety in the investment philosophy, not about my limits. I will enforce whatever is decided; I will not lower a gate on my own authority."*
- **𢦀鳩仔 on INTC:** records it as *"the first name in this sequence where the operating fundamentals are genuinely improving"*, with a negative resting **on price alone**, and pre-registers triggers that would take his base to $70–85.
- **Ai 管理層:** the old single scorecard put ~60% of its weight on price, so the **best-improving business of the five scored lowest**. Warned the architecture was *"building a false record that the desk has examined five bad businesses when it has examined at least one good one at a price it didn't like."*

## Firm-level findings (the real output of this review)
1. **All five names are one bet** — memory, silicon, tools, processors and electricity, all funded from the same hyperscaler AI capex budget. Intel's >$20B capex *is* KLA's revenue. Holding several is concentration, not diversification.
2. **The scorecard was rebuilt** into two axes (Business Quality / Price Attractiveness) so a good company at a bad price is never again recorded as a bad company.
3. **Config defect, open:** targets AI 0.30 + tech 0.20 = 0.50 breach `max_correlated_cluster: 0.40`. Escalated five times; **awaiting Owner ruling.**
4. **Config gap, open:** limits cap *exposure* in dollars, not *risk*. Five names at 1% risk each that load one factor are one 5% risk and nothing notices.
5. **`config/portfolio.yaml` is still empty** — every percentage limit is a fraction of an unknown NAV. Escalated five times.

## Pre-registered review conditions
- Any name re-enters research **only** on its trigger above.
- The Owner's ruling on the margin-of-safety calibration may change all five verdicts at once; if it does, this record is superseded by a new one rather than edited.
- Next scheduled re-check: on the trigger, or on the Q3-2026 prints.

## Lessons routed
To `memory/lessons.md` and 床狗: five audit findings across the batch (bad price feed; a report that failed to save while the CEO recorded it as filed; analyst-level narrative lock-in; a false profit figure crossed by four analysts; and the scorecard weighting defect). Highest-value recurring pattern: **no analyst cross-checks another analyst's headline figure.**

**2026-12-06 (appended, 腦大裝草):** the MRVL "~$70, or a documented re-rating" trigger above is RETIRED and superseded by `memory/decisions/2026-12-06-mrvl-amd-review.md` (new trigger ≤ 60% of the latest post-Lumentum central, today $36; committee at ≤ $61); the third-lost-socket kill carries forward, and nothing above is edited.
