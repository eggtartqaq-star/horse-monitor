# V6.6 development: pre-registration of hypotheses and pass marks (2026-11-28)

**Why this file exists.**
- The Owner decided on 28 Nov to KEEP AND DEVELOP V6.6, overriding the committee's RETIRE recommendation (decision record, 28 Nov entry).
- Everything tested so far (2022-11 → 2026-11) found no edge after costs, and the same data has been looked at many times.
- To keep "development" from turning into fitting the past, **the hypotheses, tests and pass marks below are fixed before any of them is run.** The git history of this file is the proof. After sign-off, changes are made only by dated addendum, never by editing the marks.

**Author:** CEO (皮褸黃). **Sign-off on the pass marks (required before any run):** Math King (overfitting) and John (CRO); see §5.

## 1. Common rules (apply to every hypothesis)

- **Control:** the current live configuration (`robustness_v66.live_cfg`), run in the same script on the same data. It is reported next to every variant.
- **Execution basis:** HK-2 (`hk_exec_v66.py`: time exits and E1 target at the next open; a slot is freed only when sold), unless the hypothesis is about execution (H4).
- **Fee:** the pass/fail decision uses the **real fee from the Owner's contract note (V-1)**. Until it arrives, results at real35 (US$0.35 + 10 bp, estimate) and webull0 (no minimum + 10 bp) are reported **as brackets only, with no verdict**.
- **Primary metric:** net CAGR minus plain T-bill CAGR on the same capital (`robustness_v66.excess_cagr`), full period.
- **Pass mark: all of these** at the real fee:
  - **P1:** full-period excess > 0.
  - **P2:** excess > 0 in **at least 5 of 7** non-overlapping half-year windows (2023H1 … 2026H1). A strategy with an edge should win most halves, not one lucky year.
  - **P3:** holds on the **2022-fixed universe**: the S&P 100 per the iShares S&P 100 ETF (OEF) N-PORT filing for early 2022 (SEC EDGAR; no Wikipedia), on Webull bars. Full-period excess > 0. Names that cannot be priced are listed, with the bias they leave.
  - **P4:** the worst drawdown is no worse than −10% (the monthly breaker size), and no single month is worse than −5%.
- **No tuning:** every V6.4.2 threshold stays fixed (score minimums, R, ATR multiples, hold days, caps). No parameter sweeps; no picking the best of several variants. Each hypothesis is run once, as written. A failed hypothesis is reported as failed and not re-tried in another form.
- **Multiple testing:** five hypotheses are tested, so some could pass by luck. P3 is the main guard, a different set of names. Anything that passes is still only a **candidate**: it then needs forward evidence (shadow log plus paper) before any real-money gate.
- **Real money:** unchanged. The CRO's veto stands until V-1, V-2, V-3, C-6, C-7 and R-3 are met and he signs in writing. Nothing in this file changes that.

## 2. Hypotheses

| # | Hypothesis | Change tested | Kind | Owner fact needed |
|---|---|---|---|---|
| **H1** | Fee drag shrinks with account size | Sizing base HK$20,000 and HK$40,000 (capital HK$25,000 / HK$50,000, the C-7 ratio), vs the current HK$10,000. Same rules. | Account size, not a rule change. R-3: the sleeve must be ≤ 10% of LNW. | Real fee; LNW |
| **H2** | The reserve's 0% interest is most of the gap | The HK$3,000 settled reserve earns the T-bill rate (a cash account paying about T-bill), vs 0% today. Same rules. | Account choice, not a rule change | Whether a cash account pays near the T-bill rate, and its rate |
| **H3** | Engine 2 adds no value | Engine 1 only (`engines=("E1",)`) | **Rule change** | Real fee |
| **H4** | Slot counting from Hong Kong | A position due to be sold at the next open does not block that night's slot (Tom's HK-2-slot) | **Rule change** (scanner) | Real fee |
| **H5** | The hindsight list is the problem | Replace the 38-name list with the 2022-fixed S&P 100 list. Sizing decides what is affordable, as now. | **Rule change** (universe) | Real fee; Owner's environment edit for SEC |

**Notes:**
- **H1 and H2 need no rule change.** If they pass, they are account decisions for the Owner, gated by R-3 and C-7.
- **H1 is checked on both** the 38 names and the 2022 list (P3).
- **H5 has no separate holdout:** its universe *is* the P3 universe. A pass on H5 is therefore only a candidate for forward testing, never evidence on its own.
- **Combinations:** only H2 may be combined with another hypothesis (H2 + H1, H2 + H3 …), because it is an account choice. No combination of rule changes is tested.

## 3. Tools and checks

- **Research script:** `strategy/v6.6/dev_v66.py`. It reuses `hk_exec_v66.make_simulate`, `robustness_v66.live_cfg` and `excess_cagr`, and `income_study.load`. A guard reproduces `lab.trade_hash` for the control. `lab.py` and every core file are unchanged; the fingerprint stays `2b7b62182068`.
- **Reviews:** Tom reviews every run. Math King writes a short overfitting note on any pass. The CRO reviews the risk on any pass.
- **Order:**
  1. H1/H2 brackets now, at the estimated fees, with no verdict;
  2. pass/fail once V-1 arrives;
  3. H3/H4 likewise;
  4. H5 and every P3 check once the 2022 list exists.

## 4. What happens next

- **Any hypothesis that passes P1–P4:**
  - becomes a V6.7 candidate: core change, new fingerprint, selftest additions, CRO diff review, Ai 管理層 audit;
  - then the Owner's PC gates (V-2/V-3);
  - then forward shadow and paper evidence, before any real-money gate.
- **If all five fail:** the firm reports that plainly, and recommends returning to the committee's RETIRE recommendation. The Owner decides.

## 5. Sign-off (pass marks fixed before any run)

*(Math King and John append their sign-off, or their requested amendments, below. The CEO decides on any amendment before the runs, and records it here.)*

### Math King, 2026-11-28

**SIGNED WITH AMENDMENTS.** Short answers: P1–P4 are too loose. Under zero edge, P1 and P2 together pass about 21% of runs (MK calc on synthetic noise; monthly sd 0.77%, derived from the robustness report's "t = −0.91 over 49 months"). P3 shares the period and many names, so it is not independent. P4 does not bind at this size (worst −3.49%). "5 of 7" is a weak sign test. H5 needs its own guard. A significance gate and a trade floor are missing.

1. **Family closed:** the verdict tests are H1, H3, H4 and H5 (m = 4). H1 is one test and passes only if both sizes pass. H2 and every combination are account arithmetic, not tests (A2). The "H2 + H3 …" list in §2 is closed. No other run is cited as evidence.
2. **Account facts are inputs:** before any verdict run, the Owner names in writing the account he will use, which fixes the fee schedule and the reserve rate (0% unless documented). Control and variants use the same facts. H2's effect is reported as arithmetic and cannot move a rule change from fail to pass. Changing account afterwards is a new registration.
3. **V-1 is in** (US$0 commission, no minimum; `reports/risk/2026-11-28-v1-fee-evidence.md`): cost per side = V-1 regulatory fee (about 0.2 bp) + Messi's written slippage estimate (10 bp until he issues one). Each verdict runs once at that cost: no brackets, no breakeven-fee search.
4. **H1:** with no minimum fee, H1's stated mechanism is gone. Any gain can only come from affordability (NVDA, AVGO, META, LLY become buyable on the hindsight list). I recommend withdrawing H1 before any run (then m = 3). If it is kept, it is judged on the 2022 list only.
5. **Already seen:** H4 is Tom's HK-2-slot (−1.06%/yr at real35, with HK-2-slot minus Lab of +0.11 to +0.15 pp; HK-execution report). H3's E1 +US$81 / E2 −US$82 split is in the robustness report. Their 38-name runs are descriptive only, and the verdict rests on the 2022-list run. Tom's V-1 check carries the Lab and HK-2 control rows only; any H1–H5 row in it is declared seen.
6. **P5 (new):** on the 2022-list run, the one-sided p-value for mean monthly excess > 0 (Newey–West SE, 3 lags, to cover the 60-day holds) passes Holm at family α = 0.05 (smallest p ≤ 0.05/m). Also report the deflated Sharpe with N = rows of `strategy/v6.6/results/trials.csv` (every variant run on 2022-11 → 2026-11 data, filled before the first run). DSR is disclosed, not gated, because the spread of trial Sharpes on 4 years is itself too noisy.
7. **Power, stated now:** P5 needs about +2.8 to +3.0%/yr excess (annual SE ≈ 1.33%). That exceeds the system's entire gross trading return (≈ 1.8%/yr: US$117.1 over 4 years on HK$12,500 at 7.8; MK calc). Pass chance: ≈ 24% at a true +2%/yr, ≈ 7% at +1%/yr. Expected result: all fail P5. That is the data's lack of power, and it is not grounds for a retry or a relaxed mark.
8. **P2 stays at 5 of 7** as a consistency check, not a guard. Under zero edge it passes 23% of runs, and 43% at +1%/yr; 6 of 7 would cut the latter to 17%. Each half is measured from the previous half's last close. Dec 2022 and Jul–Nov 2026 count in P1 only. A half with excess ≤ 0, or fewer than 5 entries, is not a win.
9. **P3 needs new names:** in the same 2022-list run, net completed-trade P&L must be > 0 over ≥ 30 trades on names outside the 38, and the overlap share is reported. For H5 this is its only partial holdout, so H5 cannot pass without it.
10. **Trade floor:** each verdict run needs ≥ 100 completed trades (the firm's 100-trade threshold, decision record "Review dates"). Fewer is "not evaluable" and counts as a fail.
11. **Concentration:** P1 must still hold with the best single ticker's completed-trade P&L removed from final equity. In the base case INTC made +US$51.0 against a trading total of −US$0.3.
12. **One look at the 2022 list:** before any run, commit the list (OEF N-PORT accession number), extend `SPLITS` to every name from issuer or exchange records, and repeat Tom's check for unadjusted price steps. Then run every verdict in one batch and commit the outputs before writing the report. No exploratory run on the list.
13. **P4 defined:** absolute drawdown of whole-account equity at daily closes, and calendar-month returns. Drawdown against the T-bill line is also reported. P4 is a risk check, not an overfitting guard.
14. **H5 and addenda:** a pass on H5 is evidence about the baseline, not a development gain. It is a live rule only once the live universe is fixed as "S&P 100 per the latest OEF N-PORT, refreshed on a set annual date". No addendum may loosen any mark once a verdict run exists.

### CRO John, 2026-11-28

**SIGNED WITH AMENDMENTS.** I endorse Math King's 1–14 in full, including **withdrawing H1** (4) and the **P5 Holm gate** (6, 7). A stricter gate can only keep a false positive away from real money, and "all fail P5" is an acceptable answer. H1's only remaining mechanism, affordability of NVDA, AVGO, META and LLY, adds to the AI complex on a book that already holds AVGO. My amendments are risk amendments, binding before any run:

1. **P4 is right as a ceiling, but it is not a test at this size.**
   - −10% / −5% stands; the law is `max_drawdown: 0.20`, and −10% is half of it. Correct the label: −10% is the monthly *realized-loss* breaker (`config_v66.py:29`, C-10), not a peak-to-trough limit.
   - It cannot bind here: the control's worst drawdown is −3.10% and its worst month −0.82% (HK-2 at the V-1 fee, `reports/quant/2026-11-28-v1-feecheck.md` §2). **Add P4b:** worst drawdown no more than 2.0 pp worse, and worst month no more than 1.0 pp worse, than the control printed beside it.
   - P4 and P4b apply to every verdict run, the 2022 list included. Breaker trips are reported.
2. **H1, if the CEO keeps it against MK-4.**
   - R-3 is quoted in full, not summarised (L-009): "12 months of living money outside any risk asset; sleeve ≤ 10% of LNW (≥ HK$125,000 at 12.5k, else (B)); no planned withdrawals." So LNW ≥ HK$250,000 for HK$25,000 and ≥ HK$500,000 for HK$50,000, shown by a dated statement or a read-only pull, never by a declaration.
   - C-7 (A) at that base: a separate cash or margin-disabled account, holding only the sleeve, with settled cash ≥ base ÷ 0.8, `account_hkd` = base, reconciled monthly.
   - A pass licenses only the base that passed (R-2). Report the AI-complex share of position-days against the control (Tom F-4).
3. **H2 is consistent with R-1 and C-7 (A) only if** interest is paid on the settled cash itself, in an account with its own account number, separate from the 6160/3416 Futu account, and cash or margin-disabled (C-6).
   - The rate used is the account's documented rate on the currency held, net of tax (MK-2). Interest earned through a fund sweep is a cash equivalent: it is not settled cash and does not count towards R-1's 30%.
   - Webull pays no cash interest (Owner, 26 Nov), so H2 implies another broker. V-1 covers Webull HK only, so that broker's own contract note is needed before its run.
4. **H4: the extra risk.** Entries are cancelled at the open (F-3), and the F-8 sale is manual (stop cancelled, then a sale after the open). So the freed-slot buy fills *before* the sale. Every such night carries 3 positions until the sale fills, and stays at 3 if the sale fails.
   - The run funds that buy from settled cash without the pending sale's proceeds, with R-1's reserve intact, and skips the buy otherwise. It reports the number of such nights, the peak exposure and the summed open risk.
   - Before candidate status, Mario stresses a 3-position overnight gap against the −10% breaker and the 20% budget.
   - As V6.7, the bot prints that entry as conditional, and a failed sale is an S2 reported the same day.
5. **Real money:** no pass here changes it. The gates are in `reports/risk/2026-11-28-v1-ruling.md` §2.

**Binding under KEEP** (paper only; quoted or pointed to, not summarised):
- **K-1**, quoted in full: "Revoke and regenerate the Telegram token before the next scheduled run. Until then, the Windows task stays disabled." Paper resumes only after K-1, and after D-1 to D-4 (v1-ruling §3) reach the Owner.
- **K-2 is discharged:** V-1 was read on 28 Nov (v1-ruling §1). K-3 and D-5 no longer apply (Owner override). README S4 still bars real money if a later fee or a measured cost triggers it.
- **K-4 and K-5** stand in full: `reports/committee/2026-11-28-v66-keep-vote-cro.md` lines 19–20.
- **K-6 is now live**, because V-1 passed: the 2022-universe run is a real-money gate (v1-ruling §2).
- **K-7** is replaced for development by this registration. Live rules stay V6.6.9 / `2b7b62182068`, B′ stays OFF and MOC stays withdrawn. Any change needs a new fingerprint, Tom, my diff review and new gates.
- **R-5, R-6, C-8, C-9** (with the DAY-stop practice D-1 to D-4), **C-10, F-8, N-11 and R-7** apply to paper in full.

### CEO decision on the amendments, 2026-11-28

**Accepted in full:** Math King's amendments 1–14 and the CRO's amendments, including P4b and the conditions on H1, H2 and H4 (the 3-position funding rule and Mario's 3-position gap stress).
- **H1 is withdrawn.** V-1 shows no minimum fee, so its mechanism is gone.
- **The verdict family is H3, H4 and H5 (m = 3).** H2 is reported as account arithmetic only.
- **No verdict run happens until** the 2022 list is committed, with its accession number, its SPLITS extension and Tom's price-step check (amendment 12). The real-cost input per side is the V-1 regulatory fee plus Messi's written slippage estimate (amendment 3; CRO V1-b).
- **Expected outcome, stated now (amendment 7):** given the data's power, all hypotheses will probably fail P5. That will be reported as it is, without a retry.

**The marks are now fixed.** No addendum may loosen them once a verdict run exists.

### Addendum 1 (CEO, 2026-11-28): H7, a combined V6.7 candidate. Added before any verdict run; awaiting sign-off.

**Why:** the Owner asked whether the failure lies in the rules, and approved adding a V6.7 candidate. The diagnosis is in `reports/quant/2026-11-28-v66-diagnosis.md`; it is descriptive, on already-seen data, and is not evidence.
- Engine 2's every-signal edge sits almost entirely in the 10 hindsight risers: +3.49%/trade, against +0.31% on the other names.
- The account's size rule keeps only the affordable names.

**Owner fact (28 Nov):** Webull HK allows **whole US shares only**. A fractional-share hypothesis (H6 in the diagnosis) is therefore **not registered**.

**H7: "V6.7 candidate".** One run, judged as a single hypothesis:
- **Engine 1 only** (`engines=("E1",)`). Engine 2 is off.
- **Universe fixed by rule:** the S&P 100 constituents per the OEF N-PORT filing for early 2022 (the same list as P3 and H5). It would be refreshed once a year when live (amendment 14).
- **Everything else unchanged:** whole shares; 10% notional cap on the HK$10,000 base; 2 slots; 1% risk; HK-2 execution basis; real cost per amendment 3.

**How H7 is judged:**
- It must pass **every** mark in §1 and §5 (P1, P2, P3/amendment 9, P4/P4b, P5, the 100-trade floor, the best-ticker check) **on the 2022 list only**.
- Its 38-name result is descriptive only, already seen through H3.

**The family** becomes H3, H4, H5 and H7 (m = 4). Holm therefore gets stricter, not looser. No mark is changed.

**Larger base:** with whole shares, affordability can only improve through a larger sizing base. Any such test is re-registered by a further addendum, signed before running, and only after the Owner's dated LNW meets the CRO's condition (≥ HK$250,000 or ≥ HK$500,000).

**Sign-off:** Math King and the CRO append below.

### CRO John, addendum 1 (2026-11-28)

**SIGNED WITH AMENDMENTS** (risk only; no mark is loosened). H7 is cap A only: B′ is an E2 exception and cannot apply. No combination with H4 is allowed. My H2 and larger-base conditions carry over unchanged.
1. **Sector clustering.** Dip-buys arrive together in a sell-off, and whole shares at ≤ US$128.21 tilt the 2022 list toward a few sectors. Report position-days by GICS sector, the nights with both slots in one sector, and the number of distinct names traded. If more than 35% of position-days fall in one sector (`max_sector`), I review before candidate status.
2. **Gaps through the stop.** Report the losses beyond 1R (count, and the worst in R and in % of base) against the control. Also report trades held over an earnings date where dates are on file; the lab has no earnings guard. Before candidate status, Mario stresses a two-position, same-sector overnight gap against the −10% breaker and the 20% budget.
3. **Holding period and workload.** E1 exits are mostly day-10 sales at the next open, done by hand under F-8, with DAY stops re-placed daily (D-1 to D-4). Report exits per month and the share of trading days that need an action from the Owner. That workload is part of the candidate review.
4. **Universe refresh (when live).** A name that leaves the list while held gets no new entries and runs to its normal exit. A pass is a candidate only: it still needs the V6.7 gates, forward evidence, and every real-money gate in `reports/risk/2026-11-28-v1-ruling.md` §2.

### Math King, addendum 1 (2026-11-28)

**SIGNED WITH AMENDMENTS (A1-1 to A1-4).** A combination is acceptable here for two reasons. First, it is registered before any verdict run. Second, it adds no new run: under my amendment 5, H3 is already judged on the 2022 list, and H7's configuration (E1 only, 2022 list, whole shares, 10% cap, 2 slots, HK-2, amendment-3 cost) is that same run. §2's "no combination of rule changes" still bars any other pairing (for example E1 + H4 slots).
- **A1-1. One run, counted once.** H3 (2022-list verdict) and H7 are the same simulation. It is run once, has one p-value, and counts once in Holm, so m = 3 (H3/H7, H4, H5). Keeping m = 4 is conservative and also acceptable. In either case, one result is never reported as two passes.
- **A1-2. Control on the 2022 list:** for P4b and the side-by-side report, the control is `live_cfg` on the 2022 list, i.e. the H5 run from the same batch.
- **A1-3. No rescue at the trade floor:** E1 took 81 account trades on the 38 names with E2 present (diagnosis §2). If H7 has fewer than 100 completed trades, it is "not evaluable" and counts as a fail (amendment 10). No re-run with more slots, a higher cap or a longer window.
- **A1-4. Tested ≠ live:** the run tests the 2022-fixed list. The annual refresh is untested, and any V6.7 candidate document and the shadow log label it so.
- The diagnosis's "affordable E1 +0.75%, t 1.5" is on seen names. Amendment 9 (≥ 30 trades on names outside the 38, P&L > 0) is therefore the binding guard for H7.

### CEO decision on addendum 1, 2026-11-28

**Accepted:** the CRO's addendum-1 amendments and Math King's A1-1 to A1-4.
- **H3 and H7 are one simulation** (E1 only on the 2022 list): one p-value, counted once in Holm.
- **The CEO keeps m = 4 for the Holm correction** (Math King's conservative option).
- **The control** is `live_cfg` on the 2022 list, i.e. the H5 run from the same batch.
- **The marks are now fixed for every hypothesis.** The only remaining blockers are: the 2022 list (the Owner's environment edit for SEC EDGAR), the SPLITS extension and price-step check (amendment 12), and Messi's slippage estimate (amendment 3 / V1-b).

### Addendum 2 (CEO, 2026-12-29): H8, more and bigger positions. Added before any verdict run; awaiting sign-off.

**Why:** on 29 Dec the Owner asked to replace the 38 stocks with stocks from every industry and to hold **more positions and bigger ones**. The wider stock list is already H5. This adds the second part.

**H8: "three holdings, 20% each".** One run, judged as a single hypothesis:
- `live_cfg` with 3 positions instead of 2, and a position cap of 20% of the sizing base instead of 10%. The 1% risk rule, the stops, the 30% settled-cash reserve, whole shares and every other rule stay as they are.
- **Universe:** the same 2022-fixed S&P 100 list as H5, in the same batch.
- **Kind:** a rule change (position cap and number of positions). Live rules stay V6.6.9 / `2b7b62182068`.

**Already seen on the 38 names** (`strategy/v6.6/results/caps.csv`, webull0 cost, `bt` path, with the older 1% re-compute entry rule and in-session exits, so not today's live rules; descriptive only):

| | Full period: trades, return a year, worst drop | Before 2025: return a year |
|---|---|---|
| 2 × 10% (today) | 135, +2.21%, −4.49% | +1.82% |
| 3 × 20% (H8) | 196, +5.21%, −8.01% | +2.10% |

The average trade before 2025 was +0.78% at 2 × 10% and −0.04% at 3 × 20%.

**How H8 is judged:**
- Every existing mark applies unchanged: P1 to P5, P4b, the 100-trade floor, the 30 trades on new names, and the best-ticker check.
- **P4b may well fail it on size alone.** On the 38 names its worst drop was 3.5 points deeper than the control, and P4b allows 2.0. That mark is not loosened.
- To separate edge from size, the report also prints the average net return per trade and the return divided by the worst drop, next to the control. These are descriptive.
- No other size or number of positions is run.

**The family** becomes H3, H4, H5, H7 and H8 (m = 5). Holm gets stricter, not looser.
**The control** is `live_cfg` on the 2022 list, i.e. the H5 run from the same batch (as in A1-2).
**Numbering:** H6 was used in the diagnosis for fractional shares and stays unregistered.

### CRO John, addendum 2 (2026-12-29)

**SIGNED WITH AMENDMENTS** (research only; no mark loosened).
1. **The 20% cap stays vetoed for live use** (`reports/risk/2026-11-24-swing-notional-cap-cro.md` §4, option F). A pass does not lift that. The code that refuses 20% or three positions stays.
2. **P4 and P4b apply unchanged**, against the H5 run. Failing on size alone is still a fail.
3. **Cash:** a 30% reserve cannot fund three 20% positions (60%). H8 reserves 70% (R-1's sum: positions plus 10%). Buys not covered by settled cash are skipped and counted.
4. **Three open at once:** planned risk can reach 3% of the base (2% today). The worst pair gap on the 38 names (−24.1%) costs 9.6% at this size; a third such gap (assumed) makes 14.5%, past the −10% breaker overnight. Report peak open risk, nights with three open, and nights with two or three in one sector. Addendum-1 items 1–3 apply. Mario stresses a three-position, same-sector gap before candidate status.
5. **Limits:** `config/risk-limits.yaml` is unchanged. R-3 (sleeve ≤ 10% of LNW) needs HK$125,000; latest estimate: about HK$48,600.
6. **Beyond research:** my written ruling on the veto (forward data plus Mario's stress), the V6.7 gates, `reports/risk/2026-11-28-v1-ruling.md` §2, and QE-2, QE-3 and NR-3 as written.

**H4 funding (CRO, 29 Dec 2026):** H4 holds a 40% settled-cash reserve: three 10% positions plus R-1's 10% buffer. Positions due for sale and unsettled sales count as used, at cost. A buy that does not fit, or would make a fourth position before the sales fill, is skipped and counted. The control stays at 30%. No mark changes.

### Math King, addendum 2 (2026-12-29)

**SIGNED WITH AMENDMENTS (A2-1 to A2-4).** No mark is loosened. The CRO's 70% reserve is accepted.
- **A2-1. Holm:** H3/H7 has one p-value. The four p-values must meet 0.01, 0.0125, 0.0167 and 0.025, smallest first, stopping at the first miss. All use Student's *t* (*N* − 1), not the normal in `dev_v66.py`.
- **A2-2. Three changes, not two:** the 20% cap also lifts the highest affordable share price from US$128.21 to US$256.41. Report P&L on entries above US$128.21 separately.
- **A2-3. Size is not edge:** if H8 passes, the control fails, and H8's net return per trade is not above the control's, it is a size effect, not a candidate.
- **A2-4. No rescue:** no other size, slot count or reserve is run after a fail.
- **Power (estimate, assuming swings 1.8 times the control's):** P5 needs about +5.7% a year. Expected result: fail.

### CEO decision on addendum 2, 2026-12-29

**Accepted:** the CRO's addendum-2 amendments, the H4 funding rule and Math King's A2-1 to A2-4. The 70% reserve replaces the 30% in the H8 definition above; the control stays at 30%. H8 was signed before any verdict run. The remaining blocker is the 2022 list.
