# Decision Record — Swing system V6.6 release (tools, not a position) — 2026-11-24

**Status:** OPEN. Released to the repo; the Owner has **not** switched yet. The switch waits on the conditions below.
**Type:** System / process decision. No order, no ticket. Recorded under standing rule 4 by the CEO,
standing in for 腦大裝草.
**This record is append-only.**

## Decisions (Owner, 2026-11-24)

1. **Both paths run and are logged.** The validated path ("bt", E2 needs today's high ≥ the 20-day
   high, as in manual §三 condition 3) is the live trading list. The old `daily_strong_signals` path
   is logged only.
2. **Engine 1 is traded exactly as backtested:** score ≥0.55, R≥2, all tiers. E2 takes slot
   priority. This meets the CRO's G-1.
3. **Delivery:** a new V6.6 package; the old V6.4.2 files are kept as a read-only reference.
4. **Scope:** scanner and safety checks, shadow ledger and review, Pine, Telegram bot.
5. **Cap:** A (10% flat) live. B′ (one E2 share ≤15% when its 1-share risk ≤1%) is off until
   G-1, V-1, V-2, V-3 and a dated CRO note. 20% and no cap were vetoed.

## Evidence at release (V6.6.1, rules fingerprint `c3f24ad80b06`)

- **Equivalence:** scanner rules = backtest rules on 85,120 day × ticker × path checks, 0 differences.
- **Fidelity:** rules match the Owner's V6.4.2 source line by line (Tom).
- **Ledger:** the resolver equals the lab trade for trade (38/38, 21/21, 8/8). Re-runs add no rows.
- **Self-test:** 65/65. Baseline trade-list hashes are unchanged from `results/baseline.json`.
- **As traded at A, 2022-11 → 2026-11:** validated path ≈2.2% CAGR (+US$116); old scanner path
  ≈0.8% (−0.8% in 2025–26). Neither is distinguishable from zero.

## Reviews

| Reviewer | Verdict | File |
|---|---|---|
| Tom, code | VALIDATED WITH CONCERNS for A. One BLOCKER (launcher never ran the scan), fixed in 2c85b90 | `reports/quant/2026-11-24-v66-release-code-review.md` |
| John (CRO) | SIGNED OFF WITH CONDITIONS. Risk score 72, rising to 76 after C-1 to C-5 | `reports/risk/2026-11-24-v66-release-cro-signoff.md` |
| Ai 管理層, audit | README FAIL. Commit messages, plan delivery and lab report PASS WITH CORRECTIONS. Safety claims PASS. README rewritten in V6.6.1 | `reports/committee/2026-11-24-v66-release-audit.md` |

## Dissent and escalations (verbatim in substance)

- **CRO, third escalation:** V6.6 does nothing about July CL-1. The Webull account is a margin account
  with a USD debit (13 Nov). No V6.6 entry may go into a margin account that carries a debit (C-6).
  Account size must be set to real equity (C-7).
- **Tom:** 2-slot portfolio results are path-fragile. A one-bar ADX slip flips OOS CAGR from +2.6% to
  −0.6%. Parity (V-3) must pass on the Owner's PC before any V6.6 number is trusted.
- **Audit:** the gates are flags the Owner sets himself. Structural control stops accidental
  enabling, not deliberate self-certification.

## Conditions to switch (open)

| # | Condition | Owner of task | Status |
|---|---|---|---|
| C-1 | Launcher has no fallback to the old scanner | CEO | Done in V6.6.1, pending CRO re-check |
| C-2 | Bot shows no plan or size for blocked or scanner-only signals | CEO | Done in V6.6.1, pending CRO re-check |
| C-3 | Ledger protected from as-of and partial-bar rows | Tom | Done, pending CRO re-check |
| C-4 | Fill checks: third slot, self-chosen stop, stale signal, blocked signal | Tom | Done, pending CRO re-check |
| C-5 | Re-verify after fixes | CRO | Open |
| V-2 | Self-test on the Owner's PC | Owner | Open |
| C-6 / C-7 | No debit on the margin account; `account_hkd` set to real equity | Owner | Open |

**Before B′:** V-1 (Webull fee note, then `lab.py --mode feecheck`), V-3 (parity on the Owner's PC),
B-2 to B-9, and a dated CRO note.

## Lesson

A structural control's failure message must never point to the uncontrolled path. The first
launcher told the Owner to fall back to V6.4.2, and it also never ran the scan, because of a batch
parenthesis. Two reviewers passed that block; the third caught it. **Run what you ship.**
Where you cannot run it (Windows batch, Pine), lint it statically and say so.

## Review dates

- First forward review: ≥30 closed E2 trading-path signals **and** ≥6 months of ledger.
- No cap return comparison before 100 trades.

## Update 2026-11-25 — CRO C-5 re-check, V6.6.2/V6.6.3, docs re-audit (append-only)

Recorded by the CEO, standing in for 腦大裝草. Based on the draft in the docs re-audit §6, updated
with the CRO's later results.

- **CRO C-5 re-check** at 7f74e2c / `c3f24ad80b06` (`reports/risk/2026-11-25-v66-c5-recheck.md`): PARTIAL.
  - C-1, C-2 and C-5 PASS. C-3 accepted, with C-3r due before the first review.
  - C-4 NOT closed: a stale fill across bear days was accepted (F1).
  - Pre-switch fixes required: C-4r, N-1 (hermetic selftest), N-5 (bot intraday).
  - B-4 failed: gates written as the string `"false"` passed.
- **V6.6.2** at be74475 / `0b05757d0076`: lands C-4r, N-1, N-5, C-3r, part of B-4 (N-7), B-11 and N-10.
  - CRO verification (`reports/risk/2026-11-25-v66-2-fix-verification.md`): **PASS**, all six items,
    by running the code. One new condition, N-12.
- **V6.6.3** at afa3b37 / `d293a03f7dad`: fixes N-12 (old-format ledger files are upgraded with a
  backup; an unknown column is refused), N-17 and N-18.
  - CRO (`reports/risk/2026-11-25-v66-3-n12-verification.md`): **N-12 PASS. The code side of the
    switch to A is clear, with no conditions. Risk 76. B′ OFF.**
  - selftest 85/85 (also under -O); equivalence 0/85,120; ledger_check PASS;
    `baseline.json` byte-identical. Fingerprint in `strategy/v6.6/results/release_stamp.txt`.
- **Docs re-audit** (Ai 管理層, `reports/committee/2026-11-25-v66-2-docs-reaudit.md`):
  - All four HIGH findings from 11-24 are closed.
  - First pass: README PASS WITH CORRECTIONS (A-1 HIGH: C-6 understated) and release note PASS WITH
    CORRECTIONS.
  - After corrections (20b781d): diff-check **PASS**. README PASS, release note PASS.
- **Canonical switch conditions** (these supersede the open rows of the table above):
  1. CRO code verification — **DONE** (V6.6.3 / `d293a03f7dad`).
  2. On the Owner's PC: the .bat double-click shows a completed scan; selftest 85/85 → V2.
  3. `parity_check` passes → V3.
  4. V-1 contract note, then `lab.py --mode feecheck`: ALL and OOS net EV > 0. Otherwise S4: no
     trading at any cap.
  5. C-6 and C-7:
     - C-6: the swing account must be cash or margin-disabled with no debit, shown by a statement
       or a read-only pull. The account as read on 13 Nov (`INDIVIDUAL_MRGN`, USD −12.06) does not
       qualify. CRO, 5th escalation.
     - C-7: `account_hkd` = real net liquidation value, reconciled monthly; existing positions
       (2 AVGO) recorded with `ledger fill`.
  6. Docs re-audit corrections — **DONE**.

  V-1 and V-3 are pre-switch by the CEO's choice. That is stricter than CRO sign-off §6.1, where
  they are B′ gates.
- **Interim:** the Owner continues V6.4.2 **in paper only**. CRO N-10: acceptable only as paper;
  the instruction is deleted at the switch.
- **Owner decisions pending:**
  - N-11: under A, any S2 → no new entries until explained to the CRO.
  - N-13: a `--legacy` flag for positions recorded under C-7.
  - N-15: print a maximum limit price per signal.
  - CRO 7.6: were orders placed from the 6 or 28 Sep scans?
  - Telegram token revoke.
- **Open before the first forward review (CRO):**
  - N-20: a hand-edited file with no final newline loses its last row on the next append.
  - N-16: the as-of marker is inferred.
  - N-14: unscheduled NYSE closures.
  - N-6: per-row settings recording (also needed before B′).
- **Dissent carried:**
  - CRO N-9: net EV crosses zero at a fixed charge of about US$0.25–0.40 per side. This is an
    estimate from hypothetical fees; the Webull schedule has NOT been obtained.
  - Tom: 2-slot results are path-fragile. A one-bar ADX slip moves OOS CAGR from +2.6% to −0.6%.
- **Observation for the first forward review:** in the 2-slot book, E2 averages −1.03% (49 trades)
  and E1 +1.85% (86 trades), while E2 holds slot priority. Test slot priority on forward data only.
- **Status:** still OPEN. The code and docs gates are closed; the Owner's gates (2–5) are open.
  SPY has been below its MA200 since 19 Nov (722.29 vs 730.47 at the 23 Nov close), so the system
  would not trade in any case.

## Update 2026-11-25 (evening) — Owner decisions, V6.6.4/V6.6.5, Webull snapshot, CRO rulings (append-only)

Recorded by the CEO, standing in for 腦大裝草. Supersedes the "Owner decisions pending" line and
switch condition 1 in the previous update.

- **Owner decisions** (2026-11-25, in-session AskUserQuestion; the Owner's selections, verbatim):
  - Work to continue: "One-click PC check + fixes (Recommended), Refresh Webull account
    (read-only), Finish 6160.HK / MSFT research".
  - **N-11:** "Stop new entries (Recommended)". Any uncleared S2 stops new entries until the trade
    is explained to the CRO.
  - **N-13 and N-15:** "--legacy flag (N-13), Max limit price (N-15)".
  - To-do list format: "Cantonese checklist file". The file is `strategy/v6.6/電腦待辦清單.md`.
- **V6.6.4** (c25f5ab / `0eb54f8e5872`):
  - Implements N-11, N-13 and N-15, plus N-6, N-14, N-16, N-19, N-20 and N-21, and `pc_check.py`.
  - **CRO: PASS** (`reports/risk/2026-11-25-v66-4-verification.md`). N-15 was partial.
  - The CRO **amended C-8**: if the open is at or below the system stop, do not buy.
  - Risk score 76.
- **V6.6.5** (77c713e / `847d34621a5f`):
  - CRO items N-24, N-25, N-26 and N-28.
  - Audit X-1: the selftest was coupled to the account size; it now checks the Owner's settings,
    then tests on defaults. CD-1 and CD-2.
  - Author run: selftest 117/117; equivalence 0/85,120; ledger_check PASS; baseline unchanged.
  - **CRO verification of the V6.6.5 diff: PENDING.**
- **Webull read-only snapshot, 2026-11-25** (`reports/risk/2026-11-25-webull-readonly-snapshot.md`):
  - one margin account; USD −12.06, unchanged since 13 Nov;
  - net liquidation ≈ HK$4,497 (estimate);
  - AVGO 2 shares, ≈ 102% of NLV.
- **CRO rulings, 25 Nov:**
  - **G-1 NOT MET:** deadline 16:00 ET Thu 3 Dec. Cure the debit **and** turn margin off or convert
    to cash. If uncured, the CRO recommends selling AVGO before 9 Dec.
  - **G-2:** conditions unchanged:
    - AVGO ≤ 6.6% of LNW;
    - 老詹's stop;
    - a decision record;
    - no adds.

    Without LNW by the 3 Dec close, the CRO recommends exiting before 9 Dec. Risk score for the AVGO
    hold as it stands: 25.
  - **C-6 NOT MET.** The 24 Nov interim option no longer applies to V6.6.
  - **C-7:** HK$4,497 is not approved; it would be a different, untested system. The Owner chooses:
    - **(A)** a separate cash or margin-disabled account, holding only the swing sleeve, funded with
      ≥ HK$12,500 of settled cash, with `account_hkd` 10,000 and `switch_date` set on the day; or
    - **(B)** shadow-only.
  - **N-11 self-certification:** accepted. The CRO matches each clearance against a real
    `reports/risk/` file at every review. An unmatched clearance counts as a process breach, and the
    hold is treated as never lifted.
- **Docs audit of V6.6.4** (`reports/committee/2026-11-25-v66-4-docs-audit.md`):
  - checklist and README: PASS WITH CORRECTIONS; HIGH findings X-1 and Q-1;
  - release note: FAIL.
  - All corrections are applied in 77c713e; the release note is rewritten. **Auditor diff-check
    PENDING.**
- **Canonical switch conditions** (these supersede the previous list):
  1. CRO verifies the code: V6.6.4 PASS; **V6.6.5 diff pending**.
  2. V-2 on the Owner's PC.
  3. V-3.
  4. V-1, without S4 triggered.
  5. C-6 and C-7 per the 25 Nov ruling.
  6. The docs-audit diff-check.
- **Interim:** no real-money orders from V6.6 or V6.4.2. V6.4.2 is paper only; V6.6 is scan and log
  only.
- **Dissent carried:**
  - CRO N-27: limit-price entries are more conservative than the backtest. The lab takes 83 of the
    88 entries the new rule skips.
  - CRO: at a US$0.35 minimum fee per side, OOS net EV is about +0.008% per trade. This is an
    estimate; V-1 is the economic gate.

**Correction 2026-11-25 (CRO D-1; append-only, so the line above stays):**
- The G-1 line above ("Cure the debit **and** turn margin off or convert to cash. If uncured, the
  CRO recommends selling AVGO before 9 Dec") is ambiguous.
- Per the CRO's ruling, **only a USD debit still uncured at the 16:00 ET close on 3 Dec triggers
  the recommendation to sell AVGO before 9 Dec.**
- Turning margin off or converting to cash is required for the account to be eligible for V6.6
  (C-6). It is not a sell trigger.
- **V6.6.5 CRO verification:** PASS, no new code findings. Code side of the switch clear; risk 76;
  B′ OFF (`reports/risk/2026-11-25-v66-5-verification.md`). Switch condition 1 is therefore
  **DONE** for V6.6.5 / `847d34621a5f`.

**Update 2026-11-26:** the Owner reported that he had cleared all debt. A read-only re-pull
(snapshot addendum) confirms it: USD cash is +0.66, so the **G-1 debit is cured**. The account is
still `INDIVIDUAL_MRGN`, so **C-6 is not met** and the account is not eligible for V6.6. G-2 is
unchanged: LNW is still due by the 3 Dec close. The Owner also asked whether V6.6 can run long
term as a source of "some extra return" (not market-beating). An income study was commissioned
(`reports/quant/2026-11-26-v66-income-study.md`).

**Update 2026-11-26 (later): V6.6.6 → V6.6.7, and the income study answered.**
- **Owner question (verbatim):** "evaluate is it possible to run it long-term although it cannot beat the market I will take this as providing some extra return for my living".
- **Code:**
  - V6.6.6 (`cf41d84`, `943960c97a9b`) added the live entry rule and idle-cash interest to the lab. CRO: PASS, with N-29.
  - V6.6.7 (`a496ba4`, `fae5fa5a7403`) made the fee gate use the live rule (N-29) and applied Tom's F-2, F-3 and F-8. CRO: **PASS**.
  - Selftest 131, 9 mutants caught, baseline byte-identical. Scanner, ledger and bot are unchanged.
- **Result** (`reports/quant/2026-11-26-v66-income-study.md` v2; HK$12,500 capital, 10,000 base, 30% settled cash, rest in T-bills; backtest 2022-11-30 → 2026-11-23):
  - The account makes about HK$430–770 a year, mostly T-bill interest (about HK$440–470).
  - The system's extra over all-in-T-bills is −HK$168 to +HK$166 a year (fee × order type); P(trailing T-bills over 5 years) is 28–75%; t between −0.91 and +0.84.
  - At the CRO's US$0.35 estimate with cancel-at-open orders, net EV per trade is −0.066%, which is **S4**.
  - HK$100k does not fix it.
- **Verdict (CRO and CEO):** the system can run long-term as a small sleeve once C-6, V-1 and (A) are met. It is **not** a living-income source; the income is the T-bills.
- **CRO rulings** (`reports/risk/2026-11-26-v66-6-verification.md`):
  - **R-1:** T-bill / government money-market funds allowed in the C-7 (A) account as cash equivalents, with ≥ 30% of `account_hkd` held as settled cash. The T-bill ETF is never counted as settled cash.
  - **R-2:** another base needs Tom's rerun and CRO review. Adding more capital at a 10,000 base is allowed.
  - **R-3:** 12 months of living money outside any risk asset; sleeve ≤ 10% of LNW (≥ HK$125,000 at 12.5k, else (B)); no planned withdrawals.
  - **R-4:** text corrections, applied.
  - **F-3:** a DAY limit is allowed only with an attached stop (OTO / bracket); otherwise cancel at the open. `--tif` is declared before V-1, and S4 will not be re-tuned. N-30 (scanner and bot print the 26 Nov C-8 wording) is required before DAY can be used.
- **Recommendation (CRO and CEO): (B) shadow-only** until V-1 passes on the live rule and there are ≥ 6 months of ledger. The choice is the Owner's.
- **Dissent / caution carried:**
  - **Tom F-4:** larger bases trade a different, pricier set of names (only 11–31 trades shared with the 10k run); not a case for a bigger base.
  - **CRO:** the DAY pass at US$0.35 rests entirely on 46 intraday fills with no live evidence.
- **Lesson:** L-012.
- **Audit 2026-11-26** (`reports/committee/2026-11-26-v66-income-audit.md`): PASS WITH CORRECTIONS on the study, checklist and README; no HIGH findings.
  - **Main finding:** the CRO's "until N-30 lands, V-1 is judged with `--tif open`" clause had been dropped in all three documents, along with parts of C-8 and R-3. Every drop pointed toward permission. **L-009 recurred.**
  - **Corrections applied:** S-1 to S-7, K-1 to K-8 and RM-1 to RM-4. The README's stale 25 Nov debit line was also updated.
  - **Routed to 床狗:** when a CRO ruling carries an "until X lands" clause, grep every Owner file for the ruling's identifiers (here N-30 and `--tif`) and carry the clause wherever the ruling is restated.

**Update 2026-11-26 (evening): Owner decisions and V6.6.8.**
- **Owner (verbatim):** "Well margin is allowed I bear the risk of this while paper trading please find a way to tell me through messages in trading view or python daily scan. I got another account for paper trading."
  - Broker answers: (1) T-bill ETF withholding: "Yes there is"; (2) cash interest: "Yes in futu, no in webull"; (3) attached stop on a DAY limit: "No".
  - AskUserQuestion: messages via **both** Telegram (Python) and TradingView. Open check: yes, but "yahoo finance is not a good way to get information. Either get it from webull or trading view". C-6 still applies for real money: **"Yes"**.
- **Recorded:**
  - **Paper trading.** V6.6 is paper-traded in a separate paper account; this is in effect B1 (B) plus paper fills, and the CRO is asked how to record the fills.
  - **Margin.** Margin stays on the real Webull account by the Owner's choice ("I bear the risk"). The G-1 structural requirement (margin off) is waived by the Owner for that account; the debit itself was cured on 26 Nov. G-2 is unchanged: LNW is still due by the 3 Dec close for holding AVGO through the 9 Dec results.
  - **C-6** still gates any real-money V6.6 trade.
  - **F-3:** the broker cannot attach a stop, so **(a) cancel-at-open governs**; V-1 uses `--tif open`; **N-30 is dropped**.
  - **Cash:** idle cash stays at Futu (interest), per R-1.5. A T-bill ETF nets about 70% of the T-bill rate after withholding.
- **V6.6.8** (`6fed2fd`, fingerprint `11b86e31c9cd`):
  - `notify_v66.py`: after-close Telegram message from the validated scan;
  - `notify_v66.bat` and `schedule_v66.bat`: Task Scheduler, TUE–SAT 06:30 HKT;
  - the scanner now shows positions on bear days (a gap found while reading the code);
  - Pine: max limit price, a close alert, and an open-check alert on TradingView data.
  - **Tests:** selftest 147; 9 mutants caught; results byte-identical.
  - **Not testable in the cloud:** schtasks, Telegram delivery, Pine compilation, live alert timing.
- **Proposed rule, for CRO confirmation:** place only orders that appear on **both** the Telegram ① list and a TradingView close alert. If the limits differ, use the lower one. If the two disagree, don't place, and ask the AI.
- **Reviews of V6.6.8, 2026-11-26:**
  - **CRO:** PARTIAL, with N-31.
  - **CRO rulings:**
    - **R-5:** paper fills go in the main `ledger/` before `switch_date`, with a switch-day archive procedure. Real and paper fills never share `fills.csv`.
    - **R-6:** the two-source rule is approved with amendments. Telegram is authoritative; the broker's order status governs at the open; no order if the Owner cannot be at the open.
    - **R-7:** the margin waiver is recorded with the CRO's dissent. `leverage: none` still binds, so any negative cash is a breach to cure within 3 sessions. G-3 stands. Keeping USD cash ≥ US$10 is recommended.
  - **Tom:** VALIDATED WITH CONCERNS (F-1 to F-11).
  - **Audit:** PASS WITH CORRECTIONS (H-1, M-1 to M-7, L-1 to L-5).
  - **Correction to the line above** (append-only), audit M-7: "Cash" means that if a future dedicated swing account is at Futu and its cash rate is close to the T-bill rate, idle cash stays as cash. That account must be separate from the Futu account holding 6160/3416. Rate and tax treatment were not obtained.
  - **Audit M-6:** the margin decision is recorded as the Owner's override of the CRO's structural recommendation. The CRO's dissent stands.
- **V6.6.9** (fingerprint `2b7b62182068`) fixes:
  - N-31;
  - Tom F-2 to F-8 and F-11;
  - audit M-1 to M-5 and L-1.

  Selftest 153; mutants caught; results byte-identical. CRO diff verification pending.
- **CRO, V6.6.9: PASS** (`reports/risk/2026-11-26-v66-8-verification.md` §3).
  - **N-31 closed.** The CRO probed it on real bars: market-open and pre-market runs produce no list and no ledger write; after the close, a full list is written. He withdrew the interim header-date check.
  - **Order-rule wording confirmed:** order status governs at the open, and there is no order if the Owner is not at the screen.
  - **F-8 ruling, binding:** for E1, keep only the broker stop and never place a second sell for the same shares unless the broker links them as OCO. At the target, cancel the stop first and then sell; if the sale does not fill, re-place the stop at once. Without OCO, a second sell can short in a margin account, which breaches `leverage: none`.
  - **Deferred to Tom, before the first forward review:** measure lab vs executable from HK. A target touched overnight will be missed, and the day-10 exit happens in the HK evening. The variant to test is exiting at the next open.
- **Audit diff-check** (`reports/committee/2026-11-26-v66-8-audit.md` §4): PASS WITH CORRECTIONS. F-1 to F-8 applied: (B) wording per R-5; the A1 structural item marked as waived per R-7; R-7 summary in the README; Pine shares "never more than Telegram"; stale labels fixed.
- **2026-11-27/28: cloud tests the Owner chose** ("Is there any things that you can do in current for upgrading or testing the system?"). Code is unchanged throughout: fingerprint `2b7b62182068`, selftest 153.
  - **Health check** (`reports/quant/2026-11-27-v66-9-health-check.md`): mutation sweep went from 13/23 to 23/23 caught, with 10 cloud tests in `selftest_extra.py`. They were gaps in the tests, not bugs in the code. Golden margin is now 0.05.
  - **Robustness** (`reports/quant/2026-11-27-v66-robustness.md`, Tom PASS WITH CORRECTIONS, applied). At the CRO's estimated fee, 2022-11 to 2026-11:
    - the trading made about zero (−0.2%/yr);
    - the 0%-interest reserve cost about another 1.0%/yr;
    - net −1.2%/yr (−HK$168/yr) against plain T-bills, and the account was behind the T-bill line every day.
    - **Wording change:** do not call it an add-on; T-bills are the income. Recommendation (B), paper only, is unchanged.
  - **B′ gate B-7: MET WITH CONDITIONS** (CRO, `reports/risk/2026-11-28-b7-ruling.md`; inputs `reports/risk/2026-11-27-bprime-var.md` and `…-bprime-stress.md`).
    - The binding conditions on any future enablement are quoted in full in the ruling §3: V-a (amended), V-b, M-1, M-2 (amended), M-3 (amended), M-4 (amended), J-1 to J-4.
    - **B′ remains OFF.** This is not an enabling note. B′ still needs V-1, V-2, V-3 and the CRO's separate written approval.
    - **CRO view:** build nothing for B′ until A passes the fee test (V-1).
  - **Cloud shadow log** (`reports/quant/2026-11-27-shadow-log-setup.md`): built and tested. First record: 2026-11-25, bear.
    - Scheduled task `trig_01SyUEo4RbQgSLndoGEqjRxa` is **paused** at the Owner's choice until the Owner attaches the Webull connector.
  - **Owner rule, 2026-11-28:** no Wikipedia or other publicly editable sources (CLAUDE.md rule 5). The 2022-universe test moves to a primary source and waits on the Owner's approval.
- **2026-11-28: committee review "keep / keep with changes / retire V6.6"** (`reports/committee/2026-11-28-v66-keep-review-minutes.md`). Inputs: the robustness report, the HK execution test (Tom-reviewed: price effect about 0; slot timing −1.06 to −1.57%/yr vs T-bills), the health check, the B-7 ruling and the income study.
  - **Votes:** CIO RETIRE, Morris RETIRE, Math King RETIRE. CRO: KEEP WITH CHANGES, operational only (K-1 to K-7: no paper orders until the real fee V-1 is read by 2026-12-31; S4 → RETIRE). **The CRO vetoes no option** ("RETIRE now is also acceptable on risk grounds") and vetoes any rule change now and any real money before every gate.
  - **Chair's recommendation: RETIRE** (Q-3 terms). The CRO's fee-check PAUSE is offered as the Owner's alternative; the CRO's measured-fee argument is recorded as dissent.
  - **All agree:** no paper orders from now; revoke the leaked Telegram token whatever the outcome; no rule changes; no real money; the 2022-universe test is deferred; S4 → RETIRE automatically.
  - **Not affected:** AVGO G-2 (the 3 Dec close) and the 6160 conditions.
  - **Pending:** the Owner's decision. Nothing has changed yet.
  - **CRO ruling D-5 (2026-11-28):** under PAUSE (= KEEP WITH CHANGES, K-2), if no V-1 contract note has been read by 2026-12-31, V6.6 is RETIRED automatically on Q-3 terms on 2027-01-01, with no re-vote. A later note can only support re-activation (`reports/committee/2026-11-28-v66-keep-vote-cro.md`, addendum).
  - **Owner decision page** delivered: `reports/owner-summaries/2026-11-28-V6.6-決定.pdf`. Ai 管理層 PASS WITH CORRECTIONS (`reports/committee/2026-11-28-v66-decision-page-audit.md`, D-1 to D-5 applied).
- **Owner decision, 2026-11-28: KEEP AND DEVELOP V6.6.** The Owner answered the decision page with "Keep and develop it", and on what to upgrade, "Both" (the firm and V6.6): "continue to upgrade your system shouldn't be stopped".
  - **This is an Owner override** of the committee recommendation (RETIRE, 3 of 4) and of CRO K-7 ("no rule changes now"), under rule 2: the Owner is final authority.
  - **Dissent stands on record:** the CIO, Morris and Math King voted RETIRE; the CRO voted KEEP WITH CHANGES.
  - **Not overridden:**
    - the CRO's veto on any real money before every gate (V-1, V-2, V-3, C-6, C-7, R-3, written CRO sign-off);
    - read-only broker access;
    - the rule-change process: new fingerprint, Tom, CRO diff review, PC gates.
  - **No longer apply:** the PAUSE and RETIRE paths (K-2, K-3, D-5) and the decision page's "skip setup / no paper orders".
  - **Paper trading** may resume under the existing rules (R-5, R-6, C-8, F-8) once the leaked Telegram token is revoked (K-1 security item, still required).
  - **Development plan:** evidence first, with pass marks pre-registered before any run (`reports/quant/2026-11-28-v66-development-prereg.md`). Nothing is re-tuned to rescue a failed hypothesis.
- **2026-11-28: V-1 PASSED** (CRO, `reports/risk/2026-11-28-v1-ruling.md`).
  - **Evidence:** Webull HK, US stocks: US$0 commission, US$0 platform fee, regulatory fees in cents (`reports/risk/2026-11-28-v1-fee-evidence.md`, from the Owner's screenshots).
  - **Tom's fee check** (`reports/quant/2026-11-28-v1-feecheck.md`, 10.2 bp per side): EV +0.647% per trade, 130 trades; out of sample +1.147%. S4 is not triggered.
  - **It is not an edge:** HK-2 trails T-bills by 0.21%/yr, every CI includes 0, and the edge is gone at 13 bp per side.
  - **Binding before real money:** V1-a (the fee-detail page), V1-b (Messi's measured slippage, then a re-run), V1-c (Webull HK only), V1-d (a monthly check that the fees are still US$0).
  - **Changes to the K-conditions:** K-2 is discharged; K-6 is now a real-money gate.
  - **New README switch list:** 8 rows. Real money stays vetoed until all are met and the CRO signs in writing.
  - **DAY stop:** paper trading is allowed under D-1 to D-4 (re-place the stop every trading day before the open; one working sell; a missed stop is S2; the Owner acts every day a position is open). B′'s M-2 is NOT MET, so B′ stays OFF.
  - **Package:** the PC tests package is cleared, on condition that the doc updates and D-1 to D-4 travel with it.
  - **Pre-registration:** both sign-offs are in, and the CEO accepted all amendments. H1 is withdrawn; the verdict family is H3, H4, H5.
- **2026-11-28: V1-b MET as worded** (CRO, addendum to `reports/risk/2026-11-28-v1-ruling.md`; inputs `reports/execution/2026-11-28-slippage-estimate.md` and `reports/quant/2026-11-28-v1b-rerun.md`).
  - **At 10.8 bp per side all-in:** ALL +0.635% per trade, HK-2 +0.377% (−0.23%/yr vs T-bills).
  - **CRO stress at 14.2 bp:** ALL +0.567%, HK-2 +0.309% (−0.36%/yr). Still not an edge.
  - **New binding conditions:**
    - **V1-e:** the K-6 HK-2 control also runs at 14.2 bp, and can only veto.
    - **V1-f:** after 20 real fills, a mean cost above 10.8 bp means a re-run before the next entry; above 13 bp, CRO re-review.
  - **Pre-registration amendment 3 is fixed at 10.8 bp** and can only go up.
  - **Switch row 6** stays open: K-6 is pending the 2022 list. Real money: do not deploy.
  - **Doc follow-up:** V1-e and V1-f go into the README and checklist with the next Owner package (翻譯官, then the Ai 管理層 L-009 check). They bind only before real money.
- **2026-12-03: AVGO G-2 price check and CRO addendum** (`reports/risk/2026-12-03-avgo-price-check.md`, addendum by John, CRO). Asked by the Owner: "Check AVGO price at current to check need to change the action or not."
  - **Price** (Webull read-only, pulled 3 Dec 10:56 UTC): 2 Dec close US$340.36; earnings 2026-12-09 (unchanged).
  - **老詹's stop is filed** (`reports/technical/2026-12-03-avgo-close-stop.md`): a daily close below US$300.00 → sell all AVGO at the next US open; never lowered. **The CRO rules it VALID for G-2.** It applies to whatever AVGO is kept.
  - **The cap tightens to the tail formula** (CRO 17 Nov §5.2 item 4, left out of his 25 and 26 Nov restatements; "the omission is mine"): tail exit 300 × 0.85 = US$255; cap = 1% ÷ (1 − 255 ÷ close) = 3.99% at 340.36. **LNW needed = shares × (3 Dec close − 255) × 100.** At the 2 Dec close: 2 shares ≥ US$17,072; 1 share ≥ US$8,536. This supersedes the 6.6% figures (US$10,314 / 5,157; front page US$9,200 / 4,600).
  - **Binding mark:** the 3 Dec close (16:00 ET = 05:00 HKT 4 Dec). The cap is re-tested at every close up to the print; if over, reduce in the next session (last: 9 Dec, before the print).
  - **Options unchanged:** keep 2 / sell 1 / sell both. If LNW is not disclosed by the 3 Dec close, the CRO recommends exiting before the 9 Dec print. No adds. The Owner places every order.
  - **Still missing:** the Owner's LNW figure; the thesis in the Owner's words; **the Owner's written commitment to the US$300.00 stop, to be recorded here verbatim** (`stop_required` passes only then).
  - **Front page** (`strategy/v6.6/先睇我.pdf`) corrected with the replacement figures, per L-009.
- **2026-12-04: AVGO G-2 deadline passed with no LNW figure** (`reports/risk/2026-12-03-avgo-price-check.md`, section "4 Dec: the binding mark").
  - **Binding mark:** 3 Dec close US$344.08 (Webull read-only). Cap 3.86% of LNW. Keep 2 shares: LNW ≥ US$17,816. Keep 1 share: LNW ≥ US$8,908.
  - **Standing CRO recommendation** (addendum item 3): sell both before the 9 Dec print, because LNW was not disclosed by the 3 Dec close.
  - **If the Owner sends LNW later,** the cap is re-tested at every close up to the print; the last session to reduce is 9 Dec.
  - **Still missing:** the Owner's LNW, thesis, and verbatim commitment to the US$300.00 stop. The Owner places every order.
- **2026-12-04: CRO ruling on late LNW** (`reports/risk/2026-12-03-avgo-price-check.md`, "Addendum 2026-12-04 (AVGO late LNW) — John, CRO"). It replaces the CEO's earlier line on late disclosure.
  - **A late figure revives keep-1 / keep-2 only if it arrives before the 9 Dec US open (22:30 HKT),** together with the thesis in the Owner's words and the Owner's verbatim commitment to the US$300.00 stop. If any is missing: sell both before the print.
  - **The test** uses the last close before the figure arrives. The 3 Dec lines (US$17,816 / US$8,908) are the floor. Then the cap is re-tested at every close. No adds.
  - **Until all three arrive,** the CRO's recommendation to exit stands. The Owner places every order.
- **2026-12-04: AVGO SOLD by the Owner. G-2 is closed.** Verified through a Webull read-only order-history pull on 4 Dec.
  - **Fill:** SELL 2 AVGO, limit US$330.22, DAY order, filled 2026-12-04 10:19:23 UTC (18:19 HKT, pre-market).
  - **Realised:** (330.22 − 353.16) × 2 = **−US$45.88**, plus about US$0.04 in fees (estimate: the cash credited is US$660.40 against a gross of US$660.44).
  - **For the record, not as a lesson:** the same session traded at 317.68 intraday (−7.7%). The firm does not credit or blame the timing; one exit is not evidence.
  - **No longer needed:** the LNW / thesis / stop-commitment items for AVGO. The US$300.00 stop lapses with the position.
  - **Account after the sale** (read-only): no positions; USD cash 660.40, of which 660.42 is unsettled; **settled USD −0.02** until the sale settles. G-3 (no new position while the margin account shows a debit) applies until settled USD ≥ 0.
  - **Next:** the Owner asked to compare MRVL and AMD for a swing trade or a long-term holding. The pipeline is running; see that decision record when it is filed.
  - A `/post-mortem` on AVGO is available on request.
