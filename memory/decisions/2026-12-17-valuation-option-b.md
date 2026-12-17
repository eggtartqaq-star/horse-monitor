# Decision Record — Valuation rules: option B — 2026-12-17

**Status:** OPEN. B adopted with both conditions; NOT COMPUTABLE (no 10-year source): **no new buys can be recommended**.
**Committee minutes:** options paper `reports/committee/2026-12-13-valuation-rules-review.md` ("paper"). CRO-12 `reports/risk/2026-12-12-valuation-rules-review-cro.md`; CRO-16 `reports/risk/2026-12-16-owner-portfolio-cro.md`; 菲比斯 `reports/equity/2026-12-13-moat-position-on-rules-review.md`; audit `reports/committee/2026-12-13-valuation-rules-review-audit.md`.
**This record is append-only. Never edit history; add dated updates below.**

## The Owner's rulings (chat, verbatim)

- **16 Dec:** "I have decided B"
- **17 Dec, answers:** conditions, "B with both conditions (Recommended)"; CRO recommendations, "Look-through for index funds" (alone); 10-year host (decision 3), "Not now"; Google/Nvidia, "Full report".
- **17 Dec, chat:** "The broken name is futu and it is a margin account and it cannot turn off the Margin function. I didn't have had any Hong Kong exchange stock in current position" (CEO reads "broker")

**Not approved, 17 Dec** (not rejected for all time): VB-2, the 5% total-risk cap (CRO-12 :32); "no debit, ever" wording for `leverage: none` (CRO-16 :40). Owner page `reports/owner-summaries/2026-12-13-估值規則.pdf`: undelivered, superseded for decision 1; decisions 2–3 answered in chat.

## Thesis

Required return = 10-year US yield + Blume 2-year weekly β × 4.75% (unsourced convention, flagged; paper :21). Buy price: 20/30/40% below value for wide/narrow/none-or-eroding moats, plus 菲比斯's add-ons. Ranked first: "Cushion ranking: B > D > C" (CRO-12 :54); A fails criterion 1 (:55).

**Conditions** (菲比斯 :11–15): (1) "Define "eroding" in writing": "after-tax ROIC or gross margin down over the last two reported years, or measured share loss"; "Ai 管理層 checks each label." 菲比斯 drafts the wording for the Owner's approval (paper :60). (2) Add-ons: "They move the margin up only and are written in each report."

## Committee scores

Not a position; no scores.

## CRO text (in full, per L-009)

**Confirmation 2026-12-13** (CRO-12 :58, `635a438`):
> Confirmed, one correction. The interim's 10 Dec terms (§5) ended it on the CIO's written ruling; my 12 Dec restatement (L3) moved that to the Owner's ruling, which governs; the CIO's paper does not end it. If the Owner picks B or D before the data exists, the interim and every 12% trigger lapse as buy triggers; my veto stands at any price until the first reset is committed, then VR-2. No 12% fallback.

**VR-2** (CRO-12 :36):
> **VR-2** (B, C, D) Quarterly resets move E with no price move. The trigger in force is the last committed reset; one that lifts a trigger to or above the last close needs my re-ruling first.

**Effect, quoted:** the interim "binds until the Owner rules" (CRO-12 :3). The Owner picked B "before the data exists", so "every 12% trigger lapse[s] as buy triggers"; "my veto stands at any price until the first reset is committed"; "No 12% fallback."

**Lapsed, not replaced:** INTU ≤ $187, MDT ≤ $38, WFC ≤ ~$43 (`config/watchlist.yaml` L160–171); META daily close ≤ $247, $123 after a Class C distribution (`memory/decisions/2026-12-11-meta-no-action.md`); AMD ≤ $74, MRVL ≤ $36 (`memory/decisions/2026-12-06-mrvl-amd-review.md` L229).

## Key assumptions

1. A primary 10-year source becomes reachable. Blocked: home.treasury.gov, fred.stlouisfed.org. Webull's TNX (16 Dec) shows last_trade_time 1712343594400, April 2024: stale (CEO-verified; no file on disk). — Owner / CEO
2. Webull bars give a usable 2-year β. — 𢦀鳩仔
3. A written test takes judgement out of the moat label. — 菲比斯

## Consequences (CEO-verified)

- **No new buys** until a 10-year source exists; research continues without buy prices (Google/Nvidia: full report).
- **Look-through** (single-name 10%, broad index funds; CRO-16 :22): on Webull's QQQ top 10 (`reports/equity/models/2026-12-16-googl-nvda/datapack.md` :38), Apple, the largest, 8.56% × QQQ's 71.8% (Owner estimate) = 6.15% of LNW: passes on that list. No Alphabet line in it (unexpected; needs Invesco's full list). Sector 35% and AI cluster 40% count QQQ at 100% until full holdings arrive (CRO-16 :18–19, §4.3): still in breach. Deadlines 18/21/23 Dec: CRO-16 :25–27 (CRO re-rules by Mon 21 Dec).
- **Futu** (`config/portfolio.yaml` L29, "the other account"): margin cannot be disabled, so A-3 cannot return (CRO-16 :40); L-1 to L-5 (CRO-16 :34–38) govern regardless. No HKEX positions; November's 6160.HK and 3416.HK closed (proceeds, dates not given). Read-only check: the Owner runs `scripts/futu_export.py --real` (self-audit).

## Dissent / open items

- **No dissent against B on file;** unanimity is "a warning sign (belief 5)" (paper :56). Audit's case: "The review began after 12% vetoed every name, and the rate lever loosens" (:32; verdict "Tuned to pass? No."); B and D "cut the rate below 12% for β under about 1.5" (F9).
- **菲比斯** (:8): "B's 20/30/40 is no better sourced than my range (audit F9). Its only source is the Owner's ruling."
- **Condition 1:** undrafted; filings unverified (sec.gov blocked); META 40% (菲比斯 :14) v 45% (Part 2 L35), unreconciled (paper :53).
- **Tom** (`f69d24c`): (b) 12% "not shown to be a cost of capital"; (c) resolved (`e318ddf`); (d)–(e) concern D and C.
- **Audit:** PASS WITH CORRECTIONS, applied (paper :66–85).
- **For the CRO:** CRO-16 :54 applies VB-2: binding after 17 Dec? **For the CEO:** watchlist L155–171 still read "IN FORCE".

## What would reopen this

1. A reachable primary 10-year source; then the first B reset, under VR-2.
2. The Owner's approval of 菲比斯's drafted "eroding" test.

**Next review:** the first B reset once a 10-year source exists; quarterly thereafter (VR-2).

## Plan, execution, close-out

None.

## Updates (append-only, dated)

- 2026-12-17 — Created by 腦大裝草; no other file edited.

*Limits of the AI: not a forecast; agents are not independent. Not financial advice.*
