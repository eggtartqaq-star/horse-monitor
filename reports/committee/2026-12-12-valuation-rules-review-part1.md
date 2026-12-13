# Valuation-rules review: Part 1 (Q1 to Q3)

*𢦀鳩仔 (Valuation), 12 Dec 2026. Per the pre-registration (`089ff3c`); Part 2 not opened. Script: `reports/committee/models/2026-12-12-rules-review/part1.py` (local Webull bars; method fixed in its header). The CRO's 12% interim still binds.*

## Answers
- **Q1: NOT COMPUTABLE.** No reading of SPY's implied return, so no pass, fail or "mixed".
- **Q2: 12% is not shown to be a cost of capital.** On the fixed 2-year measure only META is computable, and its test turns on an rf that could not be fetched. On either reading admitting the 62-week windows, no rf puts every rate within ±1 point: **hurdle rate**.
- **Q3: fails both tests.** 25–60% traces to no governing file or Owner ruling, and as applied it does not widen as the moat erodes.

## Q1: SPY implied return
Both readings need S&P DJI or SSGA data at the 10 Dec close plus the 10y yield and breakeven. spglobal.com, ssga.com, home.treasury.gov and fred.stlouisfed.org were all refused by this session's network on 12 Dec; nothing on disk qualifies. (i), (ii) and the rf + 4.75% comparison: **NOT COMPUTABLE**. Formulas and the EPS basis (trailing four quarters, actual; fixed before any fetch) are in the script.

## Q2: betas and CAPM rates
Weekly returns against SPY; Blume 0.67β + 0.33; floor 0.80; rate = rf + β × 4.75 (ERP: **unsourced convention**, held fixed). **rf: NOT COMPUTABLE** (Treasury and FRED unreachable), so each rate is an expression.

| | Weeks | Raw β (s.e.) | Final β | Rate | Within 11–13% iff rf in | Fixed measure |
|---|---|---|---|---|---|---|
| META | 104 (13 Dec 24 to 10 Dec 26) | 1.60 (0.19) | 1.40 | rf + 6.66 | 4.34–6.34% | **Yes** |
| AMD | 62 | 2.10 (0.54) | 1.73 | rf + 8.23 | 2.77–4.77% | No |
| MRVL | 62 (to 3 Dec) | 2.52 (0.54) | 2.02 | rf + 9.59 | 1.41–3.41% | No |
| AVGO | 62 | 2.24 (0.29) | 1.83 | rf + 8.70 | 2.30–4.30% | No |
| INTU | 62 | 0.77 (0.43) | 0.84 | rf + 4.01 | 6.99–8.99% | No |
| MDT | 62 | −0.19 (0.20) | 0.80 floor | rf + 3.80 | 7.20–9.20% | No |
| WFC | 62 | 0.70 (0.21) | 0.80 floor | rf + 3.80 | 7.20–9.20% | No |

The ±1 test by reading:
- **S, fixed measure (104 weekly returns):** META only; within ±1 iff rf is 4.34–6.34%. **NOT COMPUTABLE**; one name can refute "every" but not establish it. *Context, not an input:* the superseded, search-sourced 8–10 Dec readings on disk (4.91–5.01%, `reports/macro/2026-12-11-macro-update-meta.md` L21) lie inside that band.
- **P, prereg text (52-week floor; INTU, MDT, WFC excluded per its Data limits):** spread 2.92 points > 2, so no rf works: **hurdle rate.**
- **F, 52-week floor, all bars on disk:** spread 5.79 points: **hurdle rate.**

62-week betas are noisy (s.e. 0.20–0.54; R² 0.02–0.51).

## Q3: margin-of-safety schedule (CRO's duplication ruling filed separately)
**Source test: FAILS.** Governing files require a margin of safety (`knowledge/investment-philosophy.md` L13–15), moat-adjusted (`templates/committee-scorecard.md` L35, L56), wider "when 菲比斯 rates the moat narrow or eroding" (`.claude/agents/valuation-analyst.md` L27–28). None sets a number. 25–60% appears only as 菲比斯's contested assumption in `memory/decisions/2026-07-28-five-name-review-no-action.md` L28, awaiting the Owner (L44), still contested on 11 Dec (`reports/equity/2026-12-11-meta-moat.md` L108). No Owner ruling is on disk.

**Widening test: FAILS as applied.** With no written rating-to-percentage mapping, I tested 菲比斯's 15 recorded calls at base values (conditional add-ons excluded; cited in the script's `Q3_CALLS`):
- *Width:* wide 20–30%, narrow 30–60%, none 60%. Rising broadly; ties at 30% and 60%; one inversion (BE narrow 60% > INTC narrow/none 50%).
- *Trajectory (the governing rule):* in 7 same-width pairs the eroding name got the *smaller* margin. MSFT and AAPL (wide, narrowing, 20%) sit below KLAC (wide, widening, 25–30%) and META (30%); INTU (narrow, eroding, 35%) below MU (40–50%) and BE (60%), both widening.
- MSFT and AAPL at 20% are below the schedule's own 25% floor.

Mechanically, unranked: B widens by width and puts any eroding moat at 40%; D reuses A's schedule; C's margin is a rate spread, not a price discount. None traces to a governing file until the Owner rules.

## NOT COMPUTABLE
- Q1 (i) and (ii).
- rf, hence every CAPM rate and the fixed-measure ±1 test.
- 2-year betas for AMD, MRVL, AVGO, INTU, MDT, WFC (62 weeks on disk).

To close: allow home.treasury.gov or fred.stlouisfed.org, and spglobal.com or ssga.com; re-run at 10 Dec prices.

## Deviations and ambiguities (for Ai 管理層)
1. "2 years" conflicts with "under 52 weeks is NOT COMPUTABLE". 2 years is taken as the fixed measure (as in the CEO's brief); 52-week readings are shown separately.
2. The Data limits err on a fact: Webull bars for INTU, MDT, WFC are on disk (scan commit `a81e74f`, 300 daily). P follows the line; F does not.
3. The review date is a Saturday; the rf in force would be the 11 Dec close.
4. "S&P DJI or SSGA only" cannot supply rate inputs; read as covering equity inputs. Moot here.
5. META's measured β 1.40 differs from the search-extracted 1.32 (`memory/decisions/2026-12-11-meta-no-action.md` L231).
6. After the first run, the Q3 trajectory test was narrowed to the governing rule (eroding vs not) and MRVL entered at base 35%. Verdict unchanged.
7. One file per name by a fixed rule; no stitching.

*Limits: betas are backward-looking estimates and predict nothing. Tom's re-run is an agent review, not independent. Research only; the CIO ranks, the Owner decides.*

---

**Note 2026-12-13 (CEO, per Ai 管理層 audit `reports/committee/2026-12-13-valuation-rules-review-audit.md`, correction 2):** after the erratum `58d363c`, the accurate wording for Q2 is "12% is **not shown to be a cost of capital**". The "hurdle rate" label comes only from the pre-registration's default clause (L16), not from a measurement.
