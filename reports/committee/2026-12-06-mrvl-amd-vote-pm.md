# PM vote: MRVL vs AMD, four cases (2026-12-06)

**Morris, PM.** [C] `reports/risk/2026-12-04-mrvl-amd-cro-prereview.md` · [Q] `reports/quant/2026-12-04-mrvl-amd-corr-vol.md` · [V] `reports/equity/2026-12-04-mrvl-amd-valuation.md` (6 Dec correction) · [S] `reports/quant/2026-12-04-mrvl-amd-swing-evidence.md` · [T] `reports/technical/2026-12-04-mrvl-amd-technicals.md`. 4 Dec closes. (est.) = my arithmetic.

| Case | CRO [C §1] | Vote |
|---|---|---|
| MRVL swing | VETOED | **REJECT** |
| MRVL long-term | VETOED | **REJECT** |
| AMD swing | APPROVED WITH CONDITIONS | **MORE WORK** |
| AMD long-term | VETOED | **REJECT** |

## Portfolio fit
- **Concentration.** Webull is all cash; other brokers are undisclosed (`config/portfolio.yaml`). A-8 binds: "All Tier A/B names together: tail risk ≤ 1% of LNW and cluster ≤ 20% of LNW" [C §6]. It is stricter than the open 50%/40% defect, so no vote depends on the defect.
- **Correlation with what was sold.** Both names correlate 0.57–0.90 with AVGO, at 1.5–1.8× its volatility [Q]. MRVL–AMD is 0.83, so they count as one position [C §5].
  - One AMD share ≈ the dollar volatility of the two AVGO shares just sold: US$343 vs US$330 a year (est.).
  - Buying it reopens the AVGO exit with LNW still undisclosed.
- **Whole shares** (A-4 [C §3]; Webull settled cash caps AMD at 1 share, MRVL at 4):

| LNW US$ | MRVL swing | MRVL LT | AMD swing | AMD LT |
|---|---|---|---|---|
| 660 | 0 | 0 | 0 | 0 |
| 10,000 | 2 | 1 | 0 | 0 |
| 25,000 | 5 | 3 | 1 | 1 |
| 100,000 | 21 | 14 | 7 | 6 |

  At the CRO minimum, one AMD share spends the whole A-8 tail budget on one lot that cannot be split. My low-conviction rule halves the CRO cap, as for SKHY (`reports/portfolio/2026-11-13-skhy-sizing.md:21`). For the AMD swing that means **LNW ≈ US$25,900** (est.).
- **Opportunity cost.** T-bills pay ~3.9% (`reports/committee/2026-11-17-trading-plan.md:25`; not re-verified, because home.treasury.gov is blocked). Over AMD's 30-session time stop, that is ≈ US$2 on one share (est.), so risk is the real comparison:
  - **Risk:** US$50 to the stop, US$119 at the tail.
  - **Reward:** [T]'s targets are +US$49 / +US$84, from the mid-zone.
  - **Ratio:** reward:risk is 0.98/1.69 to the stop and 0.41/0.71 at the tail (est.).
  - **No hit rate on file** [S §4].
  - **ETF sleeve:** no approved idea. SPY at US$722.29 (`reports/risk/2026-11-27-bprime-stress.md:364`) is more than US$660 a share. SPY–AMD correlation is 0.80 [T §6].

## Cases
1. **MRVL swing: REJECT.**
   - Valuation veto, at 2.53× central [V].
   - Score 35, below ~40.
   - A pullback buy in a weekly downtrend.
2. **MRVL long-term: REJECT.**
   - Buy-below $36.
   - Tail exit −43% (est.).
   - Lumentum adds +49% shares.
3. **AMD swing: MORE WORK.**
   - Fit is NOT COMPUTABLE without LNW.
   - It becomes APPROVE only if, by the 18 Dec close:
     - LNW ≥ ~US$25,900 and every holding are shown by a dated statement or a read-only pull;
     - A-1 to A-10 [C §6] are met in full.
   - Otherwise it lapses to REJECT.
   - Dissent: 3.92× central [V]; macro score 30.
4. **AMD long-term: REJECT.**
   - 3.92× central; the bull case is 63% below the price.
   - Buy-below $75.
   - Tail exit −36% (est.).

## The ~US$660 during the blackout
**Hold it as settled cash at Webull. Its job is funding, not yield.**
- **A T-bill ETF until 21 Dec** earns ≤ ~US$1 gross before withholding, against ~US$1.32 of spread at 10 bp per side (est.). The net is zero or negative.
- **E-1** (`reports/risk/2026-11-17-mu-skhy-style-cro.md:356`) may apply. John rules on that.
- **A-3** needs settled cash ≥ the order value.
- **Nothing approved by the 27 Jan FOMC:** revisit Futu interest or a T-bill ETF (`reports/committee/2026-11-28-v66-keep-vote-pm.md` §4).
- **If it is living money:** R-3 says "12 months of living money outside any risk asset".

**Implementation:**
- **So Ma:** no rebalance; config unchanged.
- **Zac:** run A-4 when LNW arrives.
- **死潘狗:** no ticket.

*These are past correlations, not forecasts, and the agents share one data pack. Not financial advice. The Owner places every order.*
