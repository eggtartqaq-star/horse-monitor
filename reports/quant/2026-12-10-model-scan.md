# V6.6 research scan, 102 names: tool check and result (2026-12-10)

**By:** Tom (Backtesting), independent rerun. **Data:** Webull read-only daily bars, pulled 10 Dec, last bar 9 Dec. **Fingerprint** `2b7b62182068`, unchanged.

## Verdict

**The tool is VALIDATED WITH CONCERNS, for research use only.** It matched the daily scanner on all 91 test dates. There are two concerns: a blind spot in its self-audit, and a stricter history rule (§4). **The model itself is not validated** (see Caveats).

## 1. SPY gate, 9 Dec

- The MA200 is the average of the 200 closes from 25 Feb to 9 Dec: **733.06**.
- SPY closed at **724.75**, so the gap is (724.75 − 733.06) ÷ 733.06 = **−1.13%**. **The gate is closed.**
- The gate has flipped three times since 18 Nov.

## 2. Output A: real signals

**None.** There are 0 signals on 102 names.

## 3. Output B: NOT A SIGNAL

These are the rules with the gate forced open: 26 rows on 19 names. **NOT A SIGNAL. The gate is closed.**

- **E1 (buy-the-dip):** the stock is not trending and has fallen. The model bets on a bounce to a set target within 10 days.
- **E2 (trend):** the stock is in a strong uptrend. The model rides it with a stop that only rises.
- **Paths:** "bt" is the trading path; for E2 it also needs a new 20-day high that day. "scan" is the old rule and is logged only.

**Every row below is NOT A SIGNAL: the SPY gate is closed. The model has no proven edge, and the 64 added names were never tested with it.**

| Name | Pool | Engine | Path | Score | Close | Stop (−%) | Target (R) |
|---|---|---|---|---|---|---|---|
| TSLA | yes | E1 | bt | 0.750 | 349.02 | 309.21 (11.4) | 430.50 (2.05) |
| ADBE | yes | E1 | bt | 0.615 | 208.10 | 190.29 (8.6) | 272.10 (3.59) |
| WFC | no | E1 | bt | 0.565 | 79.37 | 75.29 (5.1) | 89.19 (2.41) |
| MDT | no | E1 | bt | 0.680 | 93.00 | 88.23 (5.1) | 106.20 (2.77) |
| ISRG | no | E1 | bt | 0.575 | 412.63 | 384.90 (6.7) | 485.85 (2.64) |
| ORCL ⚠️ | no | E1 | bt | 0.590 | 99.35 | 85.47 (14.0) | 153.03 (3.87) |
| T | no | E1 | bt+scan | 0.730 | 22.33 | 21.07 (5.6) | 26.54 (3.33) |
| V | yes | E2 | bt+scan | 0.810 | 439.72 | 415.16 (5.6) | — |
| SPGI | no | E2 | bt+scan | 0.880 | 474.97 | 443.54 (6.6) | — |
| CSCO | no | E2 | bt+scan | 0.730 | 120.57 | 107.28 (11.0) | — |
| IBM | no | E2 | bt+scan | 0.863 | 283.59 | 254.89 (10.1) | — |
| DIS | no | E2 | bt+scan | 0.910 | 133.17 | 124.99 (6.1) | — |
| CMCSA | no | E2 | bt+scan | 0.875 | 27.17 | 24.64 (9.3) | — |
| MA | yes | E2 | scan | 0.710 | 676.70 | 637.78 (5.8) | — |
| COST | yes | E2 | scan | 0.710 | 1081.25 | 1027.38 (5.0) | — |
| MCD | yes | E2 | scan | 0.685 | 282.30 | 266.17 (5.7) | — |
| AMGN | no | E2 | scan | 0.735 | 481.92 | 446.08 (7.4) | — |
| PG | no | E2 | scan | 0.772 | 176.53 | 168.47 (4.6) | — |
| MMM | no | E2 | scan | 0.672 | 192.73 | 180.71 (6.2) | — |

- All 19 pass the guardrails only because the earnings check is off.
- ⚠️ means speculative: ORCL's 6-month high is at least twice its low.
- None of the 19 is in the AI cluster.
- At HK$10,000 with the 10% cap, only WFC, MDT, ORCL (⚠️ stop 14%), CSCO, CMCSA and T on the trading path can buy one share (corrected 11 Dec, per Ai 管理層 audit; the tool's `one_share_le_128usd` column).

## 4. Code review

**Same as `daily_scan_v66.scan`:** `calc_indicators`; the last-bar rule (each name's last bar = SPY's); `on_path` for "bt" and "scan"; `asof_mode=True`; the guardrail order.

**Differences:**
1. **History rule.** The tool needs 210 bars; the scanner needs 100. On 27 Jul (205 bars) the scanner gave 13 pool rows and the tool gave 0. No effect on 9 Dec: every name has 300 bars.
2. **Missing SPY MA200.** The scanner stops; the tool treats the gate as closed. No effect here.
3. **Minor.** Guardrails are run per path, which gives the same result. The score is shown to 3 decimals, and there is no rank or share count.

**Self-audit.**
- **What works:** each of the 13 forbidden words, planted in the code, gave exit 2.
- **The blind spot:** only text below the forbidden-word list is checked. A real `urlopen` import, `place_order()` in the docstring, and a call to `ledger_v66.append_run`, each placed above the list, all ran with exit 0. `shadow_run.py` line 47 has the same flaw.
- **The current file is clean.**
- **Fix:** audit the whole file except the list.

**Fingerprint.**
- `research_scan.py` is not in `CORE_FILES`.
- Commit `a81e74f` changed no core file.
- The previous commit's core files give `2b7b62182068`.

## 5. Equivalence test

- **Date:** 3 Dec 2026, the latest gate-open day in the SPY file (739.18 vs MA200 732.18, +0.96%).
- **Method:** all files were truncated into a temporary folder. `scan(source="csv", data_dir=<temp>, dry_run=True, quiet=True)` was run with a temporary ledger.
- **3 Dec result:** both gave the same 9 pool rows (ticker, path, engine, score, stop, target, R, guard result).
- **Wider test:** every date from 3 Aug to 9 Dec was identical (91 of 91; 808 rows).
- **No ledger written.**

## 6. Hand checks

These used a separate script that does not use the firm's code.
- **DIS (E2):** score 0.25 + 0.25 + 0.25 + 0.06 + 0.10 = **0.910**; stop 133.17 − 3 × ATR 2.726 = **124.99**. ✓
- **ADBE (E1):** score **0.615**; stop = min(10-day low × 0.995, close − 2 × ATR) = **190.29**. The MA50 target is rejected (R 1.7 < 2), so the target is 272.10. ✓
- **MA (E2):** score **0.710**, with no breakout (high 681.53 < 682.16), so it is "scan" only; stop **637.78**. ✓

## Integrity checklist

- **Lookahead:** none.
- **Survivorship and selection:** a concern. The list is today's large caps, picked by hand.
- **Point-in-time:** adjusted bars, aligned across all files; not checked against a second source.
- **Costs:** not applicable.
- **Splits:** six moves above 25% came on heavy volume, which looks like news, not a split.
- **Holdout:** not applicable.

## What would make this fail live

- **A partial bar.** Data pulled during US hours can give an unfinished last bar, and neither scanner checks for this in CSV mode.
- **Whipsaw.** The gate is 1.13% from the line and has flipped three times in three weeks.
- **Affordability.** The share-price limit removes most of the names.

## Caveats

- **The model has no proven edge.** E2's edge came from picking known winners, and E1 made +0.05% per trade (`reports/quant/2026-11-28-v66-diagnosis.md`).
- **The 64 added names were never tested with the model.**
- **V6.6 real money is vetoed** (`reports/risk/2026-11-28-v1-ruling.md`).
- **The E-2 AI blackout runs to the 18 Dec close** (CRO, 4 Dec), and **E-3 earnings blackouts apply** to every name.
- **Earnings dates were not checked in this run.**
- The AI cannot predict markets.

Research and decision support, not financial advice.

---

**Fixes applied, 2026-12-10 (CEO, after Tom's review):**
- **Self-audit blind spot fixed** in both `research_scan.py` and `shadow_run.py`. The audit now covers the whole file except the FORBIDDEN list itself.
  - Re-test: a forbidden word planted **above** the list now exits 2 in both files. Clean files run normally.
- **`research_scan.py` now matches the scanner** on the 100-bar minimum, and stops if SPY's MA200 is missing.
- **Re-run on 9 Dec data:** the output CSV is byte-identical to the one reviewed. The fingerprint is still `2b7b62182068`.
