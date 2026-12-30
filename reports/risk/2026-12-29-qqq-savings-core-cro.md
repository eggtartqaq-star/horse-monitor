# CRO ruling: may new savings buy QQQ? (2026-12-29)

**John, CRO.** A ruling only: no ticket, no config change. RL = `config/risk-limits.yaml`; C23 = `reports/risk/2026-12-23-qqq-owner-exception-cro.md`; plan = `reports/portfolio/models/2026-12-29-long-term-plan/results/plan.json`. [D] = my arithmetic on Owner figures at the 22 Dec QQQ price and a flat price after; not broker-verified, not a forecast.

## 1. Verdict

- **Under the limits as written: NO.** QQQ is 81.3% of LNW, against 35% (sector) and 40% (cluster). QE-2 bars the ticket.
- **As a separate long-term core: YES WITH CONDITIONS, LC-1 to LC-8,** only if the Owner changes the rules in writing (§3). This loosens limits for one holding. I accept it because it improves today's book: living money first, cash back to 30%, no buy above 70% in QQQ. The long horizon is not the reason.
- **Nothing is urgent.** Under every version, about US$1,011 of savings goes to cash first (3 to 8 months) [D]. The Owner can decide at the 31 Mar 2027 review without missing a buy.
- **Already allowed, and what I prefer on risk alone:** all new savings go to cash until QQQ is 35% of LNW (US$8,242, or 33 savings of HK$2,000 [D]). My temporary 20% band (A-8, to 31 Mar 2027) needs US$19,094 [D]. A full, dated QQQ holdings list could allow more without changing a limit (RL :14-15). *Correction, 29 Dec 2026 (CRO): "already allowed" covers the saving. A later QQQ buy on this route must still meet the stop rule (RL :24), 1% risk per trade (:23) and the 17 Dec valuation rule.*
- **Update, 29 Dec 2026 (CRO).** The Owner states: Futu cash about US$1,000, no debt. Not broker-verified. New figures [D]: LNW US$6,065.85 (about HK$47,300); QQQ 83.5%. Cash first: US$1,171 (5 savings of HK$2,000; 4 to 10 across the Owner's range). To 35%: US$8,402, still 33 savings. To the 20% band: US$19,254, 76 savings. The system is still 39 savings short (§5). The verdict and LC-1 to LC-8 are unchanged. The statement does not meet LC-5, which needs read-only checks of every account.
## 2. Conditions (quote in full, L-009)

> **LC-1 Living money first.** Before the first buy, the Owner confirms in writing that 12 months of living costs are set aside in cash, outside both trading accounts. If that money is used, buying stops until it is refilled.
> **LC-2 Cash next.** New savings stay in cash, US Treasury bills of one year or less, or a government money fund until these are 30% of the whole book (all investment accounts together, living money not counted). No QQQ buy may take them below 30%.
> **LC-3 Amount.** QQQ gets at most 70% of each month's new savings, in at most one buy a month. If that 70% is too little for a whole share, the unspent part may be carried forward until it buys one. Savings kept in cash under LC-2, LC-4 or LC-6 are not carried forward. No lump sums, and no extra buying after a fall.
> **LC-4 Cap.** No buy may take QQQ above 70% of the whole book, or the book over the firm's 3% one-day risk limit. If either would happen, the savings stay in cash.
> **LC-5 No borrowing.** Buys use only settled US dollars, in an account with no margin: Webull with margin turned off, or a new cash account, never Futu. L-1 to L-5 apply in full to every core buy. The first buy waits until read-only checks show no debt in any account.
> **LC-6 After a big fall.** If the book falls 20% from its peak, leaving out new savings, the firm tells the Owner the day it sees it. Buying pauses until the Owner confirms in writing that LC-1 still holds. If the fall reaches 40%, the same steps apply again. Nothing is sold automatically.
> **LC-7 One book.** The core is reported separately, but QQQ still counts in full when any other buy is checked. These conditions open no other technology or AI buy.
> **LC-8 Review and end.** John reviews this on Wed 31 Mar 2027, before any first buy, and every quarter after. The 70% cap falls 7 points on each of the Owner's birthdays from the 36th to the 40th: 63% at 36, 56% at 37, 49% at 38, 42% at 39, and 35% from 40 on. From the 36th birthday on, if QQQ is above the cap in force, the firm proposes a sale down to that cap and the Owner decides.

LC-5 is stricter than today: the Owner waived turning margin off at Webull on 26 Nov (R-7). A US dollar buy paid for with unconverted HKD is how a debit arises there. *Clarification, 29 Dec 2026 (CRO): LC-3, LC-5, LC-6 and LC-8 are reworded so that each has one meaning; no number changed. Earlier wording: commit 815a07b.* *LC-2, clarified 29 Dec 2026 (CRO), wording unchanged: HKD and USD both count towards the 30%, at that day's rate. Bank savings count only if they sit in an account kept for investing, apart from living money, shown by a dated statement before the first buy; they then count in the whole book too. Neither HKD nor bank money can pay for a buy until it is settled USD in the buying account (L-1); that is all "HKD never counts" means in C23 :46.* *LC-5, note 30 Dec 2026 (CRO), wording unchanged: Webull HK's help pages, read through search extracts and not opened, say a margin account cannot be changed to a cash account, and one person can hold only one account. Unless Webull confirms otherwise in writing, neither Webull nor Futu qualifies. The only practical route is a cash account at another broker, shown to be one by a statement or a read-only pull before the first buy. LC-5 is not loosened to fit.*

## 3. What changes, and the Owner's yes

| Rule today | For QQQ core buys only |
|---|---|
| Sector 35% (RL :19), cluster 40% (:20), A-8 band 20% | Replaced by the 70% cap, falling to 35% (LC-4, LC-8) |
| `stop_required` (:24), 1% risk per trade (:23) | Replaced by LC-6; there is no stop |
| Drawdown 20% (:6) | Stays as the review trigger, but the core can fall through it |
| QE-2 | Only "for more QQQ" stops applying; the rest stands |
| 17 Dec valuation rule ("no new buys") | Does not cover core buys |

**Unchanged:** every other limit; QE-1, QE-3 to QE-7; NR-1 to NR-3. **QE-3 and NR-3 need no change,** because LC-2 keeps them. *QE-1, corrected 29 Dec 2026 (CRO): only its first part is unchanged (the Owner keeps all 7.469 shares). If the Owner says yes, "the firm's limits do not change" ends for QQQ on the day the config is edited. All QQQ, including those shares, is then measured against the 70% cap in place of the 35%, 40% and 20% limits, and stays recorded as over it until it is at 70% or less. Until then QE-1 stands in full.*

**The Owner must say yes to three things:**
1. The table, for QQQ only. This reverses their 23 Dec choice of "exception only".
2. LC-1 to LC-8.
3. The possible loss. With 70% in QQQ, a 28% fall costs 19.6% of the book, 34% costs 23.8%, 2007-09 again (49.7%) costs 34.8%, and 2000-02 again (81.1%) costs 56.8% [D].

Then: committee review, decision record, config edit, and only then a ticket.

## 4. Until then

- **New savings may** stay in the bank, or buy US Treasury bills of one year or less or a government money fund through the normal process (QE-3, NR-3, L-1 to L-5). Fill the living-cost reserve first.
- **No ticket** for QQQ, technology or AI (QE-2), or for any other stock or fund while cash is under 30%.
- **The Owner can buy QQQ alone, outside the firm.** We would record it, not ticket it. The risk is the same; LC-1, LC-2 and LC-5 then matter most.

## 5. The trading system: ACCEPTED WITH AMENDMENTS

1. Paper until every condition in `reports/risk/2026-11-28-v1-ruling.md` §2 is met **and I sign**.
2. 10% of LNW is a ceiling. The tested HK$12,500 size needs LNW of HK$125,000; the book is about HK$48,600, 39 savings of HK$2,000 short [D]. A smaller size needs Tom's rerun and my review (C-7).
3. Beating T-bills after costs is only the first pass mark. All registered marks stand, plus forward evidence.
4. If it fails, nothing moves, because no money is in it. Any future sleeve comes out of QQQ's share, never the 30% cash; money leaving it goes to cash, not straight to QQQ.
5. Review 31 Mar 2027: agreed. **K-5 also stands:** on Fri 28 May 2027, if LNW is below HK$125,000, I will recommend RETIRE. On current savings it will be, so tell the Owner now.

## 6. What 20 years justifies

- **It does justify** not selling in a fall, if living money is separate and nothing is borrowed. Early losses are also small against savings: 34% off today's QQQ is US$1,722, about 7 savings of HK$2,000 [D].
- **It does not justify** a larger share, less cash, borrowing, or calling recovery certain. At month-ends QQQ stayed below its 2000 high for 174 months, and 6 of 213 ten-year saving periods ended below the money paid in.
- **It wears off.** At an assumed 6% a year, 2000-02 again at the end leaves US$25,073 of US$66,602 paid in (plan). Hence LC-8.

## 7. The case against

1. **It is one bet, and past data did not pay for it.** 70% is twice our sector limit. In today's industry test (`reports/quant/2026-12-29-industry-momentum.md` :23-31), QQQ returned 8.09% a year with a worst drop of 81.1%. Nine US sector funds held equally, with 10% cash, returned 8.14% with a worst drop of 45.2%. The start, near the 2000 peak, hurts QQQ; since July 2013 it led by 18.98% to 11.58%. The CIO should compare a broader core before the first buy.
2. **The rule is following the position.** QQQ was bought outside the process, became an exception on 23 Dec, and now asks to become policy. That is how limits erode.
3. **The horizon is untested.** US$660.40 left Webull for living costs by 23 Dec, and both exits were declined. A 20-year plan ends the day the money is needed.
4. **70% is not a proven best weight.** It is where cash meets its 30% target and VaR just passes (2.99%, on stale mid-December volatility) [D].
5. **The 20-year results flatter.** One fund, and every window ends in 2019 or later.
6. **Unverified:** Futu cash and debt since 16 Dec; Webull part-shares (Owner, 28 Nov: whole shares only; a search extract says from US$1); US estate tax above US$60,000 (search extract; 10 to 18 years away in the plan; ask a tax adviser).

**CEO's sums:** the cash gap is US$1,011, not US$1,008; the rest match. **Risk score, QQQ hold:** 41/100, unchanged.

*The AI cannot predict markets. Not financial advice. No agent places orders.*
