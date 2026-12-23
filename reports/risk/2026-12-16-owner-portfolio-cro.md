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

---

## Addendum 2026-12-17 — John, CRO

**Inputs:** Owner rulings (`memory/decisions/2026-12-17-valuation-option-b.md`; `config/risk-limits.yaml` :13–17); Mo Peter, Mario (`reports/risk/2026-12-16-owner-book-var.md`, `…-stress.md`); 老詹 (`reports/technical/2026-12-16-googl-nvda-qqq-technicals.md`); Tim Cook (`…/2026-12-16-googl-nvda-structure.md`); Webull QQQ top 10, 16 Dec (`reports/equity/models/2026-12-16-googl-nvda/datapack.md`). Book: Owner estimates. [D] = mine.

### A. VB-2 not approved

- **Withdrawn:** the §4 row "Book tail 5% (VB-2)" and, in §4 (d), "VB-2 leaves under one 1% tail". Mario's corrected floor (4.66%, 0.34% left) is information only.
- **Nothing replaces it.** New trades: `max_risk_per_trade` 1% each [C], and A-8 (4 Dec): "All Tier A/B names together: tail risk ≤ 1% of LNW and cluster ≤ 20% of LNW." Book: drawdown 20% and VaR 3% [C]. I will not re-impose a book-wide tail cap under another name.
- **No verdict changes.** "No room" for GOOGL/NVDA rests on A-8's cluster term (§C), not on VB-2.

### B. Single name, look-through (approved): **PASS**

- Largest issuer on the top 10: AAPL 8.56% × 71.8% = **6.15% of LNW**. Neither Alphabet line is listed, so each is ≤ 2.98% (the #10 weight): together ≤ 5.96%, **≤ 4.28% of LNW**. No direct holdings [D].
- It would fail only if one issuer exceeded 13.9% of QQQ; nothing on file shows one above 8.56%. Re-check on the first holdings dated after the reconstitution.

### C. Sector and cluster: 100% defaults (config :14–15)

| Test | 100% default | Top-10 floor [D] | Result |
|---|---|---|---|
| Sector 35% | 71.8% | IT 29.79% of QQQ → 21.4% of LNW | **FAIL** at default |
| Cluster 40% | 71.8% | Tier A/B 29.57% → 21.2% | **FAIL** at default |
| Band 20% (A-8) | 71.8% | 21.2% | **Over, confirmed by the floor** |

- **Floors.** Tier A/B: MSFT, NVDA, AMZN, MU, META, AMD, AVGO. IT: AAPL, MSFT, NVDA, MU, AMD, AVGO (GICS, own knowledge [A]).
- **Not applied:** my 16 Dec ceiling (floor + 100% of the unlisted rest) gives a cluster of 60.9%; the config requires full dated holdings, so 100% governs.

### D. VaR and stress (replacing UNDETERMINED)

- **VaR: FAIL by 0.06pp.** Mo Peter's models give 1.49%–3.06%. Recent breaches run 2–3× expectation (Mo Peter §6), so **the highest model governs**: 20-day parametric, 3.06% (US$198). EWMA is 2.62%. All seven pass at QQQ ≤ 70.3% (a trim of about US$96); any §E cure covers it.
- **Stress (Mario), % of LNW:** worst day, 5 Nov (QQQ −6.49%): 4.66% (US$301); worst 20 days (−13.93%): 10.00%; QQQ −28% to −34%: **20.1–24.4%, through the 20% budget** (at QQQ 35%: 9.8–11.9%).
- **Drawdown.** The trigger is a QQQ fall of 27.84% from the 16 Dec mark. **The purchase date matters.** If the QQQ was held at the 6 Oct high (762.86, against 626.53 on 15 Dec), the book is already about **13.5%** below its peak, leaving about 6.5pp [D; cash assumed unchanged].
- **Stop.** 老詹's "weekly close below 589.00 → sell at the next US open" (US$277.94 on US$4,640) meets `stop_required` only once the Owner accepts it in writing. Until then: FAIL.

### E. Timetable and cure (amended)

- **Reconstitution at the 21 Dec open** (Tim Cook): holdings dated before it are void for sector and cluster.
- **Single-name ruling received:** the "≤ US$646" branch is void.
- **T-1 (in full):** "Full QQQ holdings with GICS weights, dated 21 Dec 2026 or later, from Invesco or Nasdaq, supplied by the close of Tue 22 Dec. I re-rule within one session. The A-9 band re-ruling remains due by the close of Mon 21 Dec."
- **T-2 (in full):** "By the close of Wed 23 Dec 2026, QQQ ≤ 35% of LNW (about US$2,261; sell about US$2,379 at the 16 Dec estimates), unless holdings under T-1 show the sector and cluster tests pass at a larger size. Measured on a same-day Futu read-only export."
- **E-6 unchanged:** a trim is permitted in any session, including 18 Dec.

### F. Funding: A-3 retired at Futu

- **Futu.** Margin cannot be turned off there (Owner, 17 Dec), so A-3 cannot return.
- **Webull.** Its margin-off option is unverified; if it exists, A-3 applies at Webull.
- **The config wording.** Not approving my wording creates no exception: under the existing text ("no margin, no borrowed money — hard rule"), a negative balance is borrowed money (17 Nov §5.2). L-4 stands, scoped to the two investable accounts.

**Conditions, in full (amended 17 Dec; binding on Zac and 死潘狗):**
- **L-1** Buys: shares × limit + US$1 fee buffer ≤ settled USD in that account − its open buy orders. Buying power, margin, unsettled proceeds, provisional deposits and HKD never count. **Sells: quantity ≤ shares held on the same-day pull** (in a margin account an oversell opens a short). Limit orders only.
- **L-2** Same-session read-only pull before every ticket: cash by currency, debits, positions, open orders. Futu: the Owner runs `scripts/futu_export.py --real` and sends the output. If it does not show USD cash separately, a same-day app screen of the USD line is required, account number hidden. No pull, no ticket.
- **L-3** Pulls after the fill (every currency ≥ 0) and after settlement (settled USD ≥ 0).
- **L-4** In the Webull or Futu account, any negative balance, loan, short position or margin interest, of any size, breaches `leverage: none`. It is escalated that day and cured by the close of the next US session (deposit and convert, or sell). No buy ticket goes into either account until a pull shows the cure.
- **L-5** Each account's monthly statement shows margin interest = 0.

**Limit:** this detects a debit; it does not prevent one. A price fall alone cannot create a Futu debit (Mario §5).

**Risk score (QQQ hold):** 41 → **43** (measurability 25 → 35) [D]. Still not compliant.

*Arithmetic on Owner estimates, not a forecast. Not financial advice. No agent places orders.*

*CEO corrections, 17 Dec, from Ai 管理層's audit (`reports/committee/2026-12-17-googl-nvda-audit.md`, PASS WITH CORRECTIONS):*
- *F4 (:3): VB-2 was not approved by the Owner on 17 Dec; every VB-2 line above the 17 Dec addendum is information only (addendum §A).*
- *F9 (:57, :107): 20 Nov was not the largest fall on file; the worst QQQ day is 5 Nov 2026, −6.49% (691.95 → 647.05). For the drawdown from the high, use the 759.66 close, not the 762.86 intraday high: ~13.2% book drawdown if bought at the high, leaving ~6.8 points to the 20% budget.*

*Pointer, 23 Dec 2026 (CRO): T-1 and T-2 (:114-115) are superseded by `reports/risk/2026-12-23-qqq-owner-exception-cro.md` (T-2 not met by the Owner's decision, an Owner-accepted breach; T-1 moot); L-1 to L-5 (:125-129) stand.*
