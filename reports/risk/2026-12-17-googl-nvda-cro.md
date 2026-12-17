# CRO pre-review: GOOGL and NVDA, one share each at Webull (2026-12-17)

**John, CRO.** Pre-review, not approval.
- **Proposal:** one share each from Webull settled cash, US$660.40 (`reports/portfolio/2026-12-16-webull-readonly-log.md`).
- **Prices:** GOOGL US$264.73, NVDA US$121.65 (16 Dec intraday snapshot, `reports/equity/models/2026-12-16-googl-nvda/datapack.md`).
- **Stops (老詹):** weekly close below 249.00 / 108.00.
- **Book:** LNW US$6,460, QQQ 71.8% (Owner estimates). [D] = mine.

## 1. Verdict: **VETOED**, both names, any size, any account

**Binding ground: no buy price exists.** The Owner chose B on 16 Dec, and there is no 10-year source (`memory/decisions/2026-12-17-valuation-option-b.md`). My 13 Dec confirmation (`reports/risk/2026-12-12-valuation-rules-review-cro.md` :58), in full:

> Confirmed, one correction. The interim's 10 Dec terms (§5) ended it on the CIO's written ruling; my 12 Dec restatement (L3) moved that to the Owner's ruling, which governs; the CIO's paper does not end it. If the Owner picks B or D before the data exists, the interim and every 12% trigger lapse as buy triggers; my veto stands at any price until the first reset is committed, then VR-2. No 12% fallback.

- **Not dependent on 𢦀鳩仔's valuation,** still being written: with no 10-year rate, B gives no buy price. The CEO adds the pointer.
- **Each also sufficient:** the A-8 band; VaR; E-2 (to the 18 Dec close); no committee or decision record.
- Fractional shares and options are not routes around the veto.

## 2. Limit-by-limit (one share each)

| Limit | Post-trade [D] | Result |
|---|---|---|
| Single name 10% (look-through) | Alphabet ≤ 4.28% + 4.10% = ≤ 8.38%; NVDA 3.69% + 1.88% = 5.58% | PASS |
| Risk per trade 1% (US$64.60) | worst-week tail from stop: GOOGL US$47.12, NVDA US$38.40 | PASS each |
| A-8 Tier A/B tails ≤ 1% | together 1.32% | **FAIL** |
| A-8 cluster ≤ 20% | 77.8% at default; 27.2% on the top-10 floor | **FAIL** |
| Cluster 40% · sector 35% | 100% defaults (addendum 17 Dec §C) | **FAIL** |
| VaR 3% (governing model) | 3.20% / 3.30% (Mo Peter §5) | **FAIL** |
| Cash floor · L-1 | 22.2%; US$386.38 ≤ US$660.40 | PASS |
| Stop · committee · record | uncommitted · none · none | PENDING · FAIL · FAIL |

- **Tails:** stop less 老詹's worst week (−12.61%, −22.92%): 217.60, 83.25.
- **Alphabet:** 8.98% at the third-party 6.8% weight (`reports/news/2026-12-16-googl-nvda-regulatory.md` [31]): still a pass.

## 3. Concentration

- **Both are already held through QQQ:** NVDA ≈ US$239, Alphabet ≤ US$277 (Tim Cook, `reports/technical/2026-12-16-googl-nvda-structure.md`).
- **One share each** roughly doubles Alphabet and adds about 51% to NVDA [D].
- **NVDA's correlation with QQQ is 0.90,** with 20-day vol at 136.7% (Mo Peter, `reports/risk/2026-12-16-owner-book-var.md`). Same factor as the book: concentration in disguise.

## 4. NVDA enforcement risk

The dictator's figures are search extracts; the 10-Q was not opened.
- **Late 10-Q (9 Dec):**
  - SEC, DOJ, Commerce and state probes;
  - a grand-jury subpoena;
  - disclosure controls **not effective**;
  - export fines "reasonably possible", possibly material, not estimable.
- **Binaries:** NDAA chip curbs by 3 Jan; truce ends 10 Jan.
- **A fine is a gap risk.** The tail formula sizes for it whatever the cause (17 Nov §2.3).
- **Ineffective controls weaken every reported figure** a valuation would use; sizing cannot fix that.
- **Gaps:** 6 of 20 sessions opened ≥ 6.5% off the prior close (Tim Cook); the stop is 0.53 weekly ATR away (老詹).

## 5. Risk scores (17 Nov method)

Instrument / stop / valuation / event / correlation / measurability:
- **GOOGL 49:** 85 / 40 / 30 / 40 / 15 / 40.
- **NVDA 38:** 75 / 25 / 30 / 15 / 10 / 20. Below 40, so NVDA also fails on survivability.
- Valuation held at 30 [A] pending 𢦀鳩仔. Above 40 is not approval.

## 6. What would make either reviewable

All of:
1. **A buy price:**
   - a primary 10-year source;
   - B's first reset committed (VR-2), passing Ai 管理層;
   - a daily close at or below the buy-below.
2. **Cluster room:**
   - QQQ's AI weight plus the name ≤ 20% of LNW, on holdings dated after the 21 Dec reconstitution or after a trim;
   - Tier A/B tails ≤ 1% together.
3. **VaR ≤ 3%** post-trade, on the governing model.
4. **Timing:**
   - outside E-2;
   - outside E-3 (Q4: GOOGL early Feb, NVDA late Feb; dates from IR);
   - E-4 applies;
   - limit orders only.
5. **Process:**
   - committee approval and a decision record;
   - the Owner's written stop commitment;
   - L-1 to L-5 (addendum §F).
6. **NVDA only:**
   - the 10-Q read on sec.gov;
   - no charges or Wells notice;
   - my re-score ≥ 40 after 3 and 10 Jan.
7. **Before any ticket:** Mo Peter and Mario on the post-trade book.

*Arithmetic on past prices and Owner estimates, not a forecast. Not financial advice. No agent places orders.*

*CEO pointer, 17 Dec, after filing:* 𢦀鳩仔's valuation is `reports/equity/2026-12-16-googl-nvda-valuation.md` (model `reports/equity/models/2026-12-16-googl-nvda/val_model.py`; re-run by the CEO, output identical). Break-even 10-year yield under B: GOOGL 0.42% (40% margin), NVDA 0.09% (45%). As the ruling says, the veto does not depend on these figures; the valuation component of both risk scores stays at its placeholder until the CRO chooses to re-score.
