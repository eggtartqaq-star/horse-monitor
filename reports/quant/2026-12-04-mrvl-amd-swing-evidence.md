# MRVL vs AMD: what V6.6's evidence says about swing vs holding (2026-12-04)

**Tom, Backtesting (Dept 3).** Read-only. No run and no tuning. I read existing files and re-tabulated the trade files by ticker, as the pre-registration allows (`reports/quant/2026-11-28-v66-development-prereg.md`).

**Integrity** (`reports/quant/2026-11-28-v1-feecheck.md` §3): lookahead OK. **Survivorship FAIL (known):** the 38 names were picked in 2026. The trade files use the superseded US$0.35 + 10 bp cost. 2025 onward is not a clean holdout.

## 1. AMD

| Basis (file) | Trades | Engine | Net EV / trade | Net P&L | Per trade, US$ |
|---|---|---|---|---|---|
| Lab (`strategy/v6.6/results/hk_exec/trades_lab.csv`) | 3 | all E1 (dip-buy) | +8.29% | +US$19.48 | +19.98 / +4.02 / **−4.52** |
| HK-2, as executed now (`…/hk_exec/trades_hk2.csv`) | 3 | all E1 | +7.56% | +US$17.56 | +19.34 / +2.08 / **−3.86** |

- **Ugly part first:** one trade (May 2023, target hit) made all of the profit. Three trades carry no statistical weight.
- **Context:** AMD was the #2 contributor of the 17 names traded (`strategy/v6.6/results/robustness/pnl_by_ticker.csv`). The whole account made −US$0.3 on the Lab basis and −US$30.4 on HK-2 (`strategy/v6.6/results/hk_exec/summary.csv`).
- **No Engine 2 trade in AMD.**
- **No per-signal file by ticker exists.** The `per_trade` rows of `strategy/v6.6/results/summary.csv` are aggregates. Splitting out AMD needs a re-run, which is barred.
- **Cost:** at V1-b's 10.8 bp with no minimum, these trades would cost about US$0.69 instead of US$2.74. This is my arithmetic, not a run. The trade set is the same at that fee (hash `5ce22d24b99c6438`, v1-feecheck §2).

**Affordability.** The rule is one share ≤ US$128.21 (`reports/quant/2026-11-28-v66-diagnosis.md`, "Sources").
- All three entries fit: US$81.57, US$101.17 and US$126.01.
- AMD closed at or below the cap on 382 of 999 days in the window, the last on 2025-06-18 (`strategy/v6.6/data/AMD.csv`).
- It closed at **US$453.46 on 2026-11-23, about 3.5× the cap**, so the rule buys zero shares today.

**Hindsight caveat.** AMD is on the list because it had already risen when the list was made in 2026. Its profits show that it went up. They do not show that the system could have found it in 2022. Without such names, Engine 2's edge disappears (t 0.7; diagnosis §1).

## 2. MRVL

- **No evidence either way.** MRVL is not among the 38 names (`strategy/v6.6/rules_v642.py:30-38`). It has no data file and appears in no trade file.
- **Adding it now would be a rule change:**
  - `rules_v642.py` is a core file, so the edit changes fingerprint `2b7b62182068` (`strategy/v6.6/config_v66.py:94`);
  - the pre-registration calls this "Rule change (universe)" (§2, H5), and the only new universe it registers is the 2022 OEF list;
  - picking a name in 2026 repeats the hindsight flaw.
- Whether MRVL is on the 2022 list is unknown; the list is not yet committed.
- The firm's only MRVL work is fundamental (`config/watchlist.yaml:38`: "CRO veto, ~2.7x fair value").

## 3. Real-money status

**Real money is vetoed** until all 8 rows of the switch table (`strategy/v6.6/README.md:224-240`) are met and the CRO signs in writing.
- Row 1 is done.
- Row 4 is met, subject to V1-a to V1-d.
- Rows 2, 3, 5, 6 (the 2022-list run), 7 and 8 are open.

**Paper trading resumes only after K-1**, quoted in full: "Revoke and regenerate the Telegram token before the next scheduled run. Until then, the Windows task stays disabled." D-1 to D-4 must also reach the Owner (prereg §5).
- No file records K-1 as done. Checklist item E1 is unticked (`strategy/v6.6/電腦待辦清單.md:227`).
- **From today, CRO blackouts E-1 and E-2 also bind both names** (AI-cluster Tier A). They are quoted in full at `reports/risk/2026-11-17-mu-skhy-style-cro.md:356-357`.

## 4. Swing vs long-term

**What the firm's evidence shows:**
- The only swing evidence is V6.6, a rule-based system, and it shows **no proven edge**.
- At Messi's unmeasured 10.8 bp estimate, HK-2 trails T-bills by 0.23%/yr, and in-sample EV is +0.044% per trade (`reports/quant/2026-11-28-v1b-rerun.md`). Every 90% confidence interval includes zero (v1-feecheck).
- The apparent edge came from hindsight names that the account mostly could not afford (diagnosis §1–2).
- In 2023–25, SPY returned 26.18%, 24.89% and 17.72%. The system returned 0.94%, 4.58% and 5.81% (`reports/quant/2026-11-27-v66-robustness.md` §A).

**What it does not show:**
- **Discretionary swing trading** has no measured record here and cannot be backtested.
- **Holding AMD or MRVL:** this is not evidence for it. AMD's 2022–26 rise is the hindsight in the list, not a forecast.
- **Whether holding suits either name** is a valuation and risk question for Equity Research and the CRO.
- **The AI cannot predict markets** (`knowledge/ai-limitations.md`).

Research and decision support, not financial advice.
