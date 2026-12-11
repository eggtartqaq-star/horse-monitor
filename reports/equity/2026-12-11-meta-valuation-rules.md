# META: Valuation rules (phase 1 of 2)
**𢦀鳩仔 (Dept 2) · 2026-12-11.** Written before opening any META financial report or price. I read only the 4 Dec and 10 Dec valuations (with their corrections) and `models/2026-12-11-meta/datapack.md` lines 16–24 (the beta block). R1–R9 bind phase 2. Any departure is logged there as a deviation, never edited here. Tags: [A] assumption.

**R1 Method.** 10-year FCFF DCF on normalised mid-cycle economics. FCFF = EBIT after SBC × (1 − tax) + D&A − capex − Δworking capital. Tax = 巴爺爺's effective rate, floor 15%. Equity = EV − net debt, counting leases and off-balance-sheet data-centre financing as debt. Shares: Webull diluted.

**R2 AI capex.**
- Maintenance capex = gross PP&E by asset class ÷ the company's stated useful life. Reported D&A lags new spend, so it is not used. The rest is growth capex. Both are deducted in full.
- Depreciation catch-up: D&A is rolled forward by capex vintage, so margins carry the depreciation on capex already spent. Bear shortens server lives by one year.
- Terminal capex is never below D&A. Terminal reinvestment = g ÷ RONIC × NOPAT.

**R3 Discount rate.**
| Column | Rate | Status |
|---|---|---|
| House | 12.0% | **Binding** (CRO, 10 Dec) |
| Own β | 5.0% + 1.32 × 4.75% = 11.3% | Information |

Window: **250 daily**, as briefed. It is the most recent year and has the most observations. It leans bullish: it is the lowest of the three windows, has the lowest correlation (0.48) and carries no Blume adjustment. 500 daily (11.5%) and 104 weekly (12.6%) are sensitivity rows only. No debt credit is given in the rate.

**R4 Central** = ⅔ weighted DCF + ⅓ peer P/E. **Peers: GOOGL, PINS, RDDT.** SNAP is a reserve if its TTM EPS is above 0. Comps value = median Webull TTM P/E × 巴爺爺's normalised EPS after SBC. With fewer than 3 valid peers, comps are dropped (MDT precedent). Range = the same blend at the rate ±1 point, rounded to $5.

**R5 Scenarios [A], weighted 25 / 50 / 25.**
| Driver | Bear | Base | Bull |
|---|---|---|---|
| Revenue growth | Year 1 at half the base; one −5% ad-recession year; fades to 2.5% | Guidance, then a linear fade to 3.0% | TTM growth held 2 years, then a fade to 3.5% |
| Margin (Family of Apps, GAAP, after SBC) | TTM − full D&A catch-up − 3 pts | TTM − full catch-up | TTM − half the catch-up |
| Capex reaches mid-cycle intensity by | Year 7 | Year 5 | Year 3 |
| SBC | Expensed; no add-back; no buyback credit | Same | Same |
| Reality Labs loss ($) | Grows with revenue | Flat to year 5, then halves by year 10 | Breaks even by year 10 |
| Terminal g / RONIC | 2.5% / = rate | 3.0% / 15% | 3.5% / 20% |

**R6 Margin of safety.** The required margin of safety comes from 菲比斯's META moat report, which is not yet filed. It is not guessed: until that report is filed, no buy-below is published and the gate reads "pending".
- **Buy-below = central at 12% × (1 − required MoS).** This is binding.
- MoS at price = (central − price) ÷ central, using a timestamped Webull price.

**R7 Sensitivity.** Rate (11.3 / 11.5 / 12.0 / 12.6 / 13.0%) × growth scale (×0.7–×1.3). A second grid: rate × mid-cycle capex intensity (×0.8 / ×1.0 / ×1.2).

**R8 Committee score** = min(100, 50 × central at 12% ÷ price), the 10 Dec rule.

**R9 Anti-anchoring.**
- I will not open `webull/META_targets.json` or `META_rating.json`.
- I know from 社交媒體官 that the consensus mean is about $843. It is not an input. If the central lands within ±5% of it, I will flag that, as for INTU on 10 Dec.
- My general training-memory picture of META supplies no figure.

No value is computed in this file.
