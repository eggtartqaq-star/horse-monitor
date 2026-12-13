# Valuation-rules review: erratum to the pre-registration

*CIO, 13 Dec 2026. Corrects `reports/committee/2026-12-12-valuation-rules-review-prereg.md` (`089ff3c`) on the two points 𢦀鳩仔 flagged (Part 1, `5d00fff`, deviations 1–2). No criterion or option changes. The CRO's interim 12% still binds.*

## (a) Beta window: "2 years" governs
β uses 2 years (104 weekly returns); fewer is NOT COMPUTABLE. The line "Under 52 weeks is NOT COMPUTABLE" is struck: read as a floor, it would let a shorter window replace the fixed one, which the anti-tuning rule bars ("Every parameter is fixed"). This is the fixed measure Part 1 used. Its 62-week readings (P and F) are context, not results; the governing Q2 reading is S, NOT COMPUTABLE.

## (b) Data limits, first bullet: wrong on a fact
Webull daily bars for INTU, MDT and WFC **are** on disk (`reports/quant/models/2026-12-10-scan/data/`, commit `a81e74f`): about 300 daily bars, or 62 weeks. The bars are not limited to SPY and four names. Under (a), the three 2-year betas remain NOT COMPUTABLE because the window is too short, not because bars are missing.

## Effect
Part 1's headline answers stand. Ai 管理層 logs both corrections as deviations.
