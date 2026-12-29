# Audit: industry momentum Owner page, Tue 29 Dec 2026 (L-009 pre-delivery check)

**Ai 管理層 (Dept 9), 29 Dec 2026.** Audited: the Cantonese page (yue), the English layout (en) and the report (IM). `reports/audits/` does not exist, so this file sits beside the 29 Dec briefing audit.

**What I could not do.** I have no shell: I did not re-run the test or see the rendered PDF, and the arithmetic below is by hand. sec.gov is not reachable (ENOTFOUND, 29 Dec).

Short names: CRO24, CRO23, CRO29 and CRO28 are the four rulings in the brief. AUD = `reports/quant/2026-12-29-v66-backtest-audit.md`. DEV = `reports/quant/2026-11-28-v66-development-prereg.md`.

## Verdict: PASS WITH FIXES

The main finding holds: "Not shown" is right, and 7.77% against 8.14% is right. Every printed number matches its source, except the "10 minutes" estimate, which has none (O-3). The one CRO quote is word for word, and the Cantonese changes no meaning.

Five page fixes and four report fixes are needed before delivery. Two page fixes matter most: the "bigger bets" headline claims more than the test shows (F-1), and the real-money row paraphrases a CRO gate (F-2).

## Must-fix: the page

### F-1 (HIGH) "The bigger the bets, the worse the result": en :40, yue :20

- **True only for the averages.** In none of the five ranking versions does the order hold at every step (`variants.csv`). In the 9-month version, for example, 1 sector (−1.0) beat 2 sectors (−2.0). The differences were never tested; IM :43 calls them descriptive.
- **"Result" is wrong for losses.** The tiles in the same block show the 3 strongest falling *less* than all nine (−38.0% against −45.2%).
- **It reads as a finding about V6.6.** This test covers sector funds. V6.6's own test at 20% earned more over the full period (5.68% against 2.21%) and less before 2025 (1.01% against 1.82%): CRO24 :68, :70.

```
B2	Did bigger bets help in this test? | On average, they earned less
B2	呢個測試入面,注碼大啲有冇幫助? | 平均嚟講,賺得少啲
```

### F-2 (HIGH, L-009) The second test: en :61-62, yue :41-42

- **"Required before any real money" paraphrases K-6 and drops its bar.** K-6 is a "real-money gate" whose HK-2 control "must not trigger S4" (CRO28 :51-53). "Required" can read as "run it and you are through". Use a pure pointer.
- **Two different bars sit side by side.** The "likely fail" is Math King's estimate for the statistical mark (DEV :73, :117, :216), and the reason is too little data. It is not a forecast for John's gate. Without the reason, a reader joins the two rows.

```
G	Likely result: a fail, as four years is little data. It still tests whether hindsight flattered our 38 stocks.
G	John's conditions before any real money, this test included, in full there: 28 Nov ruling, part 2.
```
```
G	結果好可能係過唔到關(四年數據太少),但可以測試「事後孔明」有冇令38隻股票睇落好過實際。
G	用任何真錢之前,John 嘅條件(包括呢個測試),全文喺:11月28日裁決第2部分。
```

### F-3 (MEDIUM, L-009) The latest CRO wording on 20% is missing: insert after en :62, yue :42

- The second test includes three positions at 20% each (IM :70). The page does not say so.
- John ruled on that today: "**The 20% cap stays vetoed for live use** (…§4, option F). A pass does not lift that." (DEV :201). L-009 asks for the *latest* wording. The page stops at 24 Nov, "(the Owner may override)", and then invites the Owner to help run the test.

```
G	It includes 20% positions. John, 29 Dec, on his 20% veto: "A pass does not lift that."
G	測試包括每個倉位20%嘅版本。John 12月29日講到 20% 否決:「過關都唔會解除呢個否決。」
```

### F-4 (MEDIUM) "One swapped trade cut its average": en :55-56, yue :35-36

**The arithmetic does not support one trade.** Both averages are simple means (`lab.py`:527, `dev_v66.py`:171).
- 128 × 0.377 = 48.3 points; 129 × 0.195 = 25.2 points. The fall is 23.1 points.
- The swap explains 12.0 + 4.7 = 16.7 points, about 72%. Alone it would leave about +0.25%, on 128 trades, not 129.
- So at least one other trade changed. The error comes from AUD :208 and :217. The CEO should compare the two trade lists and correct AUD.

The headline "Too fragile to show a real advantage" still stands (AUD :18-23, :221).

```
T	New price data alone cut its average from +0.377% to +0.195% a trade.
G	The 29 Dec refresh changed which trades it took. No rule changed.
```
```
T	淨係更新價格數據,每單平均就由 +0.377% 減到 +0.195%。
G	12月29日更新之後,系統做嘅交易有變。冇改過任何規則。
```

### F-5 (MEDIUM) "After costs" leaves out dividend tax: en :37, yue :17

Dividend tax is not deducted (IM :80; pre-registration §5). A Hong Kong reader can take "after costs" as what they would keep. The comparison itself should change little, because the tax affects every fund portfolio.

```
TILE	All nine sectors | 8.14% a year | After trading costs, before dividend tax. January 2000 to November 2026
TILE	全部九個行業 | 每年8.14% | 已扣交易成本,未扣股息稅。2000年1月至2026年11月
```

**Layout:** F-3 adds one row and the other fixes add none, but F-2 and F-5 may wrap. Re-render and check that it is still one page.

## Must-fix: the report (English only; there is no Cantonese version)

- **R-1, :16.** "Momentum exists? **No**" contradicts "NOT SHOWN" (:5, :19) and the registered meaning of a fail. Change the row label to: **Momentum shown?** (the two "No" cells stay).
- **R-2, :52.** Same overclaim as F-1. "Holding all nine did best" is also not exact, because 1 of 20 variants beat it. Replace the line with:
  > **On average, the bigger the bets, the lower the return.** The order holds only for the averages, and the differences were not tested. Holding all nine earned more than 19 of the 20 variants. This is about sector funds, not V6.6's stocks.
- **R-3, :72.** Same K-6 paraphrase as F-2. Replace "It is also required before any real money (K-6)." with:
  > John's K-6 makes this run a real-money gate; its terms are in full in `reports/risk/2026-11-28-v1-ruling.md`, part 2, and V1-e below it.
- **R-4, :61 and :64.** Not the latest CRO wording. QE-3 covers Futu cash; NR-3 extends it to Webull, where the swing account is.
  - Add to :61:
    > On 29 Dec John added: "A pass does not lift that." (`reports/quant/2026-11-28-v66-development-prereg.md`, addendum 2, CRO item 1)
  - Replace the second sentence of :64 with:
    > The CRO's QE-2, QE-3 and NR-3 stand (`reports/risk/2026-12-23-qqq-owner-exception-cro.md` :38-39 and `reports/risk/2026-12-29-nvda-reward-terms-cro.md` :28, in full there).

## Optional

- **O-1 (recommended). Show the evidence on the other side,** after the John quote (en :51, yue :31). Source: CRO24 :68, :70.
  - en: `G	V6.6's own test at 20%: a higher return over the full period, but a lower one before 2025.`
  - yue: `G	V6.6 自己嘅測試,用20%倉位:全期回報較高,但2025年之前較低。`
- **O-2. "The closest one" to what?** (en :69, yue :49)
  - en: `G	No such filing? Send the one closest to 2021-12-31, dated before 30 Nov 2022.`
  - yue: `G	冇呢份文件?傳最接近 2021-12-31 嗰份,日期要喺2022年11月30日前。`
- **O-3. "About 10 minutes" has no source,** and the steps are untested. Delete it (en :59, yue :39).
  - en: `B2	What can you send me? | Optional, no deadline`
  - yue: `B2	你可以傳咩畀我? | 可選,冇死線`
- **O-4. "True gap" can read as measured** (en :74, yue :54).
  - en: `G	A small advantage could be missed. The true gap to all nine could be −2.6% to +2.0% a year (95% range).`
  - yue: `G	細嘅優勢可能測唔到。同全部九個行業嘅真正差距,可能係每年−2.6%至+2.0%(95% 區間)。`
- **O-5. Report :39,** "There was nothing to pay the cost with" → "That was too little to pay the extra cost." (It was ahead by 0.2 points.)
- **O-6. Report :18,** "agree on every figure" → "agree on every figure they both calculate". Tom's program has no QQQ column, turnover, yearly table or months below a high (`tom.json`, `compare.py`).
- **O-7. Comment, yue :6:** "QUOTE, in full" → "QUOTE, first sentence of item 6 (the whole condition; the reasons are not printed)".

## Claims checked

**L-009**

| Item | Page | Source | Result |
|---|---|---|---|
| 20% veto | en :51, yue :31 | CRO24 :20 | Word for word; same meaning in Cantonese (Owner → 你). The rest of item 6 is reasons, not conditions. Not the latest wording: F-3 |
| Buys and cash | en :52, yue :32 | CRO23 §3 (:35-43); CRO29 item 5 (:24-28) | Pure pointer, right parts. PASS |
| Real-money gate | en :62, yue :42 | CRO28 §2 (:44-67) | Right part, but paraphrased: F-2 |

**Numbers**

| Claim | Source | Result |
|---|---|---|
| 7.77%, 8.14%, Jan 2000 to Nov 2026 | `table.csv` :2, :4; `run_log.txt` :2 | Match |
| −2.0, −1.4, −1.0, −0.7 | `variants.csv`, my averages: −2.01, −1.40, −0.98, −0.74 | Match |
| 90%, 22.5% | Pre-registration IM-5 | Match |
| −38.0%, −45.2%, −46.8%, month-end | `table.csv` :2, :4, :6 | Match |
| −2.6% to +2.0% (95%) | `verdict.json`: −2.57, +1.99 | Match |
| +0.377% to +0.195%; −0.23% then −0.72% a year | AUD :214-215; `2026-11-28-v1b-rerun.md` :29 | Match. The cause does not: F-4 |
| XLY not checked | Pre-registration, data record :223 | Match |
| SEC address and steps | List-steps file :9-14 | Match; the two rows join to the exact address. A search result on capedge.com uses S000004306 for this fund (secondary source; EDGAR not seen) |
| Report: the marks table and the "bad numbers" table | `table.csv`, `verdict.json` | Match |
| 10 of 27 years; 184 of 322 months; XLK 44%; correlation 0.68 | `yearly.csv`, `m1_holdings.csv` (my counts), `verdict.json`, `table.csv` | Match |
| Whole shares fill 21% to 30% | `raw_monthly.csv`, December 2026 closes, my arithmetic | Match |

**Wording**
- "Not shown" against "does not exist": the page is right in both languages (en :35, :72; yue :15, :52). The report slips once (R-1).
- Cantonese against English: all printed rows match in meaning.

## Bias observations

- **Evidence on one side only.** On bigger positions, the page and the report show only the result against. The firm's own V6.6 figures point the other way over the full period (O-1). John's veto rests on overnight losses, not on returns, and is not weakened by them.
- **Facts in momentum's favour that are only in the report:** M1 was slightly ahead of all nine from July 2013 (11.74% against 11.58%), and ahead of SPY at 90% over the full period (7.77% against 7.39%). Neither changes the verdict.
- **Same author.** The CEO wrote the rules, the first program, the report and the page's recommendation. Math King's sign-off and Tom's second program reduce that risk, but all are the same kind of AI model (IM :78).

**For 床狗:**
1. A cause was stated without checking that it adds up to the effect (F-4). Rule: when one event is said to explain a change, show the sum.
2. A CRO quote was right but not the latest (F-3). Rule: search for later rulings on the same topic before quoting.
3. An average was turned into a rule (F-1). Rule: check that the order holds inside the groups, or write "on average".
