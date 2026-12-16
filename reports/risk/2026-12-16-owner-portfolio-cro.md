# CRO ruling: the Owner's real portfolio (2026-12-16)

**John, CRO.** Law: risk-limits file; portfolio file (Owner chat 16 Dec, **not broker-verified**). Applied: 17 Nov §4.3–4.5, §6.2; 4 Dec A-3, A-8; 10–12 Dec rulings; VB-2. VaR inputs: Mo Peter, 27 Nov. Mario not run. [D] = my arithmetic on Owner estimates, not a forecast.

**Book:** LNW US$6,460 · QQQ US$4,640 = **71.8%** · cash US$1,820.40 = **28.2%** [D].

## 1. Verdict

- **QQQ: BREACH on the face** of three hard limits (single name, sector, AI cluster) at the standing 100% defaults. **Escalated to the CEO and Owner.** No veto: the Owner bought it outside the process (rule 2).
- **GOOGL / NVDA: no room.**
- **"Cash account or margin off" (A-3, M-5) replaced by L-1 to L-5.**

## 2. (a) QQQ

| Limit | Reading in force | At 100% | Passes on look-through only if [D] |
|---|---|---|---|
| Single 10% | ETF line ≤ 10% (17 Nov §4.5, pending the Owner) | FAIL | largest issuer ≤ 13.9% of QQQ (+ direct) |
| Sector 35% | **Ruled today:** look-through by GICS; 100% Info Tech until supplied | FAIL | IT ≤ 48.7% |
| Cluster 40% | §4.3: 100% until supplied | FAIL | Tier A+B ≤ 55.7% |
| Band 20% (A-8) | same | over | Tier A+B ≤ 27.8% |

**Recommendation:** the Owner adopts single-name look-through for broad index funds (12 Nov `measure_at: look_through`). That limit covers one company failing; QQQ's risk is the AI factor, which the other limits catch. I will not loosen it myself on the day it binds the Owner's holding.

**Owner actions:**
1. **By the close of Fri 18 Dec:** look-through data, §5 verification, the Owner's single-name ruling. I re-rule by the close of Mon 21 Dec (with the A-9 bands).
2. **By the close of Wed 23 Dec:** cure any breach left. Without data, defaults govern: QQQ ≤ **US$2,261** (sector; sell ~US$2,379) with single-name look-through; ≤ **US$646** (sell ~US$3,994) without [D].
3. **E-6 applies: risk reduction is never blacked out.** A trim is permitted in any session, including E-2 (to the 18 Dec close) and MU's print (after the 17 Dec close). A switch is not: buying NVDA is a new entry under every gate.
4. No adds; retrospective decision record (腦大裝草); 老詹 files a weekly-close level (`stop_required`), accepted or declined by the Owner in writing.

**Data needed:** full dated holdings and GICS weights from Invesco or Nasdaq, ≤ 5 sessions old. GOOGL + GOOG are one name; all semiconductor and equipment holdings are Tier A. **Webull's top 10 gives bounds only:** its AI weight is a floor (confirms a breach); plus 100% of the rest is the ceiling I use (clears only if it passes). It does settle the single-name test, if both Alphabet lines appear.

## 3. (b) Margin replacement, both accounts

- **L-1** Shares × limit + US$1 fee buffer ≤ **settled USD** in that account − its open buy orders. Buying power, margin, unsettled proceeds, provisional deposits and HKD never count (AVGO's debit came from HKD). Limit orders only.
- **L-2** Same-session read-only pull before the ticket: cash by currency, debits, open orders. Other account: Owner's same-day statement extract, account number hidden. No pull, no ticket.
- **L-3** Pulls after the fill (every currency ≥ 0) and after settlement (settled USD ≥ 0).
- **L-4** Any negative balance, loan or margin interest, any size, breaches `leverage: none`: escalated that day, cured **by the close of the next US session** (deposit and convert, or sell). No buy ticket anywhere until a pull shows the cure.
- **L-5** Monthly statement: margin interest = 0.

**Limit:** this detects; it does not prevent. If either broker offers a cash account or margin-off, A-3 returns. **Proposed config (Owner):** `leverage: none` = no debit or loan, any currency, any account, any time.

**Ticket line (死潘狗):** "FUNDING L-1–L-5: pre-pull [time] settled USD $__ · debits $0 · open buys $__ · order max $__ ≤ available: YES · buying power unused · post-fill all ≥ 0 · post-settlement settled USD ≥ 0."

## 4. (c) Limit-by-limit

| Limit | Current | After trim to 40% | Result |
|---|---|---|---|
| Single / sector / cluster | 71.8% | 40.0% | FAIL at defaults |
| Band 20% | 71.8% | 40.0% | over |
| Cash 10% (P-1 band 30%) | 28.2% | 60.0% | PASS; US$118 under band |
| Leverage | no debit reported | — | PASS, unverified |
| VaR 3% (approx.) | 1.75% – **3.57%** | 2.0% | **UNDETERMINED** |
| Drawdown 20% | mark US$6,460 (provisional) | — | trigger LNW ≤ **US$5,168** = QQQ **−27.8%** (at 40%: −50%) |
| Book tail 5% (VB-2) | unstopped; interim floor 4.07% | 2.27% | 0.93% left |
| Stop · record | none | — | FAIL |

VaR: parametric, 1.645 × vol ÷ √252 × 71.8%; vol 23.5% (full window, 48.0 ÷ 2.04) to 48.0% (20-day, 23 Nov, stale); cash zero. At 48%, ≤ 3% needs QQQ ≤ 60.3%. Tail floor: 71.8% × 5.67% (QQQ's 20 Nov fall, largest on file). **Requested via the CEO** (this session cannot dispatch agents): Mo Peter on fresh bars; Mario: QQQ −28% and a 20 Nov-type day.

**Concentration and (d).** QQQ is ~100 names, one factor: on 20 Nov it fell 5.67% as NVDA fell 14.01% [Mo Peter]. The Owner already holds GOOGL and NVDA through it. **No room for either:** A-8's term (20% × LNW − Tier A/B) is negative; on look-through, room needs QQQ's AI weight < 27.8%, each name's QQQ weight counts toward its 10%, VB-2 leaves under one 1% tail, and E-2 runs to the 18 Dec close.

## 5. (e) Verification

**Webull, read-only:** account class; margin-off option; cash by currency, settled and not; debits; positions; orders since 11 Dec; QQQ bars; QQQ top 10, dated.

**Owner, other account (no account numbers):** broker and type; QQQ shares, cost, date; cash by currency, settled or not; debits or margin interest; other positions or orders; margin-off option; read-only access. **Also:** do November's 6160.HK and 3416.HK still exist? Any security held is in the book.

## 6. Risk score: **41 / 100** (QQQ hold)

Instrument 85 · stop 10 · valuation 30 (none on file [A]) · event 35 · correlation 10 · measurability 25 → **41** [D]. Survivable unlevered; not compliant.

*Limit of the AI: arithmetic on Owner estimates, not a forecast. Not financial advice. No agent places orders.*

*CEO note, 2026-12-16, on filing:* (1) neutral wording for the Owner at :25 (the firm infers no pronouns); (2) the drawdown trigger is 1,292 ÷ 4,640 = 27.8% of QQQ, not 27.9%; every other [D] figure re-checked by the CEO and matches (71.8%, 28.2%, 2,261 / 2,379, 646 / 3,994, 55.7%, 27.8%, 48.7%, 13.9%, VaR 1.75%–3.57%, 60.3%, 4.07%, 2.27%); (3) the 23 Dec cure date is the CRO's own judgement, chosen to precede the holiday-thinned sessions, not a date in `config/risk-limits.yaml`.
