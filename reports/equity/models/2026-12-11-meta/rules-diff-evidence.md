# Audit evidence for the META valuation rules (CEO, 2026-12-11T19:01Z)

- `git diff 9991a1e HEAD -- rules`: (empty: unchanged since 9991a1e)
- val_model.py rerun:
    == Central (R4: P/E leg dropped, <3 valid peers -> central = weighted DCF)
    12.0% (binding): bear -35 base 272 bull 627 -> central 283.7; range $230-350 (raw 230.9-351.1)
    11.3% (information): bear -28 base 315 bull 714 -> central 329.0; range $265-410 (raw 266.6-410.3)
    11 Dec intraday 664.0: MoS@12% -134%  MoS@11.3% -102%  score 21.4  price/central 2.34x
    10 Dec close 649.34: MoS@12% -129%  MoS@11.3% -97%  score 21.8  price/central 2.29x
    == Information only (not in central)
- beta, 250 daily, recomputed from the Webull CSVs: 1.322

## git diff f005294 9991a1e -- rules
```diff
diff --git a/reports/equity/2026-12-11-meta-valuation-rules.md b/reports/equity/2026-12-11-meta-valuation-rules.md
index 3d05e21..e081279 100644
--- a/reports/equity/2026-12-11-meta-valuation-rules.md
+++ b/reports/equity/2026-12-11-meta-valuation-rules.md
@@ -1,44 +1,42 @@
 # META: Valuation rules (phase 1 of 2)
-**𢦀鳩仔 (Dept 2) · 2026-12-11.** Written before opening any META financial report or price. I read only the 4 Dec and 10 Dec valuations (with their corrections) and `models/2026-12-11-meta/datapack.md` lines 16–24 (the beta block). R1–R9 bind phase 2. Any departure is logged there as a deviation, never edited here. Tags: [A] assumption.
+**𢦀鳩仔 · 2026-12-11.** Written before I opened any META financials or price. Read: the 4 and 10 Dec valuations with their corrections, and `datapack.md` lines 16–24 (betas). Binding on phase 2, where any departure is logged. Parameters are assumptions [A].
 
-**R1 Method.** 10-year FCFF DCF on normalised mid-cycle economics. FCFF = EBIT after SBC × (1 − tax) + D&A − capex − Δworking capital. Tax = 巴爺爺's effective rate, floor 15%. Equity = EV − net debt, counting leases and off-balance-sheet data-centre financing as debt. Shares: Webull diluted.
+**R1 Method.** 10-year FCFF DCF on mid-cycle economics. FCFF = EBIT after SBC × (1 − tax) + D&A − capex − ΔWC. Tax ≥ 15%; Webull diluted shares. Leases and off-balance-sheet data-centre financing count as debt.
 
 **R2 AI capex.**
-- Maintenance capex = gross PP&E by asset class ÷ the company's stated useful life. Reported D&A lags new spend, so it is not used. The rest is growth capex. Both are deducted in full.
-- Depreciation catch-up: D&A is rolled forward by capex vintage, so margins carry the depreciation on capex already spent. Bear shortens server lives by one year.
-- Terminal capex is never below D&A. Terminal reinvestment = g ÷ RONIC × NOPAT.
-
-**R3 Discount rate.**
-| Column | Rate | Status |
-|---|---|---|
-| House | 12.0% | **Binding** (CRO, 10 Dec) |
-| Own β | 5.0% + 1.32 × 4.75% = 11.3% | Information |
-
-Window: **250 daily**, as briefed. It is the most recent year and has the most observations. It leans bullish: it is the lowest of the three windows, has the lowest correlation (0.48) and carries no Blume adjustment. 500 daily (11.5%) and 104 weekly (12.6%) are sensitivity rows only. No debt credit is given in the rate.
-
-**R4 Central** = ⅔ weighted DCF + ⅓ peer P/E. **Peers: GOOGL, PINS, RDDT.** SNAP is a reserve if its TTM EPS is above 0. Comps value = median Webull TTM P/E × 巴爺爺's normalised EPS after SBC. With fewer than 3 valid peers, comps are dropped (MDT precedent). Range = the same blend at the rate ±1 point, rounded to $5.
-
-**R5 Scenarios [A], weighted 25 / 50 / 25.**
-| Driver | Bear | Base | Bull |
+- **Maintenance** = gross PP&E ÷ stated useful life (D&A lags). The rest is **growth**. Both are deducted in full.
+- **D&A** is rolled forward by capex vintage, so margins absorb the catch-up. Bear shortens server lives by one year.
+- **Terminal:** capex ≥ D&A; reinvestment = g ÷ RONIC × NOPAT.
+
+**R3 Rate.**
+- **12.0% house rate (binding, CRO).**
+- 11.3% own beta, for information.
+- **Window: 250 daily**, as briefed: most recent year, most observations. It leans bullish (lowest of three, correlation 0.48, no Blume adjustment). 11.5% (500 daily) and 12.6% (104 weekly) are sensitivity rows only.
+
+**R4 Central** = ⅔ weighted DCF + ⅓ peer P/E.
+- **Peers: GOOGL, PINS, RDDT.** SNAP is reserve if EPS > 0.
+- P/E leg: median Webull TTM P/E × normalised EPS after SBC; dropped if fewer than 3 peers are valid.
+- Range: blend at the rate ±1 point, rounded to $5.
+
+**R5 Scenarios (25 / 50 / 25)**
+| | Bear | Base | Bull |
 |---|---|---|---|
-| Revenue growth | Year 1 at half the base; one −5% ad-recession year; fades to 2.5% | Guidance, then a linear fade to 3.0% | TTM growth held 2 years, then a fade to 3.5% |
-| Margin (Family of Apps, GAAP, after SBC) | TTM − full D&A catch-up − 3 pts | TTM − full catch-up | TTM − half the catch-up |
-| Capex reaches mid-cycle intensity by | Year 7 | Year 5 | Year 3 |
-| SBC | Expensed; no add-back; no buyback credit | Same | Same |
-| Reality Labs loss ($) | Grows with revenue | Flat to year 5, then halves by year 10 | Breaks even by year 10 |
-| Terminal g / RONIC | 2.5% / = rate | 3.0% / 15% | 3.5% / 20% |
+| Growth | Half of base, one −5% year, then 2.5% | Guidance, fading to 3.0% | TTM growth for 2 years, fading to 3.5% |
+| Apps margin | TTM − catch-up − 3 pts | TTM − catch-up | TTM − half the catch-up |
+| Capex reaches mid-cycle | Year 7 | Year 5 | Year 3 |
+| Reality Labs loss | Grows with revenue | Flat to year 5, halved by year 10 | Zero by year 10 |
+| Terminal g / RONIC | 2.5% / rate | 3.0% / 15% | 3.5% / 20% |
+
+SBC: a cost in all cases; no buyback credit.
 
-**R6 Margin of safety.** The required margin of safety comes from 菲比斯's META moat report, which is not yet filed. It is not guessed: until that report is filed, no buy-below is published and the gate reads "pending".
-- **Buy-below = central at 12% × (1 − required MoS).** This is binding.
-- MoS at price = (central − price) ÷ central, using a timestamped Webull price.
+**R6 MoS** comes from 菲比斯's moat report, not yet filed; until then the gate is "pending". **Buy-below = central at 12% × (1 − MoS).**
 
-**R7 Sensitivity.** Rate (11.3 / 11.5 / 12.0 / 12.6 / 13.0%) × growth scale (×0.7–×1.3). A second grid: rate × mid-cycle capex intensity (×0.8 / ×1.0 / ×1.2).
+**R7 Sensitivity.** Rate against growth (×0.7–1.3) and against capex intensity (×0.8–1.2).
 
-**R8 Committee score** = min(100, 50 × central at 12% ÷ price), the 10 Dec rule.
+**R8 Score** = min(100, 50 × central at 12% ÷ price).
 
 **R9 Anti-anchoring.**
-- I will not open `webull/META_targets.json` or `META_rating.json`.
-- I know from 社交媒體官 that the consensus mean is about $843. It is not an input. If the central lands within ±5% of it, I will flag that, as for INTU on 10 Dec.
-- My general training-memory picture of META supplies no figure.
+- I will not open `META_targets.json` or `META_rating.json`.
+- I know of the ~$843 consensus mean (社交媒體官). It is not an input; a central within 5% of it gets flagged.
 
-No value is computed in this file.
+No value is computed here.
```

## git diff addd940 9991a1e -- rules
```diff
diff --git a/reports/equity/2026-12-11-meta-valuation-rules.md b/reports/equity/2026-12-11-meta-valuation-rules.md
index 50574cb..e081279 100644
--- a/reports/equity/2026-12-11-meta-valuation-rules.md
+++ b/reports/equity/2026-12-11-meta-valuation-rules.md
@@ -1,40 +1,42 @@
 # META: Valuation rules (phase 1 of 2)
-**𢦀鳩仔 · 2026-12-11.** Written before opening any META financials or price. I read only the 4 and 10 Dec valuations (with their corrections) and `datapack.md` lines 16–24 (betas). These rules bind phase 2; any departure is logged there as a deviation. All parameters below are assumptions [A].
+**𢦀鳩仔 · 2026-12-11.** Written before I opened any META financials or price. Read: the 4 and 10 Dec valuations with their corrections, and `datapack.md` lines 16–24 (betas). Binding on phase 2, where any departure is logged. Parameters are assumptions [A].
 
-**R1 Method.** 10-year FCFF DCF, mid-cycle. FCFF = EBIT after SBC × (1 − tax) + D&A − capex − ΔWC. Tax = 巴爺爺's effective rate, minimum 15%. Leases and off-balance-sheet data-centre financing count as debt. Shares: Webull diluted.
+**R1 Method.** 10-year FCFF DCF on mid-cycle economics. FCFF = EBIT after SBC × (1 − tax) + D&A − capex − ΔWC. Tax ≥ 15%; Webull diluted shares. Leases and off-balance-sheet data-centre financing count as debt.
 
 **R2 AI capex.**
-- Maintenance capex = gross PP&E ÷ the stated useful life, not lagging D&A. The rest is growth capex. Both are deducted in full.
-- D&A is rolled forward by capex vintage, so margins absorb the catch-up. Bear shortens server lives by one year.
-- Terminal: capex ≥ D&A; reinvestment = g ÷ RONIC × NOPAT.
+- **Maintenance** = gross PP&E ÷ stated useful life (D&A lags). The rest is **growth**. Both are deducted in full.
+- **D&A** is rolled forward by capex vintage, so margins absorb the catch-up. Bear shortens server lives by one year.
+- **Terminal:** capex ≥ D&A; reinvestment = g ÷ RONIC × NOPAT.
 
 **R3 Rate.**
-- **12.0% house rate: binding** (CRO, 10 Dec).
-- **11.3% own beta:** 5.0% + 1.32 × 4.75%, for information only.
+- **12.0% house rate (binding, CRO).**
+- 11.3% own beta, for information.
+- **Window: 250 daily**, as briefed: most recent year, most observations. It leans bullish (lowest of three, correlation 0.48, no Blume adjustment). 11.5% (500 daily) and 12.6% (104 weekly) are sensitivity rows only.
 
-I use the **250-daily** window, as briefed, because it is the most recent year with the most observations. It leans bullish: it is the lowest of the three windows, has a correlation of only 0.48, and is not Blume-adjusted. 11.5% (500 daily) and 12.6% (104 weekly) are sensitivity rows only.
+**R4 Central** = ⅔ weighted DCF + ⅓ peer P/E.
+- **Peers: GOOGL, PINS, RDDT.** SNAP is reserve if EPS > 0.
+- P/E leg: median Webull TTM P/E × normalised EPS after SBC; dropped if fewer than 3 peers are valid.
+- Range: blend at the rate ±1 point, rounded to $5.
 
-**R4 Central** = ⅔ weighted DCF + ⅓ peer P/E. **Peers: GOOGL, PINS, RDDT**; SNAP is a reserve if its EPS is above 0. Comps value = median Webull TTM P/E × normalised EPS after SBC. With fewer than 3 valid peers, comps are dropped. Range = the blend at the rate ±1 point, rounded to $5.
-
-**R5 Scenarios, weighted 25 / 50 / 25.**
+**R5 Scenarios (25 / 50 / 25)**
 | | Bear | Base | Bull |
 |---|---|---|---|
-| Growth | Half of base in year 1; one −5% year; fades to 2.5% | Guidance, then fades to 3.0% | TTM growth for 2 years, then fades to 3.5% |
-| Family of Apps margin | TTM − catch-up − 3 pts | TTM − catch-up | TTM − half the catch-up |
-| Capex reaches mid-cycle in | Year 7 | Year 5 | Year 3 |
-| Reality Labs loss | Grows with revenue | Flat, then halves by year 10 | Zero by year 10 |
+| Growth | Half of base, one −5% year, then 2.5% | Guidance, fading to 3.0% | TTM growth for 2 years, fading to 3.5% |
+| Apps margin | TTM − catch-up − 3 pts | TTM − catch-up | TTM − half the catch-up |
+| Capex reaches mid-cycle | Year 7 | Year 5 | Year 3 |
+| Reality Labs loss | Grows with revenue | Flat to year 5, halved by year 10 | Zero by year 10 |
 | Terminal g / RONIC | 2.5% / rate | 3.0% / 15% | 3.5% / 20% |
 
-SBC is expensed in all three cases: no add-back and no buyback credit.
+SBC: a cost in all cases; no buyback credit.
 
-**R6 MoS.** The required margin comes from 菲比斯's moat report, which is not yet filed. Until it is, I publish no buy-below and the gate reads "pending".
-- **Buy-below = central at 12% × (1 − required MoS).**
-- MoS at price = (central − price) ÷ central, with a timestamped Webull price.
+**R6 MoS** comes from 菲比斯's moat report, not yet filed; until then the gate is "pending". **Buy-below = central at 12% × (1 − MoS).**
 
-**R7 Sensitivity.** Rate (11.3–13.0%) against growth scale (×0.7–1.3), and against capex intensity (×0.8–1.2).
+**R7 Sensitivity.** Rate against growth (×0.7–1.3) and against capex intensity (×0.8–1.2).
 
 **R8 Score** = min(100, 50 × central at 12% ÷ price).
 
-**R9 Anti-anchoring.** I will not open `META_targets.json` or `META_rating.json`. I know the consensus mean is about $843 (社交媒體官). It is not an input. If the central falls within ±5% of it, I will flag that. Training-memory figures are not used either.
+**R9 Anti-anchoring.**
+- I will not open `META_targets.json` or `META_rating.json`.
+- I know of the ~$843 consensus mean (社交媒體官). It is not an input; a central within 5% of it gets flagged.
 
 No value is computed here.
```
