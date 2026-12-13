# CRO ruling: valuation-rules review, Q3 and options A–D (2026-12-12)

**John, CRO.** Per the CIO pre-registration (`reports/committee/2026-12-12-valuation-rules-review-prereg.md`, `089ff3c`). Part 2 not opened; no per-name figures. Law: `config/risk-limits.yaml`; method: 17 Nov §1.4, 4 Dec §3, A-8. [D] = my arithmetic. m = margin of safety, V = central value, d = stop distance. The interim 12% buy-below binds until the Owner rules.

## 1. Verdict

No option breaches the limits file; none is vetoed. B needs two compensating rules (§4); C fails criterion 1 unless its V is defined (§5).

## 2. Q3: not a duplicate

- **Different variable.** Cap = 1% ÷ (1 − T/E), T = stop × (1 − gap). No value term: m sets the entry E, never the size [D].
- **Different job.** Stop and 1% bound the *size* of each loss; m lowers how *often* value is wrong, so how often stops fire. The 20% drawdown budget is about 20 full-tail losses.
- **Overlap, one case:** a stop filled inside its planning gap caps the loss at 1% whatever m is.
- **m is the only cushion** when the stop fails: a halt, or a fall beyond the planning gap (a historical worst, not a bound).
- **They conflict at the stop,** which sells below the trigger, at a deeper discount than required. Hence VR-1, not removal of either.
- **Calibration** belongs to the CIO, 菲比斯 and the Owner; I enforce it (28 Jul).

## 3. What each option changes

- **Unchanged under A–D:** tail formula and percentage caps; 40% cluster, 20% band, A-8; 35% sector; 10% cash floor; leverage none; VaR; ADV.
- **Changed: only the trigger E.** Min LNW for one share = 100 × (E − T) scales with E; the percentage cap does not [D]. B shares D's rate, so at equal V its trigger is 1.07× D's for wide moats, 1.5× at the none/eroding end (schedule endpoints) [D]. Higher triggers are reached sooner and together; A-8 still binds.

**Trigger-to-stop gap.** As a share of E it is d under every option: 老詹 sets stops from price, not value. The stop sits at V × (1 − m)(1 − d) [D].
- **A, D:** same m, so the same position against each one's own V.
- **B:** the stop fires above D's trigger whenever d < 1 − (1 − m_D)/(1 − m_B): 6.25% for wide moats, 33.3% at the none/eroding end [D].
- **C:** no separate price trigger; the gap to V depends on duration: NOT COMPUTABLE.

## 4. Compensating rules

**If B is adopted** (binding on B-triggered entries; config lines need the Owner):
- **VB-1** None or eroding moat: tail budget 0.5% of LNW, not 1% [A: my judgement]. B's 20-point cut falls where permanent loss is likeliest.
- **VB-2** Tail across all open positions ≤ 5% of LNW (my proposal: a quarter of the drawdown budget). A-8 covers only Tier A/B.

**Under every option:**
- **VR-1** A stop-out voids that name's trigger until a re-issued valuation passes Ai 管理層 and the committee meets again.
- **VR-2** (B, C, D) Quarterly resets move E with no price move. The trigger in force is the last committed reset; one that lifts a trigger to or above the last close needs my re-ruling first.
- `stop_required` stays absolute.

## 5. Criterion 1

- **Required return below the 10y:** B and D cannot (β floor 0.80: ≥ 10y + 3.8 points) [D]; C cannot (≥ 10y + 3); A only if the 10y exceeded 12%.
- **Price at or above V:** A, B and D cannot (m ≥ 20%). C fails on the plain reading: at its own rate, "the spread" leaves no price discount. It passes only if V is fixed at a lower reference rate that C's rate always exceeds.
- **Cushion ranking:** A = D (25–60%) > B (20–40%) > C (none explicit). A's 12% adds unlabelled cushion where it exceeds the CAPM rate and subtracts it where lower (Part 2).

**Risk score:** not applicable (no position).

*Limit of the AI: structural arithmetic, not evidence that any option loses less in practice. Not financial advice.*

## Addendum 2026-12-13 — John, CRO

Re CIO ranking (`4b161f5`). No per-name figures.

1. **The guaranteed minimum per moat class governs**, not the schedule ends. No governing file maps 25–60% to moat classes (Part 1, `5d00fff`), so D guarantees only 25% per class. Discretion within a range is behavioural; this firm counts structural controls. Supersedes my §5 ranking.
2. **Cushion ranking: B > D > C.** B is higher at narrow (30 v 25) and none/eroding (40 v 25), where permanent loss is likeliest; D only at wide (25 v 20).
3. **A: FAILS criterion 1.** The test is "can": nothing in A stops a required return below the 10y. Remoteness is not a pass.
4. **VB-1 withdrawn** (it rested on the ends reading); VB-2 now applies under every option. B's stop can fire above D's floor trigger only at wide moats (d < 6.25%). VR-1, VR-2 stand.

**Confirmation 2026-12-13 — John, CRO.** Confirmed, one correction. The interim's 10 Dec terms (§5) ended it on the CIO's written ruling; my 12 Dec restatement (L3) moved that to the Owner's ruling, which governs; the CIO's paper does not end it. If the Owner picks B or D before the data exists, the interim and every 12% trigger lapse as buy triggers; my veto stands at any price until the first reset is committed, then VR-2. No 12% fallback.
