# CRO ruling: QQQ kept by the Owner as an exception (2026-12-23)

**John, CRO.** Owner decisions, 23 Dec (rule 2): keep all 7.469 QQQ; decline 老詹's 589.00 level and my T-2; "exception only", limits unchanged. Inputs: WB = `reports/portfolio/2026-12-23-webull-readonly-log.md`; C16 = `reports/risk/2026-12-16-owner-portfolio-cro.md`; RL = `config/risk-limits.yaml`. [D] = my arithmetic on Owner figures, not broker-verified, not a forecast.

## Verdict

- **QQQ, all 7.469 shares: OWNER-ACCEPTED BREACH, recorded. No veto:** the Owner bought it outside the process and has decided (rule 2). Six items stay breached (§2). No limit changes; RL is untouched.
- **T-2: NOT MET, by the Owner's decision. T-1: moot.** This ruling supersedes both.
- **QE-1 to QE-7 (§3) bind Zac and 死潘狗 while the breach lasts.** NVDA reward: I recommend a sale; the Owner decides (§4).

## 1. The book, 23 Dec [D]

QQQ 7.469 × 677.99 (22 Dec close, WB :11) = **US$5,063.91 (81.3%)** · Futu cash ~US$1,160 (Owner, 16 Dec; not updated) 18.6% · Webull US$1.94 (cash 0.01 + NVDA 1.93, WB :7-8) · **LNW US$6,225.85**. Cost 7.469 × 705.369 = US$5,268.40 (−US$204.49, −3.88%).
- **LNW fell because of the withdrawal** (US$6,460 on 16 Dec): Webull's US$660.40 went to living expenses (WB :14). Without it, QQQ would be 73.5%; the withdrawal explains 7.8 of the 9.5-point rise from 71.8%.
- **VaR, rescaled** (Mo Peter's figures × 81.34/71.83; `reports/risk/2026-12-16-owner-book-var.md` :19-25; vol to 15 Dec, stale): **1.69%–3.47%**. The governing 20-day model gives 3.47% (US$216); EWMA gives 2.97%. It passes only at QQQ ≤ 70.3% (:19).
- **Stress, rescaled** (Mario, `reports/risk/2026-12-16-owner-book-stress.md` :9-15), % of LNW: worst day (5 Nov) 5.28% (US$329); worst 20 days 11.33%; 2025 peak to trough 18.52%; **QQQ −28% / −34%: 22.8% / 27.7%, through the 20% budget.** From today, a QQQ fall of 24.6% (to 511.28) costs 20% of LNW.
- **Concentration:** one factor at 81% of LNW. Cash is the only diversifier. The NVDA reward is the same factor (correlation 0.90 with QQQ, var :53). Every further withdrawal raises QQQ's weight.

## 2. Limits [D]

| Limit (RL line) | 23 Dec | Clears only if | Status |
|---|---|---|---|
| Single name 10%, look-through (:12-13) | AAPL 6.96%; NVDA 4.18% + 0.03%; Alphabet ≤ 4.85% | one issuer ≤ 12.3% of QQQ | PASS (top 10 of 16 Dec, `reports/equity/models/2026-12-16-googl-nvda/datapack.md` :38; re-check) |
| Sector 35%, QQQ 100% IT (:13-15, :19) | 81.4% | IT ≤ 43.0% of QQQ, holdings dated ≥ 21 Dec | **OWNER-ACCEPTED BREACH** |
| Cluster 40% (:20) | 81.4% | Tier A/B ≤ 49.2% of QQQ | **OWNER-ACCEPTED BREACH** |
| A-8 band 20% (`reports/risk/2026-12-04-mrvl-amd-cro-prereview.md` :89) | 81.4% | ≤ 24.6% of QQQ (16 Dec floor: 29.57%) | **OWNER-ACCEPTED BREACH** |
| VaR 3% (:9) | 3.47%, rescaled | QQQ ≤ 70.3% | **OWNER-ACCEPTED BREACH** |
| Stress vs 20% budget | 22.8–27.7% | — | **OWNER-ACCEPTED BREACH** |
| Drawdown 20% (:6) | −8.9% from the assumed peak (§5) | — | PASS; watch 576.61 |
| `stop_required` (:24) | 589.00 declined in writing | — | **OWNER-ACCEPTED BREACH** |
| Cash floor 10% (:7) | 18.6% (US$597 above) | — | PASS; US$708 under the 30% band |
| Leverage none (:8) | Webull USD 0.01, no debit (WB :7) | — | PASS at Webull; **Futu UNVERIFIED** since 16 Dec |
| T-2 (C16 :115) · T-1 (C16 :114) | not done · not supplied | — | **NOT MET, by Owner decision** · moot |

## 3. Consequences, under existing rules (quote in full, L-009)

> **QE-1** The Owner keeps all 7.469 QQQ shares by the Owner's own decision of 23 Dec 2026; the firm's limits do not change, and QQQ stays recorded as over them.
> **QE-2** While QQQ is over the limits, the firm will make no buy ticket, in either account, for more QQQ or for any stock or fund that adds technology or AI exposure; the 17 Dec vetoes of GOOGL and NVDA stand.
> **QE-3** The Futu cash stays as cash: while cash is under 30% of LNW (about US$708 short today), the firm will ticket no purchase with it except US Treasury bills of one year or less or a government money fund.
> **QE-4** Cash must stay at or above 10% of LNW, about US$563 at today's QQQ price; a withdrawal below that is a breach, escalated to the Owner the same day.
> **QE-5** L-1 to L-5 (C16 :125-129, in full there) bind every ticket, buy or sell, of any size, in both the Futu and Webull accounts.
> **QE-6** If QQQ closes at or below 576.61, the firm tells the Owner the same day it sees it; the Owner decides; nothing is sold automatically.
> **QE-7** The firm reviews this exception on Wed 31 Mar 2027; until then it stands, and the Owner may trim QQQ in any session.

- **QE-2 covers:** Tier A/B in full (17 Nov §4.3, `reports/risk/2026-11-17-mu-skhy-style-cro.md` :271-273: NVDA, AMD, AVGO, MU, TSM, MRVL, KLAC, INTC, SKHY, MSFT, GOOGL, META, AMZN, PLTR, SMH/SOXX); IT names such as AAPL; XLK. The 4 Dec AMD swing approval cannot be used either: its A-8 term is negative, and it needs a minimum LNW of US$12,926 (4 Dec :17).
- **QE-3:** the cash is the book's only ballast and its debit guard at Futu (stress :39-44). Counting T-bills as cash is my 17 Nov reading (:284). Any such purchase goes through the normal process. Cash held in HKD never counts (L-1).
- **Update, 29 Dec 2026 (CRO).** The Owner states: Futu cash about US$1,000, no debt. Not broker-verified. At QQQ 677.99 [D]: LNW US$6,065.85; QQQ 83.5%; cash 16.5% (floor PASS, US$437 above QE-4's US$563); US$820 short of 30% (QE-3); VaR 3.56%, and EWMA is now over 3% too (3.05%). **From today, read QE-6 as "at or below 580.90" in place of 576.61** (537.47 if the peak is the cost), recomputed under §5. Futu leverage: no debt by the Owner's statement, not verified; L-2 pulls and L-5 statements are still owed. The same six breaches stand; risk score 41, unchanged.
## 4. NVDA reward (0.01415 sh, cost 0.00, US$1.93)

It is a gift, not an entry, so the 17 Dec veto is not breached; any addition would be. Its risk is immaterial: the worst week on file costs US$0.44 [D]. **Recommendation: sell it, without urgency.** Use a limit order for exactly the quantity on a same-day pull (L-1), with pulls after the fill and after settlement (L-3), and 腦大裝草's record before the ticket. **A pull is required:** L-2 has no minimum size, and I will not create a de minimis exception (17 Nov :318). The CEO's Webull read-only pull meets L-2 at no cost to the Owner. If Webull will not take a limit order for the fraction, it is held. **If held,** it counts as NVDA (Tier A, IT), and `stop_required` applies: 老詹's level is a weekly close below 108.00 (`reports/technical/2026-12-16-googl-nvda-qqq-technicals.md` :59). If the Owner declines it, that is a second Owner-accepted breach. **The Owner decides.**

*Addendum, 29 Dec 2026: Webull's terms (a sale forfeits the vouchers) make this recommendation NEUTRAL (the Owner decides); NR-1 to NR-3 in `reports/risk/2026-12-29-nvda-reward-terms-cro.md`.*

## 5. Drawdown watch [D]

- **How the peak is measured.** Book = 7.469 × QQQ close + cash + NVDA. Peak = 7.469 × the highest QQQ close since purchase + current cash, so withdrawals and deposits are never counted as losses or gains.
- **Assumption.** The purchase date is unknown, so I take the strictest figure on file: the shares were held at the 759.66 close of 6 Oct 2026 (`reports/equity/models/2026-12-16-googl-nvda/webull/QQQ_bars.json`; C16 :139). Peak US$6,835.84; today −8.92%, leaving 11.1 points.
- **Watch: QQQ close ≤ 576.61** (= 0.8 × 759.66 − 0.2 × 1,161.94 ÷ 7.469), which is −14.95% from 677.99. If the peak were the Owner's cost instead: 533.18.
- **Recomputed when** QQQ makes a new closing high, cash changes, or the Owner supplies the purchase dates.
- **When reached:** RL :6 "de-risk review". Escalate to the Owner the same day; the Owner decides; no forced sale.
- **Limit:** the firm sees closes only in an Owner session or at a scheduled check-in (L-014, `memory/lessons.md` :40). The Owner may set an app price alert at 576.61; an alert is not an order.

## 6. A-9 band re-ruling: LATE

- **Recorded failure.** This was due by the close of Mon 21 Dec (C16 :114) and is delivered 23 Dec, two sessions late. Nothing in this session runs between Owner messages, and no check-in was scheduled (L-014). The Owner-side dates (18 Dec and 22 Dec) also passed without a reminder.
- **Harm: none traded.** A-9 carried the bands forward unchanged in the meantime (4 Dec :93), and no ticket was pending.
- **Ruling: the 17 Nov §4.4 bands (:284-293) carry forward unchanged to 31 Mar 2027:**
  - cash + T-bills ≤ 1 yr ≥ 30% (P-1);
  - AI cluster ≤ 20% (A-1/A-8), with memory ≤ 5%, and no new cluster entries while it is over;
  - IT ≤ 35%; staples, healthcare and financials ≤ 35% each, staged (S-1–S-5);
  - leverage none.
- **Basis.** The 20% band was half the 3% VaR ceiling; QQQ alone now uses 3.47%. Not loosened (the Owner chose "exception only"). Not tightened: a tighter band would bind nothing new while QQQ is an exception.

## 7. Review: **Wed 31 Mar 2027**

`rebalance_cadence: quarterly` (`config/portfolio.yaml` :18), read by calendar quarter: this ruling serves as the Q4 2026 review, and the next is the Q1 2027 quarter-end. The CEO schedules the check-in (L-014). **Inputs:** Mo Peter and Mario on fresh bars; from the Owner, if available, the purchase dates, Futu cash by currency (settled or not), and the L-5 statements.

## 8. Risk score: 43 → **41 / 100** [D]

Weights 30/15/20/10/10/15 (4 Dec :20). Components:
- instrument 85;
- stop 10 → **0** (declined in writing; no exit);
- valuation 30 [A];
- event 35;
- correlation 10 → **5** (81%, raised by the withdrawal);
- measurability 35 → **40** (shares and cost known, Webull verified; Futu stale).

Total 41.5, rounded down. Survivable unlevered; not compliant. A Futu debit would end "unlevered".

*Arithmetic on Owner figures and past prices, not a forecast. Not financial advice. No agent places orders.*
