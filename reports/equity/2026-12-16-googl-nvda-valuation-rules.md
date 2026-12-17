# GOOGL and NVDA: Valuation rules (phase 1 of 2)
**𢦀鳩仔 · 2026-12-16.** Written before I opened any GOOGL or NVDA financials or price.
- **Disclosure:** `betas.json`, which I was cleared to read, also lists each name's 15 Dec close, so I have seen those two numbers. I opened no financials, P/E, target or rating; `webull/` was listed by name only.
- **Read:** the META rules and re-issue (method only); the rules-review options paper, erratum, and CRO ruling with addendum and confirmation; the CRO rounding ruling (`e318ddf`); the limits file; the philosophy.
- Binding on phase 2; any departure is logged with its effect. Every parameter is an assumption [A]. No value is computed here.

## Shared rules

**S1 Method [A].** 10-year FCFF DCF on mid-cycle economics. FCFF = EBIT after SBC × (1 − tax) + D&A − capex − ΔWC. SBC is a cost; no buyback credit. Tax ≥ 15%. Webull diluted shares. Claims: debt; leases signed but not commenced at PV (6%, 15 years, starting in year 2); residual-value guarantees and off-balance-sheet financing at face; legal accruals plus The dictator's filed estimate. A remedy that changes economics enters the bear's growth or margin, not the claims as well.

**S2 Capex, as META R2 [A].** Maintenance = gross PP&E ÷ stated useful life; the rest is growth; both deducted in full. D&A rolls forward by capex vintage, so margins absorb the catch-up; the bear shortens server lives by one year. If stated lives are not obtained, one blended life is fitted to reported D&A and the next two fits are shown (now a rule, not a departure). Terminal: capex ≥ D&A; reinvestment = g ÷ RONIC × NOPAT; the terminal year is never a peak or trough year.

**S3 Non-operating items [A].** Gains or losses on equity securities (mark-ups on private or newly listed holdings) are excluded from EBIT, EPS and FCFF. Cash and marketable securities count at balance-sheet value. Any other holding is added only at a marked value the data shows, dated; never at a press or funding-round valuation. Unfunded commitments to invest are listed, not valued.

**S4 Central [A]** = ⅔ weighted DCF + ⅓ peer P/E leg. P/E leg = median Webull TTM P/E of valid peers × the name's normalised EPS after SBC, excluding S3 items. A peer with EPS ≤ 0 is invalid; fewer than 3 valid peers drops the leg. Not obtained is not invalid: phase 2 waits, or logs the drop as a departure. If the legs differ by more than 1.5×, the cross-check explains why before the formula applies; the weights do not change.

**S5 Option A, binding.**
- **Rate:** 12.0% house rate. Range = the central at 11% and 13%, rounded to $5 [A].
- **Margin:** **no written mapping** from moat class to 25–60% (Part 1 `5d00fff`; CRO addendum ¶1; 菲比斯 withdrew the schedule on 13 Dec). m = 25% floor, raised to 菲比斯's filed figure for the name if higher. Shown at 25%, that figure, and 60%.
- **Buy-below** = central at 12% × (1 − m), rounded **down** to the whole dollar (CRO, 13 Dec). Gate YES only if the last daily close ≤ buy-below.

**S6 Option B: pending the Owner's ruling; not binding.**
- **Required return** = 10-year US yield + Blume 2-year β × 4.75% (**4.75% is an unsourced convention**, flagged).
- **β** (`betas.json`, 108 weekly returns to 15 Dec): GOOGL 1.165, NVDA 1.698.
- **Margin:** 20 / 30 / 40% for 菲比斯's wide / narrow / none-or-eroding label.
- **The 10-year yield is not available here** (home.treasury.gov and fred.stlouisfed.org are blocked), so B's rate is not computed.
- **Reported, per name, and nothing else:** the break-even 10-year yield y* at which B's buy-below equals the last close. Same model, only the rate changed; y* = r* − β × 4.75%; "below 0%" if negative; all three margins if no label is filed.
- No 10-year figure from search extracts, ever.

**S7 Scenarios [A].** Weights 25 / 50 / 25. Terminal g / RONIC: bear 2.5% / rate (NVDA 2.0%), base 3.0% / 15%, bull 3.5% / 20%. A negative bear is kept, with no $0 floor.

**S8 Score** = min(100, 50 × central at 12% ÷ last close).

**S9 Anti-anchoring.**
- `*_targets.json` and `*_rating.json` stay unopened. The lines of `datapack.md` read in phase 2 are recorded.
- I hold no sourced consensus for either name. My training memory holds their rough history; it is not an input.
- A central within 5% of any consensus figure I come across, or of the 15 Dec close I have seen, is flagged.

## GOOGL

**G1 Segments [A].** Separate revenue paths for Search & other (Network and subscriptions, platforms and devices ride with it), YouTube ads, Cloud and Other Bets. Margins for Google Services and Cloud separately; Alphabet-level costs as their own line. A line the data does not split runs consolidated, and is logged.

**G2 Scenarios (every cell [A])**
| | Bear | Base | Bull |
|---|---|---|---|
| Search & other | Half of base, −5% in year 2 (AI answers, remedies), then 2.5% | TTM growth fading to 3.0% | TTM for 2 years, fading to 3.5% |
| YouTube, Cloud | Half of base, then 2.5% | TTM fading to 3.0% | TTM for 2 years (Cloud 3), fading to 3.5% |
| Services, Cloud margins | TTM − catch-up − 3 pts | TTM − catch-up | TTM − half the catch-up |
| Other Bets loss | Grows with revenue | Flat to year 5, halved by year 10 | Zero by year 10 |
| Capex reaches mid-cycle | Year 7 | Year 5 | Year 3 |

Mid-cycle capex ÷ revenue = FY2025's ratio, the last full year at AI scale, as for META [A].

**G3 Holdings.** Non-marketable securities at carrying value, if shown (S3). Other Bets enter only through their cash flows. Per share: Classes A, B and C combined.

**G4 Peers: META, MSFT, AMZN** [A]: capex-heavy, like GOOGL. The META lesson: a low-capex median peer flatters the leg. Reserve: ORCL. EPS: TTM after SBC, excluding S3 items and one-off legal charges.

**G5 Sensitivity [A].** Rate 10–14% × growth scale ×0.7–1.3; rate × capex intensity ×0.8–1.2.

## NVDA

**N1 Mid-cycle, fixed now [A].**
- **Span:** every fiscal year in the Webull annual data. It must include a year of flat or falling revenue; otherwise NVDA is NOT COMPUTABLE on mid-cycle terms. No invented band.
- **Mid-cycle gross margin and opex ratio** (R&D + SG&A, including SBC, ÷ revenue) = the midpoint of the span's best and worst years, one-offs removed. Not the average, which a boom-heavy span would tilt.
- **Capex and net working capital ÷ revenue** = span averages. ΔWC is modelled, not zero.

**N2 Scenarios (every cell [A])**
| | Bear | Base | Bull |
|---|---|---|---|
| Revenue | Flat in year 1; −30% and −10% in years 2–3 (down-cycle); then half of base (share loss to custom silicon), floor 2.0% | Half of TTM growth in year 1; −15% in year 3; then 10% fading to 3.0% | TTM growth, then half of it; no down-year; 15% from year 3, fading to 3.5% |
| Margins | Span worst in years 2–3, then halfway back to mid-cycle | TTM fading to mid-cycle by year 3 | Halfway between TTM and mid-cycle by year 5 |
| Working capital | None released in down-years | Span average | Span average |

**N3 Peers: AMD, AVGO, MRVL** [A]: the GPU rival and two custom-silicon designers. Reserve: QCOM.
- **EPS:** the base case's average over years 1–5, after SBC, excluding S3 items. Not TTM, which may be a peak.
- Peers' TTM P/Es sit at their own points in the cycle; this is flagged, not adjusted.

**N4 Customer investments.** Investments in, or commitments to, customers and partners are listed (S3); revenue from those customers is named as a bear-case risk.

**N5 Sensitivity [A].** Rate 10–14% × mid-cycle EBIT margin ×0.8–1.2; rate × growth scale ×0.7–1.3.

*Limits: rules, not values. The AI cannot predict prices; the scenario paths are judgements. Research and decision support, not financial advice.*

## Amendment, 17 Dec (Owner chose B)
*Appended before I opened any GOOGL or NVDA financials, price file, P/E, target or rating. Basis: the Owner's ruling of 16–17 Dec (B, with 菲比斯's two conditions) and "Not now" on a 10-year source, as relayed by the CEO. The text above is unchanged; this section governs where they conflict.*

**B1 Rate.** r = 10-year US yield + Blume 2-year weekly β × 4.75% (**4.75% is an unsourced convention**, flagged). β (`betas.json`, 108 weeks to 15 Dec): GOOGL 1.165, NVDA 1.698.

**B2 Margin.** From 菲比斯's moat class: 20% wide, 30% narrow, 40% none or eroding. 菲比斯's add-ons can only raise it. "Eroding" follows 菲比斯's written test; Ai 管理層 checks each label. If no class is filed, all three margins are shown.

**B3 Output per name, nothing more**
- **Central by rate:** r = 8–15% in 1-point steps, each row labelled with its implied yield (r − β × 4.75%), plus the break-even row.
- **Break-even yield y\***, at which central × (1 − margin) = last daily close. If y\* ≤ 0, the report says "B cannot pass at any positive yield."
- **No buy price or trigger** until B's first reset is filed. The CRO's veto holds at any price until then (`reports/risk/2026-12-12-valuation-rules-review-cro.md` :58; VR-2, :36).
- **No 10-year figure,** whether from search extracts or Webull's stale feed (last trade April 2024).

**B4 Changes**
| Rule | Was | Now |
|---|---|---|
| S5 | 12% binding; range; buy-below; gate | **Withdrawn.** 12% is only an unlabelled grid row, with no buy-below |
| S6 | Not binding | Binding, as B1–B3 |
| S7 | Bear RONIC = rate | = the row's rate |
| S8 | Score from the central at 12% | **Dropped.** At y\*, central = close ÷ (1 − margin) by construction, so the score would be 50 ÷ (1 − margin) for every stock: it would measure moat class, not price. The committee gets y\*; I invent no score mapping |
| S9 | Flag a central within 5% of a consensus figure or the close | No single central exists. Instead: the rate at which the central equals the close or any consensus figure seen (information) |
| G5, N5 | Rate axis 10–14%, centred on 12% | 8–15%, no centre |
| Deliverable | Range and target price | Value by rate; no target until a yield exists |

Unchanged: S1–S4, S7 weights and terminal growth, G1–G4, N1–N4.

*Limit: without a 10-year yield, B can say only what yield would justify the price, not whether the price is cheap.*
