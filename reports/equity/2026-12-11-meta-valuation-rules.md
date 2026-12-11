# META: Valuation rules (phase 1 of 2)
**𢦀鳩仔 · 2026-12-11.** Written before I opened any META financials or price. Read: the 4 and 10 Dec valuations with their corrections, and `datapack.md` lines 16–24 (betas). Binding on phase 2, where any departure is logged. Parameters are assumptions [A].

**R1 Method.** 10-year FCFF DCF on mid-cycle economics. FCFF = EBIT after SBC × (1 − tax) + D&A − capex − ΔWC. Tax ≥ 15%; Webull diluted shares. Leases and off-balance-sheet data-centre financing count as debt.

**R2 AI capex.**
- **Maintenance** = gross PP&E ÷ stated useful life (D&A lags). The rest is **growth**. Both are deducted in full.
- **D&A** is rolled forward by capex vintage, so margins absorb the catch-up. Bear shortens server lives by one year.
- **Terminal:** capex ≥ D&A; reinvestment = g ÷ RONIC × NOPAT.

**R3 Rate.**
- **12.0% house rate (binding, CRO).**
- 11.3% own beta, for information.
- **Window: 250 daily**, as briefed: most recent year, most observations. It leans bullish (lowest of three, correlation 0.48, no Blume adjustment). 11.5% (500 daily) and 12.6% (104 weekly) are sensitivity rows only.

**R4 Central** = ⅔ weighted DCF + ⅓ peer P/E.
- **Peers: GOOGL, PINS, RDDT.** SNAP is reserve if EPS > 0.
- P/E leg: median Webull TTM P/E × normalised EPS after SBC; dropped if fewer than 3 peers are valid.
- Range: blend at the rate ±1 point, rounded to $5.

**R5 Scenarios (25 / 50 / 25)**
| | Bear | Base | Bull |
|---|---|---|---|
| Growth | Half of base, one −5% year, then 2.5% | Guidance, fading to 3.0% | TTM growth for 2 years, fading to 3.5% |
| Apps margin | TTM − catch-up − 3 pts | TTM − catch-up | TTM − half the catch-up |
| Capex reaches mid-cycle | Year 7 | Year 5 | Year 3 |
| Reality Labs loss | Grows with revenue | Flat to year 5, halved by year 10 | Zero by year 10 |
| Terminal g / RONIC | 2.5% / rate | 3.0% / 15% | 3.5% / 20% |

SBC: a cost in all cases; no buyback credit.

**R6 MoS** comes from 菲比斯's moat report, not yet filed; until then the gate is "pending". **Buy-below = central at 12% × (1 − MoS).**

**R7 Sensitivity.** Rate against growth (×0.7–1.3) and against capex intensity (×0.8–1.2).

**R8 Score** = min(100, 50 × central at 12% ÷ price).

**R9 Anti-anchoring.**
- I will not open `META_targets.json` or `META_rating.json`.
- I know of the ~$843 consensus mean (社交媒體官). It is not an input; a central within 5% of it gets flagged.

No value is computed here.
