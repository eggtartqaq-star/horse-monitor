# META: Valuation
**𢦀鳩仔 (Dept 2) · 2026-12-11 · phase 2 of 2.**

## Re-issue 2026-12-11 (Ai 管理層 audit: PASS WITH CORRECTIONS; findings 1–4 applied)
- **Rules:** the final text was committed alone in `9991a1e` and is unchanged since (CEO evidence). Two earlier drafts were auto-saved in `f005294` and `addd940`. **They are not wording-only** (see Provenance below).
- **Prices [W]:** $664.00, 11 Dec intraday; $649.34, 10 Dec close.
- **Model:** `models/2026-12-11-meta/val_model.py`.

| | **12% (binding)** | 11.3% (information) |
|---|---|---|
| Range (rate ±1 point, rounded to $5) | **$345–425** | $370–465 |
| **Central** = ⅔ DCF + ⅓ P/E leg | **$381** (⅔ × $279.1 + ⅓ × $585.4) | $411 |
| Margin of safety at $664 / $649.34 | **−74% / −70%** | −61% / −58% |
| **Buy-below** (30% [Mo]) | **$266** (381.2 × 0.70, rounded down) | — |
| Price score (R8) | **29** (29 at the close) | — |
| **Gate** | **NO** | NO |

- **Scenarios at 12%:** bear −$40, base $267, bull $623 (weighted 25/50/25).
- **What passing would take:** a central of $949 at $664. The central equals the price only at an 8.1% rate.

**What changed**
1. **R4 applied (+$102.1).** Webull read-only, 11 Dec ~20:21 UTC: GOOGL 13.98×, PINS 68.06×, RDDT 19.37×, all with EPS > 0. SNAP, the reserve, has negative EPS. Median 19.37× × $30.22 = **$585.4**.
2. **Legal $67.9B, was $56B (−$3.1).**
   - **The settlement, reconciled:**
     - **Size:** Meta says up to ~$18.59B [F, 8-K extract]. The AGs' headline is $17.1B: at least $12.1–12.2B over 10 years, plus ~$5B contingent on YouTube and TikTok adopting the terms [N][R][Mo].
     - **Charged: $11.89B** [R, secondary]. Of this, $9.89B (Q3) is confirmed [F]; the other $2.0B is unreconciled, possibly part of Q2's $2.40B legal charge [F].
     - **Unpaid at 30 Sep:** Q3 operating cash flow was not reduced [F].
     - **Not charged:** up to $6.70B, contingent, already inside the $52–60B estimate.
   - **Used here:** $11.89B + the $56B midpoint = $67.89B.
3. **Normalised EPS $30.22** (Q4'25 at $8.15, audit F5). Keeping $30.96 would have added $4.8.
4. **Margin of safety: 30%.** The central carries legal costs through the DCF leg. The P/E leg carries none, so the central deducts $17.6 of the $26.4/share legal claim. If 菲比斯 rules that this triggers his 35%, the buy-below is **$247**.

**Method cross-check.** The two legs disagree by 2.1×; they are averaged because R4 says so. Three reasons for the gap:
- The P/E leg capitalises EPS that carries D&A of ~10% of revenue, while capex runs at 43–53%.
- It carries no leases ($77.7/share) and no legal costs ($26.4/share).
- The median peer, RDDT, is a low-capex business. GOOGL alone, the capex-heavy peer, gives $422.

**Departures from the committed rules** (effect on the 12% central)
| Rule | Departure | Effect |
|---|---|---|
| R1 | $13B of residual-value guarantees not counted as debt | −$3.4 if added at face |
| R1 | Hyperion ($45.95B maximum exposure) not added. Overlap with the leases was assumed, **not evidenced** | up to −$11.9 |
| R1 | Leases at $347B [F], not $355.7B (Elon Musk, secondary; audit F7) | −$1.3 |
| R2 | Fitted 7.0-year blended life, not stated lives by asset class (not obtained) | +$1.3 / +$3.8 at the next-best fits (8 or 9 years) |
| R2 | Bear life cut applied to the blended life | −$0.2 with a 0.5-year cut; −$0.4 with none. In FCFF, extra D&A only adds tax shield |
| R4 | Dropped originally for missing data, not invalid peers; **now applied** | +$102.1 |
| Bear sign | Kept negative (−$40): equity is below claims | +$6.7 with a $0 floor |

**Provenance: the drafts differ in substance, not only wording.** I cannot give the confirmation the CEO asked for. My phase-1 statement "no change in substance" was wrong.
- All three versions were committed within 86 seconds during phase 1.
- That I had not opened META financials by then is my own record only (audit F4).

| Rule | Draft | Final | Effect if the draft governs |
|---|---|---|---|
| R5 margin | "Family of Apps, GAAP, after SBC" (f005294) | "Apps margin" | **−$53.6**: GAAP TTM 40.6% vs ex-items 46.2%, with legal then only the unpaid $11.89B. Central $328, buy-below $229 |
| R4 EPS | "巴爺爺's normalised EPS" (f005294) | "normalised EPS" | +$4.8 at his $30.96 |
| R1 tax | "巴爺爺's effective rate, floor 15%" (both) | "≥ 15%" | 0 at his 17% Q3 rate; +$4.6 at his 16% Q4 estimate |
| R5 bear growth | "half the base in year 1 … fades to 2.5%" (both) | "half of base … then 2.5%" | +$1.3 |
| R7 | "mid-cycle capex intensity" (f005294) | "capex intensity" | Grid only: ×0.8 cell $444 vs $459 |
| R2, R3, R6, R9 | Asset class; no debt credit; margin-of-safety formula; training memory | Dropped | 0: the first is covered by the R2 departure above; the rest were followed |

**The gate is NO under every reading.** Under the audit's test ("any rule change beyond wording → FAIL"), the ruling belongs to Ai 管理層 and the CEO.

**Sensitivity: central, $/share** (P/E leg fixed at $585)
| Rate \ growth scale | ×0.7 | ×0.85 | ×1.0 | ×1.15 | ×1.3 |
|---|---|---|---|---|---|
| 11.3% | 319 | 361 | 411 | 471 | 541 |
| 11.5% | 313 | 354 | 402 | 459 | 527 |
| **12.0%** | 299 | 337 | **381** | 434 | 496 |
| 12.6% | 285 | 319 | 359 | 407 | 463 |
| 13.0% | 276 | 308 | 346 | 391 | 443 |

| Rate \ capex intensity | ×0.8 | ×0.9 | ×1.0 | ×1.1 | ×1.2 |
|---|---|---|---|---|---|
| 11.3% | 495 | 453 | 411 | 370 | 328 |
| **12.0%** | 459 | 420 | **381** | 342 | 303 |
| 13.0% | 417 | 382 | 346 | 310 | 275 |

- **No cell reaches $649.**
- **Capex ×0.8:** mid-cycle 27.8% is below 30%, which triggers the 35% requirement: buy-below $298.
- **Legal:** each further $10B costs $2.6 on the central.

**Corrected bias lists**
- **Leans bearish:**
  - leases deducted (−$51.8; central $433 without them);
  - legal at worst-plausible plus the unpaid accrual;
  - Reality Labs at $18.8B against ~$15B for 2027 (secondary);
  - bear kept negative (−$6.7);
  - no SBC buyback credit.
- **Leans bullish:**
  - the P/E leg carries no legal or lease costs;
  - base 2027 capex of $158B against $210–255B outlet estimates [N];
  - residual-value guarantees and Hyperion excluded;
  - leases at the lower $347B;
  - ex-items margin rather than draft 1's "GAAP";
  - the 250-daily β;
  - long-term investments at book;
  - ΔWC zero.
- **Direction unknown:** the blended life and its bear cut (−$0.4 to +$3.8).
- **Anti-anchoring:** `META_targets.json` and `META_rating.json` not opened. The central is 55% below the ~$843 consensus, so there is no flag.

**Class C:** charter effective 19 Jan (search extract); distribution not dated; possibly not before the trial (unverified). All figures are per current share. If C trades at parity with A, they halve (central $191, buy-below $133).

---

## Original issue, 2026-12-11 (superseded figures struck through)
- **Rules:** R1–R9 (`2026-12-11-meta-valuation-rules.md`, committed alone in `9991a1e`), ~~applied unchanged~~ (see Departures in the re-issue). **Model:** `models/2026-12-11-meta/val_model.py`; `central(..., v1=True)` reproduces this issue.
- **Prices [W]:** $664.00, 11 Dec intraday (not a close); $649.34, 10 Dec close.
- **Tags:** [W] Webull · [F] 巴爺爺 · [Mo] 菲比斯 · [Mg] Peter · [N] 修大哥 · [R] The dictator · [C] calculation · [A] gap-fill where the rules are silent, fixed before the first run.

## 1. Fair value and target price
| | **12% (binding)** | 11.3% (information) |
|---|---|---|
| Range (rate ±1 point, rounded to $5) | ~~$230–350~~ | ~~$265–410~~ |
| **Central (target)** | ~~$284~~ | ~~$329~~ |
| Margin of safety at $664 / $649.34 | ~~−134% / −129%~~ | ~~−102% / −97%~~ |
| Required margin of safety [Mo] | 30% | |
| **Buy-below** | ~~$198~~ (~~283.7~~ × 0.70, rounded down) | — |
| **Gate** | **NO** | NO |

- ~~**R4 applied:** only GOOGL is on Webull (PINS, RDDT and SNAP not obtained). With fewer than 3 valid peers the P/E leg is dropped: central = weighted DCF.~~ Superseded: the peers were not obtained, not invalid. R4 is now applied.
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
| Claims, net ~~$225B~~ | Leases signed but not commenced: $347B undiscounted [F], PV **$200B**. Legal: ~~$56B~~, the midpoint of the $52–60B worst-plausible estimate [R]. Net debt $1.2B. Less long-term investments of $32.6B [W] |
| Q4'26 stub | FCFF −$25B: guided EBIT $24.6B, capex $53.3B [C] |
| Shares | 2.573B Webull diluted [W] |

**Gap-fills [A]:** (items 2 and 3 are rule departures; they are priced in the re-issue)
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
| **$/share** | ~~−$35~~ | ~~$272~~ | ~~$627~~ |

**Weighted: ~~$284~~.**
- **Base:** EBIT margin 36.9% (2027) → 28.2% (2036) as D&A rises from 13.5% to 27.0% of revenue; FCFF −$17B → +$143B. Terminal value is 66% of EV.
- **Bear:** EV of $134B is below ~~$225B~~ of claims. Kept as computed; a $0 floor would give a ~~$292~~ central.

## 4. Method cross-check
- **P/E (information only, R4):** GOOGL's Webull P/E of ~~14.2×~~ (10 Dec) × normalised EPS of ~~$30.96~~ [F] = ~~$440~~. META trades at ~~21.4×~~ that EPS.
- **Why the DCF is lower:** EPS carries D&A of 10% of revenue while capex runs at 43–53%, and FCF after SBC is $0.67/share TTM [F]. The DCF charges that capex through the catch-up; a P/E does not.
- **Reverse DCF [C]:** $664 needs the base case at ~~8.2%~~, or, at 12%, mid-cycle capex of ~12% of revenue (below every year since 2021; lowest 15.7%).
- **Leases are the largest claim:** without them, central ~~$361~~.

## 5. Sensitivity (weighted $/share; DCF only, superseded)
| Rate \ growth scale | ×0.7 | ×0.85 | ×1.0 | ×1.15 | ×1.3 |
|---|---|---|---|---|---|
| 11.3% | ~~190~~ | ~~254~~ | ~~329~~ | ~~418~~ | ~~523~~ |
| 11.5% (500 daily) | ~~181~~ | ~~243~~ | ~~315~~ | ~~401~~ | ~~502~~ |
| **12.0%** | ~~161~~ | ~~217~~ | ~~284~~ | ~~362~~ | ~~455~~ |
| 12.6% (104 weekly) | ~~139~~ | ~~190~~ | ~~251~~ | ~~322~~ | ~~406~~ |
| 13.0% | ~~126~~ | ~~174~~ | ~~231~~ | ~~298~~ | ~~376~~ |

| Rate \ capex intensity | ×0.8 | ×0.9 | ×1.0 | ×1.1 | ×1.2 |
|---|---|---|---|---|---|
| 11.3% | ~~454~~ | ~~392~~ | ~~329~~ | ~~266~~ | ~~204~~ |
| **12.0%** | ~~401~~ | ~~342~~ | ~~284~~ | ~~225~~ | ~~167~~ |
| 13.0% | ~~338~~ | ~~285~~ | ~~231~~ | ~~177~~ | ~~124~~ |

No cell reaches $649. At capex ×0.8 (mid-cycle 27.8%) the 35% requirement applies: buy-below ~~401~~ × 0.65 = ~~$260~~. Each $10B of legal costs = ~~$3.9~~/share.

## 6. Margin of safety at current price [C]
- **Margin of safety:** ~~(284 − 664) / 284 = −134%; −129% at the 10 Dec close. Price is 2.3× central.~~
- **Buy-below:** ~~283.7 × 0.70 = $198.6, carried as $198.~~
- **Class C:** charter effective 19 Jan (search extract); distribution not dated; possibly not before the trial (unverified) [N][Mg]. Figures are per current share. With one C per A/B share trading at A's price, every figure halves (central ~~$142~~, buy-below ~~$99~~); a discount on non-voting C would leave A above half.

## 7. Valuation input to committee score
**Price attractiveness:** min(100, 50 × ~~284~~ / 664) = ~~21~~ (~~22~~ at the close). **Gate: NO.**

**Anti-anchoring (R9):**
- **Not opened:** `META_targets.json` and `META_rating.json`.
- **Consensus of about $843 (社交媒體官):** the central is ~~66%~~ below it, well outside the ±5% flag band. The anchoring risk is not the consensus but my own gap-fills, listed below.
- **Leans bearish:** leases at a $200B PV; legal at worst-plausible; RL at $18.8B against a ~$15B 2027 indication (secondary); ~~the life cut on the blended life~~; no SBC buyback credit. (Lists corrected in the re-issue.)
- **Leans bullish:** base 2027 capex of $158B, against outlet estimates of $210–255B [N]; the 250-daily β; long-term investments at book; ΔWC zero.

**Not obtained:** P/Es for PINS, RDDT and SNAP; PP&E by asset class and stated lives; lease schedules and 30 Sep totals; 2027 capex guidance; an expected (not worst-case) legal value.

**Limits:** fair value is a model, not a forecast; the AI cannot predict prices. The agents share one data pack, and most non-Webull inputs are search extracts (sec.gov was unreachable).

Research and decision support, not financial advice.
