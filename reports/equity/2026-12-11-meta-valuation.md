# META: Valuation
**𢦀鳩仔 (Dept 2) · 2026-12-11 · phase 2 of 2.**
- **Rules:** R1–R9 (`2026-12-11-meta-valuation-rules.md`, committed alone in `9991a1e`), applied unchanged. **Model:** `models/2026-12-11-meta/val_model.py`.
- **Prices [W]:** $664.00, 11 Dec intraday (not a close); $649.34, 10 Dec close.
- **Tags:** [W] Webull · [F] 巴爺爺 · [Mo] 菲比斯 · [Mg] Peter · [N] 修大哥 · [R] The dictator · [C] calculation · [A] gap-fill where the rules are silent, fixed before the first run.

## 1. Fair value and target price
| | **12% (binding)** | 11.3% (information) |
|---|---|---|
| Range (rate ±1 point, rounded to $5) | **$230–350** | $265–410 |
| **Central (target)** | **$284** | $329 |
| Margin of safety at $664 / $649.34 | **−134% / −129%** | −102% / −97% |
| Required margin of safety [Mo] | 30% | |
| **Buy-below** | **$198** (283.7 × 0.70, rounded down) | — |
| **Gate** | **NO** | NO |

- **R4 applied:** only GOOGL is on Webull (PINS, RDDT and SNAP not obtained). With fewer than 3 valid peers the P/E leg is dropped: **central = weighted DCF**.
- **30%, not 35%:** legal costs are deducted, and no scenario takes capex below 34.7% of revenue.

## 2. Assumptions
**Fixed by the rules:** FCFF = EBIT after SBC × (1 − 17% tax [F]) + D&A − capex; SBC a cost, no buyback credit; 10 years from FY2026E; terminal capex = D&A + g/RONIC × NOPAT.

| Input | Value |
|---|---|
| Revenue | TTM $241.6B [W]; FY26E $256.2B (9M plus the Q4 guide midpoint of $74.5B) [F] |
| Apps margin, TTM | 46.2% = (ex-items operating income $92.85B + RL loss $18.80B) ÷ revenue [W][F][C] |
| D&A by vintage | One pool, 7.0-year life, 3-quarter in-service lag. Fitted to reported D&A 2022–Q3'26 (RMSE 4.6%) [C] |
| Capex / revenue | 53.2% in 2026E (guide midpoint), fading linearly to a mid-cycle 34.7% [F][W] |
| Maintenance capex (R2; value-neutral) | Gross PP&E $353B ÷ 7.0 years = $50B ($19.6/share); ÷ 5.5 years = $64B [W][C] |
| Claims, net $225B | Leases signed but not commenced: $347B undiscounted [F], PV **$200B**. Legal: **$56B**, the midpoint of the $52–60B worst-plausible estimate [R]. Net debt $1.2B. Less long-term investments of $32.6B [W] |
| Q4'26 stub | FCFF −$25B: guided EBIT $24.6B, capex $53.3B [C] |
| Shares | 2.573B Webull diluted [W] |

**Gap-fills [A]:**
1. **Mid-cycle capex = FY2025's 34.7%:** the last full year, already at AI scale (pre-AI 2021–24 average 21.4%; TTM 43.2%). The largest single judgement (§5).
2. **Bear:** half the base growth each year, −5% in year 2, 2.5% floor. The one-year life cut applies to the blended life (7 → 6 years); the server share was not obtained.
3. **Leases:** PV at 6% over 15 years, starting in about 2 years. Commenced leases' rent is already in EBIT. Residual-value guarantees ($13B) and Hyperion (overlapping) are not added.
4. **Other:** ΔWC = 0; the mandatory preferred is value-neutral; the forward sale is excluded (+$5 if settled at $625).

## 3. Bear / base / bull (12%)
| Driver | Bear (25%) | Base (50%) | Bull (25%) |
|---|---|---|---|
| Revenue growth | 12.2%, then −5%, then half of base (≥2.5%) | 24.4% (Q4 guide y/y), fading to 3.0% | 27.5% (TTM) for 2 years, fading to 3.5% |
| Apps margin | TTM − catch-up − 3 points | TTM − catch-up | TTM − half the catch-up |
| Capex reaches mid-cycle | Year 7 | Year 5 | Year 3 |
| Reality Labs loss | Grows with revenue ($22–33B) | $18.8B flat to year 5, $9.4B by year 10 | Zero by year 10 |
| Terminal g / RONIC | 2.5% / rate | 3.0% / 15% | 3.5% / 20% |
| **$/share** | **−$35** | **$272** | **$627** |

**Weighted: $284.**
- **Base:** EBIT margin 36.9% (2027) → 28.2% (2036) as D&A rises from 13.5% to 27.0% of revenue; FCFF −$17B → +$143B. Terminal value is 66% of EV.
- **Bear:** EV of $134B is below $225B of claims. Kept as computed; a $0 floor would give a $292 central.

## 4. Method cross-check
- **P/E (information only, R4):** GOOGL's Webull P/E of 14.2× (10 Dec) × normalised EPS of $30.96 [F] = $440. META trades at 21.4× that EPS.
- **Why the DCF is lower:** EPS carries D&A of 10% of revenue while capex runs at 43–53%, and FCF after SBC is $0.67/share TTM [F]. The DCF charges that capex through the catch-up; a P/E does not.
- **Reverse DCF [C]:** $664 needs the base case at 8.2%, or, at 12%, mid-cycle capex of ~12% of revenue (below every year since 2021; lowest 15.7%).
- **Leases are the largest claim:** without them, central $361.

## 5. Sensitivity (weighted $/share)
| Rate \ growth scale | ×0.7 | ×0.85 | ×1.0 | ×1.15 | ×1.3 |
|---|---|---|---|---|---|
| 11.3% | 190 | 254 | 329 | 418 | 523 |
| 11.5% (500 daily) | 181 | 243 | 315 | 401 | 502 |
| **12.0%** | 161 | 217 | **284** | 362 | 455 |
| 12.6% (104 weekly) | 139 | 190 | 251 | 322 | 406 |
| 13.0% | 126 | 174 | 231 | 298 | 376 |

| Rate \ capex intensity | ×0.8 | ×0.9 | ×1.0 | ×1.1 | ×1.2 |
|---|---|---|---|---|---|
| 11.3% | 454 | 392 | 329 | 266 | 204 |
| **12.0%** | 401 | 342 | **284** | 225 | 167 |
| 13.0% | 338 | 285 | 231 | 177 | 124 |

No cell reaches $649. At capex ×0.8 (mid-cycle 27.8%) the 35% requirement applies: buy-below 401 × 0.65 = $260. Each $10B of legal costs = $3.9/share.

## 6. Margin of safety at current price [C]
- **Margin of safety:** (284 − 664) / 284 = **−134%**; **−129%** at the 10 Dec close. Price is 2.3× central.
- **Buy-below:** 283.7 × 0.70 = $198.6, carried as **$198**.
- **Class C (19 Jan; search extract [N][Mg]):** figures are per current share. With one C per A/B share trading at A's price, every figure halves (central $142, buy-below $99); a discount on non-voting C would leave A above half. A Delaware suit may delay issuance [Mg].

## 7. Valuation input to committee score
**Price attractiveness:** min(100, 50 × 284 / 664) = **21** (22 at the close). **Gate: NO.**

**Anti-anchoring (R9):**
- **Not opened:** `META_targets.json` and `META_rating.json`.
- **Consensus of about $843 (社交媒體官):** the central is 66% below it, well outside the ±5% flag band. The anchoring risk is not the consensus but my own gap-fills, listed below.
- **Leans bearish:** leases at a $200B PV; legal at worst-plausible; RL at $18.8B against a ~$15B 2027 indication (secondary); the life cut on the blended life; no SBC buyback credit.
- **Leans bullish:** base 2027 capex of $158B, against outlet estimates of $210–255B [N]; the 250-daily β; long-term investments at book; ΔWC zero.

**Not obtained:** P/Es for PINS, RDDT and SNAP; PP&E by asset class and stated lives; lease schedules and 30 Sep totals; 2027 capex guidance; an expected (not worst-case) legal value.

**Limits:** fair value is a model, not a forecast; the AI cannot predict prices. The agents share one data pack, and most non-Webull inputs are search extracts (sec.gov was unreachable).

Research and decision support, not financial advice.
