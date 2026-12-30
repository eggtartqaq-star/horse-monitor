# Decision Record — QQQ HOLD (Owner exception) — 2026-12-23

**Status:** OPEN. Hold all 7.469 shares by the Owner's decision: an **OWNER-ACCEPTED BREACH** of six limits (CRO §2), with the limits unchanged. No exit criteria, because both offered were declined in writing. Review **Wed 31 Mar 2027**. Outcome: none yet.
**Committee minutes:** none. No committee sat (process note below).
**Sources:** CRO = `reports/risk/2026-12-23-qqq-owner-exception-cro.md` · WB = `reports/portfolio/2026-12-23-webull-readonly-log.md` · C16 = `reports/risk/2026-12-16-owner-portfolio-cro.md` · TA = `reports/technical/2026-12-16-googl-nvda-qqq-technicals.md` · `config/portfolio.yaml` :36-50.
**This record is append-only. Never edit history; add dated updates below.**

## Decision

- **What:** hold all 7.469 QQQ shares at Futu, average cost US$705.369 a share (Owner chat, 23 Dec; not broker-verified). The CEO reads 705.369 as the cost per share (WB :17).
- **Date:** 23 Dec 2026. **Decided by:** the Owner (rule 2: Owner is final authority).
- **Scope** (Owner's answer, AskUserQuestion, 23 Dec): "Both: keep all QQQ". The Owner declines 老詹's 589.00 level and the CRO's T-2 (both quoted in full below).
- **Treatment** (Owner's answer, AskUserQuestion, 23 Dec): "Exception only". The hold is recorded as the Owner's decision, the firm's limits stay as they are, and QQQ stays flagged as over them. The Owner rejected both a new "core holding" rule and changing the limits now. `config/risk-limits.yaml` is unchanged.
- **Process note:** QQQ was bought outside the committee process, so there was no committee and no veto. C16 :9: "No veto: the Owner bought it outside the process (rule 2)." The purchase date is unknown (WB :26).

**Declined by the Owner, in full:**
- 老詹 (TA :72-75), not in force (CEO note, TA :99):
  > **QQQ: weekly close below 589.00 → sell at the next US open.**
  > - The Owner places the order by hand, 09:30 ET (22:30 HKT).
  > - Weekly close = the week's last session (Thursday in the weeks of 25 Dec and 1 Jan).
  > - The level is never lowered. Only 老詹 raises it, by a new dated report.
- The CRO's T-2 (C16 :115), superseded by CRO :8 ("**T-2: NOT MET, by the Owner's decision. T-1: moot.**"):
  > "By the close of Wed 23 Dec 2026, QQQ ≤ 35% of LNW (about US$2,261; sell about US$2,379 at the 16 Dec estimates), unless holdings under T-1 show the sector and cluster tests pass at a larger size. Measured on a same-day Futu read-only export."

## Rationale (the Owner's words, verbatim; the firm adds none)

Owner chat, 23 Dec. The message had two lines, quoted here as sent:

> QQQ 7.469 shares and cost:705.369
>
> I don't accept to sell QQQ because it is a long-term investment over 20 years. I wanted to hold until I am 40 years old.

## Committee scores

None, because no committee sat. CRO risk score for the hold: 43 → **41 / 100** (CRO §8 :76-86).

## Key inputs (not a thesis; attribution will grade each)

1. 7.469 shares at an average cost of US$705.369 a share. Owner chat, not broker-verified. — Owner
2. Futu cash about US$1,160 (Owner, 16 Dec; not updated). Futu leverage UNVERIFIED since 16 Dec (CRO §2 :32). — Owner
3. Drawdown peak: the CRO assumes the shares were held at the 759.66 close of 6 Oct 2026 (the strictest figure on file), because the purchase date is unknown (CRO §5 :55). — CRO
4. Single name passes on look-through only on Webull's 16 Dec top 10, and the CRO asks for a re-check (CRO §2 :23). — CRO

## Book on 23 Dec (CEO arithmetic [D], WB :19-24; not broker-verified; not a forecast)

- QQQ 7.469 × 677.99 (22 Dec close, Webull snapshot, WB :11) = **US$5,063.91 (81.3% of LNW)**.
- Cost 7.469 × 705.369 = **US$5,268.40**, so the position is **−US$204.49 (−3.88%)**.
- Futu cash about US$1,160 (Owner estimate, 16 Dec) · Webull about US$1.94 (cash 0.01 + NVDA 1.93, WB :7-8).
- **LNW ≈ US$6,225.85.** Re-computed by 腦大裝草: matches.

## Dissent: the CRO's objection (verbatim, per L-009)

Key to the quotes: RL = `config/risk-limits.yaml`; LNW = liquid net worth; var = `reports/risk/2026-12-16-owner-book-var.md`; C16 as above; "today" = 23 Dec 2026.

**Verdict** (CRO :7): "**QQQ, all 7.469 shares: OWNER-ACCEPTED BREACH, recorded. No veto:** the Owner bought it outside the process and has decided (rule 2). Six items stay breached (§2). No limit changes; RL is untouched."

**The six breaches:** see CRO §2, table :21-33 (full text there):
- sector 35% (:24)
- cluster 40% (:25)
- A-8 band 20% (:26)
- VaR 3% (:27)
- stress vs the 20% budget (:28)
- `stop_required` (:30)

Also T-2, "**NOT MET, by Owner decision**" (:33).

**Concentration** (CRO §1 :17): "**Concentration:** one factor at 81% of LNW. Cash is the only diversifier. The NVDA reward is the same factor (correlation 0.90 with QQQ, var :53). Every further withdrawal raises QQQ's weight."

**Risk score** (CRO §8 :86): "Survivable unlevered; not compliant. A Futu debit would end "unlevered"."

**Consequences, in full** (CRO §3 :37-43). CRO :9: "**QE-1 to QE-7 (§3) bind Zac and 死潘狗 while the breach lasts.**"

> **QE-1** The Owner keeps all 7.469 QQQ shares by the Owner's own decision of 23 Dec 2026; the firm's limits do not change, and QQQ stays recorded as over them.
> **QE-2** While QQQ is over the limits, the firm will make no buy ticket, in either account, for more QQQ or for any stock or fund that adds technology or AI exposure; the 17 Dec vetoes of GOOGL and NVDA stand.
> **QE-3** The Futu cash stays as cash: while cash is under 30% of LNW (about US$708 short today), the firm will ticket no purchase with it except US Treasury bills of one year or less or a government money fund.
> **QE-4** Cash must stay at or above 10% of LNW, about US$563 at today's QQQ price; a withdrawal below that is a breach, escalated to the Owner the same day.
> **QE-5** L-1 to L-5 (C16 :125-129, in full there) bind every ticket, buy or sell, of any size, in both the Futu and Webull accounts.
> **QE-6** If QQQ closes at or below 576.61, the firm tells the Owner the same day it sees it; the Owner decides; nothing is sold automatically.
> **QE-7** The firm reviews this exception on Wed 31 Mar 2027; until then it stands, and the Owner may trim QQQ in any session.

For what QE-2 covers and the basis for QE-3, see CRO §3 :45-46 (full text there).

## Plan

- **Size:** all 7.469 shares, held. No adds (QE-2). The Owner may trim in any session (QE-7).
- **Stop / invalidation:** none. The 589.00 level was declined in writing, and `stop_required` is an Owner-accepted breach (CRO :30).
- **Intended holding period** (the Owner's words): "a long-term investment over 20 years"; "hold until I am 40 years old". No calendar end date is on file.
- **Pre-registered exit criteria:** **none.** The Owner declined both exits offered (quoted above). Only escalation triggers are pre-registered, and none of them is an exit: QE-4, QE-6, and L-1 to L-5 via QE-5 (all quoted or pointed to above).

## Review and drawdown watch

- **Review: Wed 31 Mar 2027** (QE-7), under the existing `rebalance_cadence: quarterly` (`config/portfolio.yaml` :18; CRO §7 :74). For the review's inputs and the CEO's check-in, see CRO §7 :74 (full text there). *CEO, 23 Dec: the check-in is scheduled (send_later, fires 31 Mar 2027 21:30 UTC, after the US close; lesson L-014).*
- **Drawdown watch:** if QQQ closes at or below **576.61**, the firm escalates to the Owner the same day. There is no automatic sale (QE-6). The derivation and the recompute conditions are in CRO §5 :54-58. If the peak were the Owner's cost, the level would be 533.18 (:56).
- **Limit of the watch** (CRO §5 :59): "the firm sees closes only in an Owner session or at a scheduled check-in (L-014, `memory/lessons.md` :40). The Owner may set an app price alert at 576.61; an alert is not an order."

## Related Owner facts, 23 Dec (AskUserQuestion)

- **Webull US$660.40:** "Withdrawn for living". It is no longer investable (WB :14; `config/portfolio.yaml` :27-28). CRO §1 :14: "the withdrawal explains 7.8 of the 9.5-point rise from 71.8%."
- **NVDA 0.01415 sh at Webull** (cost 0.00, US$1.93, WB :8): "A free reward".
  - The CRO's view (CRO §4 :50, full terms there): "**Recommendation: sell it, without urgency.**" … "**The Owner decides.**"
  - **The Owner has not decided yet.** *Update, 29 Dec 2026 (CEO): the Owner kept the share and declined the 108.00 exit. The CRO is now neutral (`reports/risk/2026-12-29-nvda-reward-terms-cro.md`). See `memory/decisions/2026-12-29-nvda-reward-keep-owner.md`.*
  - If the Owner sells: a separate record must be filed before 死潘狗's ticket (CRO §4 :50).
  - If the Owner holds: on 老詹's 108.00 level, "If the Owner declines it, that is a second Owner-accepted breach" (CRO §4 :50).

## Firm failures on file

- **The CRO's A-9 band re-ruling** was due by the close of Mon 21 Dec (C16 :25, :114). It was delivered late, on 23 Dec (CRO §6 :61-64). CRO §6 :64: "**Harm: none traded.**" The ruling itself (bands carried forward unchanged to 31 Mar 2027) is at CRO §6 :65-69, full text there. Lesson: **L-014**, `memory/lessons.md` :40-42.
- **The retrospective QQQ record** that C16 :28 asked 腦大裝草 to file on 16 Dec was not filed before this record. This is the journal's first QQQ record.

## AI limits (`knowledge/ai-limitations.md`)

- Item 1 (:5): the AI cannot predict markets, so it cannot say whether QQQ will be higher in 20 years.
- Item 7 (:19): it does not know the Owner's full finances, taxes or risk tolerance. The Owner decides.

## Execution

None. This is a hold, so there is no ticket. Original purchase: at Futu, date unknown, average US$705.369 a share (Owner).

## Updates (append-only, dated)

- 2026-12-23 — Created by 腦大裝草 on the CEO's assignment. QE-1 to QE-7 were copied from CRO :37-43. No other file was edited.
- 2026-12-29 (CEO) — **QE-6's level is now 580.90, not 576.61** (537.47 if the peak is the cost). The Owner stated Futu cash of about US$1,000 and no debt, and CRO §5 recomputes the level when cash changes. Any app alert at 576.61 should move to 580.90. CRO update of 29 Dec: CRO :47, in full there. The Owner's statement is not broker-verified; L-2 pulls and L-5 statements are still owed.
- 2026-12-30 (腦大裝草) — The Owner will buy more QQQ alone, outside the firm; the firm records the buys and prepares no order. This record's 7.469 shares and QE-1 to QE-7 are unchanged. See `memory/decisions/2026-12-30-owner-buys-qqq-directly.md`.

## Close-out (left blank for `/post-mortem`)

- Exit date/price: · P&L: · Holding period:
- Which pre-registered exit criterion triggered (or why exit without one):
- Attribution report: `reports/attribution/YYYY-MM-DD-2026-12-23-qqq-hold-owner-exception.md`

*Limits: arithmetic on Owner figures and past prices, not a forecast; agents are not independent. Not financial advice. No agent places orders.*
