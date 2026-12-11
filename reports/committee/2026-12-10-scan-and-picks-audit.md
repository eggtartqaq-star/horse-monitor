# Audit: 10 Dec model scan, value screen, INTU/MDT/WFC work

**Ai 管理層 (Dept 9) · written 2026-12-11.** Scope: the briefed files, plus the CRO pre-review and the 10 Dec closes.
**Limit:** I had no shell, so I ran neither `git show` nor the scripts. Commit order and times come from `.git/logs/HEAD`. I recomputed every figure by hand from the CSV and JSON files.

## Verdict: PASS WITH CORRECTIONS

I found no invented figures, and every number I recomputed matches. The gate is NO for all three names under every flag below, and the CRO has vetoed all three. Fixes 1–5 must be made before committee. Financials, moat, technicals and CRO: PASS.

## Claims checked

| Claim | Check | Result |
|---|---|---|
| SPY MA200 733.06; gap −1.13% | 200 closes, 25 Feb to 9 Dec; sum 146,611.10 | ✓ |
| SPY 10 Dec close (703.50) | same file | MA200 733.13; gap **−4.04%** |
| Screen scores: WFC 100, INTU 90, QCOM 80, CB/TMO 75, NKE 62.5 | ranked by hand | ✓, tie-break ✓ |
| Rule before data | 7f1058c at 18:03:43 UTC; snapshots 18:05–06; indicators 18:07 | ✓ |
| Universe 100 → 102 | snapshot_100 lacks only PLD and LIN, the last two listed; neither reaches the top 8 | consistent; diff not run |
| Central / buy-below: INTU 355.69/231.20 · MDT 84.5/59.15 · WFC 83.69/54.40 | val_model.py (INTU base 437.3; MDT base 85.9) | ✓ |
| 12% blended centrals | sensitivity rows | ~289 / 55 / ~66; buy-below 188/39/43 = CRO ✓ |
| Stops 265/88/75 | −6.8/−5.4/−5.5% on the 9 Dec close; −3.3/−2.6/−2.7% intraday | ✓ |

## Flags

1. **HIGH: discount rate.**
   - The CoE rests on Yahoo betas marked "page not opened": not a fetched source (Rule 5). This repeats a 4 Dec audit fix (use a Webull β with a stated window).
   - The report calls this "the 4 Dec convention", but 4 Dec used a fixed β of 1.5 (12%). The change is disclosed only in the anti-anchoring note.
   - The gate is unaffected, but buy-belows ($231/59/54 vs $188/39/43) and price scores (65/47/54 vs 53/30/43) are not.
   - "$296/$55/$62" are unblended model values, not centrals.
2. **MEDIUM: scan affordability error.** The tool's own `one_share_le_128usd` column is also True for ORCL (99.35) and CSCO (120.57).
3. **MEDIUM: anchoring.** INTU's central is $355.69; Webull's mean target, read first, is $356.21. R1–R8 were committed with the results (e4066f9), so "fixed before the first run" cannot be verified.
4. **MEDIUM: uneven one-off standard.** MDT passes the ROE filter only through the MiniMed gain. Ex-gain ROE is 9.4% in the financials and ~10.3% in the picks. MDT is kept on a non-GAAP 15×; OXY, at ~12× ex-gain, is dropped.
5. **LOW: screen.** The script implements part 1 for filters, ranking, ties and shortlist. Deviations not declared:
   - BRK-B was excluded for bad data, outside part 1's missing-data rule, while C's data error stayed a fail. No effect: no BRK-B indicators were pulled.
   - The pool sector mapping was not pre-specified. It is GICS-consistent, with no effect found.
   - The count correction edits part 1.
6. **LOW: scan labels.**
   - All 26 CSV rows say NOT A SIGNAL.
   - The report's table rows carry stops and targets without the label.
   - The no-edge and untested-64 caveats sit only at the end.
7. **LOW: sources.** No Wikipedia, editable site or tradingkey.com. Weak sources carry numbers:
   - Longbridge: QuickBooks +19%, the sole basis for "WIDE"; and QCOM's $5.32 drop reason.
   - TBVPS $44.46 is secondary (own estimate $44.54).
   - WFC's comps reach 3 peers only via C, whose EPS the screen rejected. Without C: central $88, buy-below $57, still NO.

## 10 Dec closes

Nothing changes:
- Margin of safety: INTU 21.5%, MDT −6.3%, WFC 8.2%. All NO.
- INTU's price score is now 64.
- WFC's 76.81 is below 老詹's 77.50 early warning. No stop is hit.

## Bias

- **Independence:** one model wrote five reports in 32 minutes from one Webull pack. Agreement is not corroboration.
- **Overlap:** MDT and WFC are both screen top-8 and scan NOT A SIGNAL rows. Both tools favour fallen stocks, so this is not two confirmations.
- **Dissent exists:** the moat report (INTU eroding), technicals (INTU 30) and the CRO veto.
- **Advice:** no report gives any. "Central (target)", "Value picks" and "Buy-below" may read as advice once translated.

## Required fixes

1. **Valuation:**
   - Show own-β and 12% columns, with the 12% buy-below binding (CRO §5).
   - Describe the method as "4 Dec formula, own β replaces house β 1.5".
   - Tag the betas "unverified, not fetched".
   - State the 12% centrals: $289 / $55 / $66. The CIO rules on the method.
2. **Scan §3:** "only WFC, MDT, ORCL ⚠️, CSCO, CMCSA and T on the trading path can buy one share."
3. **Valuation:** add "INTU central is $0.52 from the consensus mean, read before the rules; the rules were not committed separately."
4. **Picks:** one one-off standard for all 8; one MDT ex-gain ROE.
5. **Screen part 2:** list BRK-B as a deviation; move the count correction out of part 1.
6. **Labels:**
   - Scan: NOT A SIGNAL on every row, with the caveats under the table.
   - Valuation: "Central (target)" becomes "Central fair value".

**For 床狗:** two failures recur. Betas taken from unopened extracts (second time); "fixed before run" claimed without a commit.

*Audit of arguments, not a forecast. Not financial advice.*
