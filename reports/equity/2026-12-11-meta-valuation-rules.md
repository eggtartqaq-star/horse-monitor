# META: Valuation rules (phase 1 of 2)
**𢦀鳩仔 · 2026-12-11.** Written before opening any META financials or price. I read only the 4 and 10 Dec valuations (with their corrections) and `datapack.md` lines 16–24 (betas). These rules bind phase 2; any departure is logged there as a deviation. All parameters below are assumptions [A].

**R1 Method.** 10-year FCFF DCF, mid-cycle. FCFF = EBIT after SBC × (1 − tax) + D&A − capex − ΔWC. Tax = 巴爺爺's effective rate, minimum 15%. Leases and off-balance-sheet data-centre financing count as debt. Shares: Webull diluted.

**R2 AI capex.**
- Maintenance capex = gross PP&E ÷ the stated useful life, not lagging D&A. The rest is growth capex. Both are deducted in full.
- D&A is rolled forward by capex vintage, so margins absorb the catch-up. Bear shortens server lives by one year.
- Terminal: capex ≥ D&A; reinvestment = g ÷ RONIC × NOPAT.

**R3 Rate.**
- **12.0% house rate: binding** (CRO, 10 Dec).
- **11.3% own beta:** 5.0% + 1.32 × 4.75%, for information only.

I use the **250-daily** window, as briefed, because it is the most recent year with the most observations. It leans bullish: it is the lowest of the three windows, has a correlation of only 0.48, and is not Blume-adjusted. 11.5% (500 daily) and 12.6% (104 weekly) are sensitivity rows only.

**R4 Central** = ⅔ weighted DCF + ⅓ peer P/E. **Peers: GOOGL, PINS, RDDT**; SNAP is a reserve if its EPS is above 0. Comps value = median Webull TTM P/E × normalised EPS after SBC. With fewer than 3 valid peers, comps are dropped. Range = the blend at the rate ±1 point, rounded to $5.

**R5 Scenarios, weighted 25 / 50 / 25.**
| | Bear | Base | Bull |
|---|---|---|---|
| Growth | Half of base in year 1; one −5% year; fades to 2.5% | Guidance, then fades to 3.0% | TTM growth for 2 years, then fades to 3.5% |
| Family of Apps margin | TTM − catch-up − 3 pts | TTM − catch-up | TTM − half the catch-up |
| Capex reaches mid-cycle in | Year 7 | Year 5 | Year 3 |
| Reality Labs loss | Grows with revenue | Flat, then halves by year 10 | Zero by year 10 |
| Terminal g / RONIC | 2.5% / rate | 3.0% / 15% | 3.5% / 20% |

SBC is expensed in all three cases: no add-back and no buyback credit.

**R6 MoS.** The required margin comes from 菲比斯's moat report, which is not yet filed. Until it is, I publish no buy-below and the gate reads "pending".
- **Buy-below = central at 12% × (1 − required MoS).**
- MoS at price = (central − price) ÷ central, with a timestamped Webull price.

**R7 Sensitivity.** Rate (11.3–13.0%) against growth scale (×0.7–1.3), and against capex intensity (×0.8–1.2).

**R8 Score** = min(100, 50 × central at 12% ÷ price).

**R9 Anti-anchoring.** I will not open `META_targets.json` or `META_rating.json`. I know the consensus mean is about $843 (社交媒體官). It is not an input. If the central falls within ±5% of it, I will flag that. Training-memory figures are not used either.

No value is computed here.
