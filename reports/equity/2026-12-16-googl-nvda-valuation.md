# GOOGL and NVDA: Valuation (option B)
**𢦀鳩仔 (Dept 2) · 2026-12-17 · phase 2 of 2.**
- **Rules:** `2026-12-16-googl-nvda-valuation-rules.md` (`ef780b0`), amended under B (`14d8e79`).
- **Model:** `models/2026-12-16-googl-nvda/val_model.py`; output `val_model_run.txt`.
- **Prices [W]:** 15 Dec closes, GOOGL $262.57 and NVDA $119.22.
- **Tags:** [W] Webull · [F] 巴爺爺 · [Mo] 菲比斯 · [N] 修大哥 · [R] The dictator · [I] Elon Musk; untagged inputs are [A].

## Top block
| | GOOGL | NVDA |
|---|---|---|
| Margin of safety required [Mo] | 40% (wide, eroding) | **45%** (add-on triggered) |
| **Break-even 10-year yield** | **0.42%** (0.20% at 45%) | **0.09%** (0.54% at 40%) |
| Rate at which value = close | 7.65% | 12.30% |

- B passes a name only if the 10-year yield is at or below its break-even.
- **No buy price exists until B's first reset is filed. The CRO's veto holds at any price until then** (`reports/risk/2026-12-12-valuation-rules-review-cro.md` :58; VR-2, :36).
- No 10-year figure is used.
- **Committee input:** the break-even yield itself. The score is dropped (amendment B4).

## 1. Value by rate (no target price until a yield exists)
- Weighted 25/50/25, DCF only (departure 1).
- Yield = rate − Blume β (GOOGL 1.165, NVDA 1.698 [W]) × 4.75%. **4.75% is an unsourced convention.**
- MoS = 1 − close ÷ value.

| Rate | GOOGL yield | Value | MoS | NVDA yield | Value | MoS |
|---|---|---|---|---|---|---|
| 8% | 2.47% | $242 | −9% | −0.07% (not reachable) | $224 | 47% |
| 9% | 3.47% | $197 | −33% | 0.93% | $185 | 36% |
| 10% | 4.47% | $165 | −59% | 1.93% | $159 | 25% |
| 11% | 5.47% | $142 | −85% | 2.93% | $139 | 14% |
| 12% | 6.47% | $124 | −111% | 3.93% | $123 | 3% |
| 13% | 7.47% | $110 | −138% | 4.93% | $111 | −8% |
| 14% | 8.47% | $99 | −165% | 5.93% | $101 | −18% |
| 15% | 9.47% | $90 | −193% | 6.93% | $92 | −29% |

**Margin of safety at the current price:**
- **GOOGL:** negative at every rate on the grid.
- **NVDA:** reaches 45% only at a rate of 8.15% or below, which needs a 10-year yield of 0.09% or less.

## 2. Bear / base / bull at the break-even required return
| | GOOGL (5.95%) | NVDA (8.15%) |
|---|---|---|
| Bear (25%) | $103 | $41 |
| Base (50%) | $437 | $163 |
| Bull (25%) | $774 | $501 |

- **GOOGL** (G2):
  - Growth starts from TTM 22.2%; capex goes from 40.3% of revenue to 22.7% by year 7 / 5 / 3.
  - As D&A catches up, the base EBIT margin falls from 33.2% to 22.2%.
- **NVDA** (N1–N2):
  - **Span:** FY22–FY26 (FY23: +0.2%).
  - **Mid-cycle EBIT margin: 42.5%**, against 66.1% TTM. Gross margin is 66.0% (midpoint of FY25 and FY23); opex is 23.5% (midpoint of FY26 and FY23).
  - **Base growth:** 46.7%, 23.3%, −15%, then 10% fading to 3%.
  - **Bear:** 0%, −30%, −10%, then half of base (down-cycle and custom-silicon share loss).
  - **Bull:** 93.3%, 46.7%, then 15% fading to 3.5%.

## 3. Assumptions
| Input | GOOGL | NVDA |
|---|---|---|
| Revenue / EBIT margin after SBC, TTM | $471.1B / 33.2% [W][F] | $361.8B / 66.1% (Q3 corrected) [W][F] |
| Tax | 16.8% [F] | 16.5% [F] |
| D&A by vintage (fitted) | 6.5 years, 4-quarter lag; RMSE 2.4% | 4.0 years; RMSE 12.1% (immaterial) |
| Mid-cycle capex; working capital | 22.7% of revenue; ΔWC = 0 | 3.5%; ΔWC = 16.5% of the change in revenue |
| Other Bets loss | $8.16B (Q3 × 4) [I] | — |
| Net cash | $135.3B [F] | $21.1B [F] |
| Holdings: carrying value − 21% tax on TTM gains | $108.0B [W][F] | $63.7B [W][F] |
| Preferred, at face | −$18.0B [W] | — |
| Diluted shares | 12,368M [W] | 24,186M [W] |
| Terminal g / RONIC | 2.5% / rate · 3.0% / 15% · 3.5% / 20% | the same, but bear 2.0% |

## 4. Method cross-check
- **The P/E leg was not obtained.** It would raise the break-even only if the peers' median P/E exceeded **39.2×** for GOOGL (EPS $11.16) or **22.1×** for NVDA (base EPS averaged over years 1–5, $9.79). The market pays 24.0× GOOGL's operating EPS and 14.4× NVDA's EPS excluding gains [F].
- **GOOGL is valued below its price for the same reason as META.** TTM capex is 34% of revenue (40% in Q3), against 5.9% for D&A, and FCF after SBC is −$10.7B [F]. Terminal value is 85% of enterprise value.
- **NVDA:** most of the gap is the opex midpoint, which implies about $85B of opex on today's revenue. At the TTM opex ratio the break-even would be 1.09% (information only).

## 5. Sensitivity ($/share)
| Rate | GOOGL growth ×0.7 / ×1.3 | GOOGL capex ×0.8 / ×1.2 | NVDA margin ×0.8 / ×1.2 | NVDA growth ×0.7 / ×1.3 |
|---|---|---|---|---|
| 8% | 176 / 331 | 287 / 196 | 197 / 250 | 165 / 301 |
| 10% | 124 / 222 | 200 / 131 | 140 / 177 | 120 / 210 |
| 12% | 95 / 164 | 153 / 96 | 109 / 137 | 94 / 161 |
| 15% | 71 / 115 | 112 / 67 | 82 / 103 | 72 / 119 |

At GOOGL capex ×0.8, mid-cycle capex is 18.2%, so 菲比斯's 45% applies.

## 6. Departures, conflicts, add-ons
**Departures from the rules**
1. **S4: P/E leg dropped.** Peer P/Es were not obtained (no Webull access here); the effect is bounded in §4.
2. **G1: GOOGL run consolidated** (no segment split in Webull); leans bearish.
3. **S1: lease and guarantee claims not obtained** [F]. Each $10B undiscounted costs $0.49 a share (GOOGL) or $0.41 (NVDA): under 0.01 points of break-even.
4. **N1: NVDA working capital** uses the FY23–26 cash-flow ratio (no annual balance sheets).
5. **NVDA's $44.2B of unverified short-term items are excluded** [F]. Including them would add 0.04 points.

Gap-fills G-a to G-j (script header) were fixed before the first run; one later code fix touched only §4's information line.

**Conflicts**
- **Alphabet's equity raise:** I used 巴爺爺's figures: $49.6B net, already in the 30 Sep cash, plus $40B of ATM capacity (not counted); not $80bn [N] or $84.75bn [I]. Share count: Webull's.
- **SpaceX and Anthropic** enter only through Webull's unitemised 30 Sep investments ($135.2B). No SPCX price or Anthropic IPO mark is added.
- **Disclosure:** this firm's agents are Anthropic models, and Anthropic is reported to be an Alphabet investee. Without the holdings, GOOGL loses $8.73 a share and its break-even is 0.36%.
- **NVDA's CEO** resigned on 11 Nov and was reinstated on 23 Nov [N][R] (菲比斯 mentions only the resignation). Not a model input.
- **NVDA probes and controls: no haircut.**
  - The rules count only accruals and The dictator's estimate. The 10-Q says fines cannot be estimated [R], so a haircut would be an invented number.
  - Each $10B of fines costs $0.41 a share; the control weakness also taints the 10-Q inputs.

**Add-ons**
- **GOOGL: none.** Gains are excluded from earnings, and the lowest capex in years 1–5 is 22.7%.
- **NVDA: 45%.** The bull case keeps gross margin at 72.2% in year 3, three-quarters of which falls in FY2030. On a base-only reading the margin would be 40%.

**Biases**
- **Leans bearish:** NVDA opex midpoint; GOOGL consolidated; holdings tax; $44.2B excluded.
- **Leans bullish:** leases not deducted; GOOGL ΔWC zero (TTM absorbed $25.8B [W]); no probe haircut; NVDA's $390B of commitments not counted [N].

## 7. Anti-anchoring and limits
- **Files:** `*_targets.json` and `*_rating.json` were not opened. I read `datapack.md` lines 1–14 and 16–45.
- **Consensus:** none seen; one broker target in 修大哥's report was not used.
- **NVDA coincidence:** NVDA's value equals its close at 12.30%, near the withdrawn 12% rate. No parameter changed after the first run.
- **Limits:** model values, not forecasts; the AI cannot predict prices. The agents share one data pack; sec.gov was blocked. The D&A fits tested move the break-evens by 0.03 points or less.

Research and decision support, not financial advice.

*CEO corrections, 17 Dec, from Ai 管理層's audit (`reports/committee/2026-12-17-googl-nvda-audit.md`, PASS WITH CORRECTIONS):*
- *F5 (:98–99) [A]: listed SpaceX shares may sit in Alphabet's $265.1B of cash and marketable securities rather than the $135.2B used; if so, the "holdings excluded" test (−$8.73) understates how much the value rests on stakes. 巴爺爺 splits the $265.1B once sec.gov resolves.*
- *F7 (:111): departure 6, not logged before: GOOGL's working-capital change set to zero, and GOOGL legal accruals not modelled. Each can only lower the break-even.*
- *F8 (:90): NVDA per-share claims: leases at present value $0.49 / $0.25; guarantees at face $0.81 / $0.41.*
- *F15: B3's break-even row is in the top block (0.42% / 0.09%). The audit's second request, the rate at which GOOGL's central equals an analyst target, is declined: amendment B4 replaced the consensus flag with the rate at which value equals the close (7.65% / 12.30%), and rule R9 keeps targets out of the valuation.*
- *Owner-page rule (audit): NVDA's 0.09% is shown with its 1.09% at the TTM opex ratio (information only); no 10-year search extract is ever placed beside a break-even.*
