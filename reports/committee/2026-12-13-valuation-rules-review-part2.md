# Valuation-rules review: Part 2 (per-name results)

*𢦀鳩仔 (Valuation), 13 Dec 2026. **Descriptive only**: the CIO's ranking (`4b161f5`) was committed first and nothing here changes it. Prereg `089ff3c` as corrected by `58d363c`; C as the ranking defines it. Script: `reports/committee/models/2026-12-12-rules-review/part2.py`. No new valuations, no tuning, no recommendation. The CRO's interim 12% binds.*

## Answers
- **Only option A can be computed**, for all six names. Every B, C and D cell is NOT COMPUTABLE. B and D need rf, plus 2-year betas (only META has one). C needs Q1 and the 10y.
- **A reproduces the figures in force for all six, within $1.** For INTU, MDT and WFC, those figures are the 12% column of the 11 Dec correction, not the 10 Dec own-β headlines, which follow no option.
- **All six fail under A**, at the applied margin and also at 25%, the range floor. A's verdicts do not depend on the unmapped schedule.

## Option A: 12%, 菲比斯's applied margin
| | Review close | Central | Margin | Buy-below | MoS | Pass | Filed in force |
|---|---|---|---|---|---|---|---|
| AMD | 451.14 | 115.1 | 35% (30+5) | 74.8 | −292% | NO | $115 / $74.75 (val L101) |
| MRVL, post-deal | 151.91 | 60.9 | 40% (35+5) | 36.5 | −149% | NO | ~$61 / $36 (val L142) |
| INTU | 279.31 | 288.4 | 35% | 187.4 | +3.1% | NO | $289 / $188 (val L135) |
| MDT | 89.86 | 55.0 | 30% | 38.5 | −63.5% | NO | $55 / $39 (val L136) |
| WFC | 76.81 | 66.2 | 35% | 43.1 | −16.0% | NO | $66 / $43 (val L137) |
| META | 649.34 | 381.2 | 35% (30+5) | 247.8 | −70.3% | NO | $381.2 / $247.77 (run L11, L15) |

Closes: the decision records (2026-12-06 L8; value-scan L15; META L22). The filed figures were rounded: AMD $75, and MRVL $60 and $36.

## Options B, C, D
Every central, buy-below and pass is **NOT COMPUTABLE** (NC). D is shown at the **range ends, 25% and 60%**.

| | Moat (菲比斯) | B margin | B; D 25%; D 60% | C |
|---|---|---|---|---|
| AMD | narrow, widening | 35% (30+5) | NC: rf, β | NC: Q1, 10y |
| MRVL | narrow, stable | 35% (30+5) | NC: rf, β | NC: Q1, 10y |
| INTU | narrow, eroding | 40% | NC: rf, β | NC: Q1, 10y |
| MDT | narrow, stable | 30% | NC: rf, β | NC: Q1, 10y |
| WFC | narrow, stable | 30% | NC: rf, β | NC: Q1, 10y |
| META | wide, stable | 25% (20+5) | NC: rf (β 1.40) | NC: Q1, 10y |

**Mapping ambiguities** (moot while these cells are NC):
- META: counting "returns on capital eroding" (moat L9) would make B 45%. Part 1's "wide, stable" is used.
- WFC: the 35% is labelled "leverage", not an add-on, so B is 30%.
- D with add-ons (prereg L27): AMD, MRVL and META would be at 30% and 65%.
- C: "base-case DCF" may mean the base scenario or the weighted central.

## Context, not a result: break-even rates
r\* is the rate at which central × (1 − margin) equals the review close: a reverse DCF on each saved central rule (prereg work split). B or D passes iff rf + 4.75β ≤ r\*. The β floor makes that rate at least rf + 3.80 (CRO §5).

| r\* | margin 0 | B margin | D 25% | D 60% |
|---|---|---|---|---|
| AMD | 5.10% | 4.62% | 4.75% | 4.33% |
| MRVL | 6.24% | 5.27% | 5.53% | 4.68% |
| INTU | 12.44% | 7.73% | 9.29% | 5.95% |
| MDT | 8.45% | 6.81% | 7.09% | 5.22% |
| WFC | 10.28% | 7.68% | 8.07% | 5.68% |
| META | 8.24% | 6.97% | 6.97% | 5.24% |

- **META** (rf + 6.66): B, or D at 25%, needs rf ≤ 0.31%. D at 60% needs rf ≤ −1.42%. The margin-0 rate matches the filed 8.24% (run L48).
- **INTU:** the 13.75% on file solved the base scenario at the 274.01 intraday price.
- **CRO §5 cushion:** NC. For META, 12% exceeds the CAPM rate iff rf < 5.34%.

## July names
**KLAC, MU, INTC and BE** have no saved model. Every A–D cell is NOT COMPUTABLE.

## Deviations (for Ai 管理層)
1. Review prices are the decision-record closes. Five valuations were struck at intraday prices; none is re-dated.
2. MRVL is valued post-Lumentum only (moat L70).
3. The break-even table goes beyond the cells requested. It fills no cell.
4. B adds only the add-ons whose conditions the saved model meets.
5. The saved models were run unchanged before the script was written. META's output is byte-identical to the filed run.

*Limits: these are model values, not forecasts; the AI cannot predict prices. Research only: the committee and the Owner decide.*

---

**Note 2026-12-13 (CEO, per Ai 管理層 audit `reports/committee/2026-12-13-valuation-rules-review-audit.md`, correction 3):**
- **Deviation:** option D is shown at its range ends without the pre-registered add-ons (prereg L27). It has no effect while those cells are NOT COMPUTABLE.
- **Figures in force:** the "Filed in force" column is superseded by the CRO rounding ruling (`e318ddf`): INTU $187, MDT $38, AMD $74. Triggers round down to the dollar.
