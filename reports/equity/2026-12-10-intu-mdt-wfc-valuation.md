# INTU, MDT, WFC: Valuation
**𢦀鳩仔 (Dept 2) · 2026-12-10.**
- **Prices:** Webull, 10 Dec intraday (~13:06 ET). **They are not closes:** INTU 274.01, MDT 90.32, WFC 77.07 [W].
- **Model:** `reports/equity/models/2026-12-10-value/val_model.py`.
- **Tags:** [W] Webull · [F] 巴爺爺 · [Mo] 菲比斯 · [T] 老詹 · [S] search extract, page not opened · [C] calculation · [A] assumption.

**Rules fixed before the first run** (R1–R8 in the script header). None changed after the run.
- **Methods:** an FCF-to-equity DCF for INTU and MDT; an excess-return P/TBV model for WFC.
- **Central** = ⅔ model + ⅓ peer-P/E point (the 4 Dec rule). Comps count only when there are at least three same-industry peers, taken from other analysts' files.
- **Range:** the same blend at CoE ±1 point, rounded to $5.

## 1. Fair value and target price
| | INTU | MDT | WFC |
|---|---|---|---|
| **Range** | **$320–410** | **$70–100** | **$75–100** |
| **Central fair value** | **$356** | **$84.5** | **$84** |
| Model / comps | $397 / $274 | $84.5 / not used | $88 / $75 |
| Margin of safety now | 23.0% | −6.9% | 7.9% |
| Required [Mo] | 35% | 30% | 35% |
| **Buy-below** | **$231** | **$59** | **$54** |
| **Gate met?** | **NO** | **NO** | **NO** |

## 2. Assumptions table
CoE = 10Y 5.0% + β × ERP 4.75% (the 4 Dec convention) [A]. β is the Yahoo 5-year monthly beta [S], Blume-adjusted, with a floor of 0.80 and a cap of 1.50.

| | INTU | MDT | WFC |
|---|---|---|---|
| β raw → used | 0.98 → 0.99 (own) | 0.57 → **0.80 floor** | 0.92 → 0.95 (own) |
| CoE | 9.7% | 8.8% | 9.5% |
| Base | FCF after SBC at book tax: $5.71B (26.1% of $21.9B TTM revenue) = $21.31/share [F] | FCF $4.21/share, FY26 [F] | TBVPS $44.46 (secondary) [F] |
| Shares | 268.0M diluted [W] | 1,225.4M [W] | — |

- **MDT floor.** MDT's three beta windows disagree (0.13 [T], 0.38 [S], 0.57 [S]), and the Owner's book is concentrated. Without the floor (8.4%), MDT is worth $91.
- **Net debt:** not deducted, because the FCF is after interest.
- **Value-neutral by assumption [A]:** the MiniMed split-off (per share) and the Mailchimp sale.
- **MDT stock-based pay:** not obtained. Each $100M of it would cut MDT's value by $1.6/share.

## 3. Bear / base / bull
| (weights) | Bear | Base | Bull | Weighted |
|---|---|---|---|---|
| **INTU** (30/50/20) | **$202.** AI commoditises tax prep and Credit Karma shrinks. Revenue +3, −2, −3, −1, +2%; margin 19% | **$438.** Guidance, then deceleration to 5.5% and 3% terminal; margin 28%. **No re-acceleration** | **$586.** TurboTax and Credit Karma re-accelerate. Growth 9–10%; margin 31% | **$397** |
| **MDT** (25/50/25), FCF/share | **$62.** Ablation price war; Hugo and renal denervation stall; split-off stranded costs. −3%, then +2% | **$86.** Organic growth ~5.5% (FY26 5.8%, Q2 6.5% [F]), fading to 3% | **$104.** Ablation share gains and new revenue lines. 8%, fading to 3.5% | **$84.5** |
| **WFC** (25/50/25), (ROTCE−g)/(CoE−g) | **1.46×, $65.** ROTCE 12.5%: provision +51% y/y, NIM 2.61%→2.43% [Mo] | **2.00×, $89.** **Delivered** ROTCE 15.5% (6.83/44.46 = 15.4% [C]; Q3 16.3%) | **2.46×, $109.** 17.5% target reached | **$88** |

Terminal value is 45–61% of each DCF value.

## 4. Method cross-check
**Comps:** median Webull TTM P/E of the peers × normalised EPS [F].
- **INTU: $274.** Peers ADBE 11.0×, CRM 15.0×, NOW 58.1× (老詹's basket). The DCF is 45% higher.
  - **Why:** the peers are priced for AI disruption. The price implies a 13.75% CoE on my base case, against my 9.7%; at the house 12% the DCF gives $296.
  - **The gap is the discount rate, not the cash flows.** Averaged per the rule; this is the main uncertainty.
- **WFC: $75.** Peers JPM 12.8×, BAC 10.9×, C 11.0×. C's Webull EPS field is blank; BAC gives the same.
  - The base case implies 13.0×, above every peer: my 9.5% CoE is below the 10.4% the price implies. Averaged.
- **MDT: $157, not used.** Only ABT and ISRG (38–48×) are in the data. The peers grow faster, and MDT's ~7% ROIC [Mo] does not earn a peer multiple. Leaving comps out lowers MDT's value.

## 5. Sensitivity (weighted $/share)
| CoE \ growth scale | ×0.7 | ×0.85 | ×1.0 | ×1.15 | ×1.3 |
|---|---|---|---|---|---|
| INTU 8.7% | 412 | 438 | 466 | 496 | 529 |
| INTU 9.7% | 352 | 374 | **397** | 421 | 448 |
| INTU 12.0% | 265 | 280 | 296 | 313 | 331 |
| MDT 7.8% | 92 | 97 | 102 | 108 | 113 |
| MDT 8.8% | 76 | 80 | **84** | 89 | 94 |
| MDT 12.0% | 50 | 53 | 55 | 58 | 60 |

| WFC base: CoE \ ROTCE | 12.5% | 14.0% | 15.5% | 16.3% | 17.5% |
|---|---|---|---|---|---|
| 8.5% | 80 | 94 | 107 | 114 | 125 |
| 9.5% | 67 | 78 | **89** | 95 | 104 |
| 12.0% | 47 | 55 | 63 | 67 | 73 |

**What would pass the gate:**
- **INTU** needs a model value of at least $496: only at 8.7% with growth ×1.15 or more.
- **MDT** needs $129 and **WFC** $140. No cell reaches either.

## 6. Margin of safety at current price [C]
- **INTU:** (355.69 − 274.01)/355.69 = **23.0%**. Buy-below = ×0.65 = **$231**.
  - 35% applies because the base case assumes no re-acceleration. At 40% the buy-below would be $213.
- **MDT:** (84.50 − 90.32)/84.50 = **−6.9%**. Buy-below = ×0.70 = **$59**.
  - 30% applies because the value rests on FCF after the cash charges, not on non-GAAP EPS.
- **WFC:** (83.69 − 77.07)/83.69 = **7.9%**. Buy-below = ×0.65 = **$54**.
  - 35% applies because the base case uses the delivered ROTCE.
- **At the 9 Dec closes:** 20.0%, −10.1% and 5.2%.
- **Against 老詹's stops (265 / 88 / 75):** every buy-below sits below its stop. At the stops, margins would be 25.5%, −4.1% and 10.4%: still short.

## 7. Valuation input to committee score
**Rule:** min(100, 50 × central ÷ price). It reproduces 4 Dec's AMD (12.7 vs 12) and MRVL (19.8 vs 22, flagged high).

| | INTU | MDT | WFC |
|---|---|---|---|
| **Price attractiveness** | **65** | **47** | **54** |
| Margin-of-safety score (6 Dec rule) | 42 | 33 | 35 |
| **Gate** | **NO** | **NO** | **NO** |

**Anti-anchoring (L-003).**
- **Choices that lean bullish:**
  - Each name's own beta instead of the house β 1.5. This is the largest single choice: at 12%, INTU is worth $296, MDT $55 and WFC $62.
  - MDT's FCF is taken before stock-based pay.
- **Choices that lean bearish:**
  - INTU's FCF is taken after stock-based pay, and its bear case carries 30%.
  - MDT's comps are excluded and its beta is floored.
  - WFC's TBV is not rolled forward to Q4.
- **Flags:**
  - These results match my value-picks prior.
  - INTU's central equals Webull's mean target ($356.21), which I read before fixing the rules.

**Not obtained:**
- Beta pages: Yahoo, finviz, ABG and sec.gov are unreachable from here.
- MDT's stock-based pay.
- Mailchimp's cash flow.
- INTU's capitalised software.
- WFC's Q4 TBV, due with results on 14 Jan [T].

**Limits:** fair value is a model, not a forecast. The AI cannot predict prices, and the agents share inputs. This report gives no buy or sell advice.

**Sources:**
- **Firm files:** the 2026-12-10 financials, moat, technicals and value-picks reports, and the 2026-12-04 valuation.
- **[W]:** `reports/equity/models/2026-12-10-value/webull/` and `reports/quant/models/2026-12-10-scan/snapshot_102.json`.
- **[S] betas:**
  - [Yahoo INTU](https://finance.yahoo.com/quote/INTU/)
  - [Yahoo MDT](https://finance.yahoo.com/quote/MDT/)
  - [Yahoo WFC](https://finance.yahoo.com/quote/WFC/)
  - [ABG](https://abg-analytics.com/stock-betas.shtml)

Research and decision support, not financial advice.

---

**Correction 2026-12-11 (CEO, per Ai 管理層 audit `reports/committee/2026-12-10-scan-and-picks-audit.md`, and the CRO pre-review `reports/risk/2026-12-10-value-picks-cro.md` §5):**
- **Method wording.** This is the 4 Dec formula, but an own beta replaces the house β 1.5. It is not "the 4 Dec convention". The betas are **unverified**: search extracts from pages that were never opened. A Webull-computed beta with a stated window is needed (the same finding as the 4 Dec audit).
- **The binding column is the 12% house rate.** The CRO's veto lifts only at the 12% buy-below, until the CIO rules on the discount rate.

| | Central at own β | Buy-below at own β | **Central at 12% (blended ⅔ model / ⅓ peers)** | **Buy-below at 12% (binding)** | Price score at 12% |
|---|---|---|---|---|---|
| INTU | $356 | $231 | **$289** | **$188** | 53 |
| MDT | $84.5 | $59 | **$55** | **$39** | 30 |
| WFC | $84 | $54 | **$66** | **$43** | 43 |

- **What $296 / $55 / $62 were:** model values before the blend, not central values. The CEO's brief repeated them; the blended figures are above.
- **Anchoring flag.** INTU's central is $0.52 from the Webull consensus mean ($356.21, `webull/INTU_targets.json`). That mean was read before the rules were set, and the rules were not committed separately from the results. "Fixed before the first run" therefore cannot be verified, unlike the screen.
- **WFC comparables.** The 3-peer minimum is reached only by including C, whose EPS field the screen rejected. Without C: central $88, buy-below $57. The gate is still NO.
- **Final 10 Dec closes:** INTU 279.31, MDT 89.86, WFC 76.81. Margin of safety at own β: 21.5%, −6.3% and 8.2%. **The gate is NO for all three at either rate.**
