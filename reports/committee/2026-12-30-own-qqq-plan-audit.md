# Audit: "Your own QQQ plan", the Owner's one-page guide, Wed 30 Dec 2026 (L-009 pre-delivery check)

**Ai 管理層 (Dept 9), 30 Dec 2026.** Audited for meaning: `reports/owner-summaries/2026-12-30-own-qqq-plan.txt` (yue, delivered) and `-en.txt` (en). yue line = en line − 27.

**Not done.** I have no shell: nothing was rendered, and the numbers and word-for-word checks are the script's. I did not open Webull's pages; the firm has read them only as search extracts.

Short names: OD = `reports/risk/2026-12-30-owner-direct-qqq-cro.md`. C29 = `reports/risk/2026-12-29-qqq-savings-core-cro.md`. C16 = `reports/risk/2026-12-16-owner-portfolio-cro.md`. WB = `reports/portfolio/2026-12-30-webull-hk-account-facts.md`.

## Verdict: PASS WITH FIXES (seven)

The page keeps to OD-4, and LC-1, LC-2 and LC-5 are complete in both languages. Two problems matter most. The page never says that low cash or any debt is still a breach (F-1). And step 6 could cost the Owner money if followed literally (F-2).

| Question | Answer |
|---|---|
| 1. L-009 | LC-1, LC-2, LC-5 complete. LC-3, LC-6 and L-1 to L-5 are pointed to, right places. "At most 70%" matches OD :46. The 20%/40% block softens LC-6: **F-3** |
| 2. OD-4 | OK: no number of shares, price or date for a buy. 580.90 is marked "not a sell price" in both languages. One English row lacks "if you buy": **F-6** |
| 3. Advice, not binding | "Not binding" is clear. That breaches still count is **not** on the page: **F-1**, **F-5** |
| 4. Certainty | "Probably" is kept in both (en :46, :75; yue :19, :48). Two other statements are too certain: **F-7** |
| 5. Buying steps | Steps 1, 3, 4, 5 and 7 are safe. Step 6: **F-2**. Step 2: **F-4** |
| 6. Same meaning | Yes, except 如果買 (F-6). Step 2 in Cantonese can be read backwards (F-4) |

## Must-fix

Each replacement should still print on one line. Where a row is a few characters longer than now, the render must confirm it.

### F-1 (HIGH) The page does not say that breaches still count: en :41, :55, :70; yue :14, :28, :43

- **Cash under 10% is a breach "whatever the cause", the Owner's own buys included,** and the Owner has not accepted it (OD-3). The page calls it "John's cash minimum", which reads as advice.
- **"Any debt is a breach", "whoever places the order"** (OD-4). The page does not say so. Next to it stands LC-5, "No borrowing", under a label that says it does not bind.

```
G	Cash under 10% of your investments breaks the firm's rules. Using that cash can do so at once.
BOX	John's advice when you buy alone, word for word. These three do not bind your own buys.
```
```
G	現金低過你投資嘅10%,就違反本公司規則。用嗰筆錢買,可能即刻咁樣。
BOX	你自己買嗰陣,John 嘅意見,逐字翻譯。呢三項對你自己嘅買入冇約束力。
```

The debt breach goes into the row under step 6: see F-2.

### F-2 (HIGH) Step 6 can cause harm: en :54-55, yue :27-28

1. **"Add money" does not say which money.** The nearest cash is the 12 months of living costs in the bank. Using it breaks LC-1.
2. **"Or sell" has no limit.** In a margin account, selling more than is held opens a short (L-1, C16 :125). It also conflicts with "Sell nothing in a hurry" lower on the page.
3. **Both choices look equal.** Adding savings should come first, and a sale only if that cannot be done.

```
N	Below zero? That day, add savings, not living-cost money, and convert.
G	Cannot? Sell just enough. Any debt breaks the firm's rules. Buy nothing until it is cleared.
```
```
N	如果有貨幣低過零,當日就要清:存入儲蓄(唔好用生活費)再兌換。
G	做唔到,就賣啱啱夠嘅股數。任何欠款都違反本公司規則。未清之前,乜都唔好買。
```

"Not living-cost money" and "just enough" narrow John's cure in L-4 ("deposit and convert, or sell", C16 :128). They do not loosen it.

### F-3 (MEDIUM, L-009) The 20%/40% block softens LC-6: en :67-69, yue :40-42

- LC-6 says "Buying **pauses until** the Owner confirms". The page says only "check first", then talks about buying.
- LC-6 measures the fall "**leaving out new savings**". The page drops this, so monthly savings would hide part of a fall.
- "Sell nothing in a hurry" is not John's. His words are "Nothing is sold automatically", and the Owner decides.

```
B2	What if all your investments fall 20% or 40%? | From the peak, new savings left out
T	Pause buying until your living-cost money is checked. Never borrow.
T	If you buy, no more than usual. Nothing is sold automatically; you decide.
```
```
B2	如果你全部投資跌20%或40%,點算? | 由最高位計,唔計新儲蓄
T	先暫停買入,直到確認生活費嗰筆錢仲喺度。永遠唔好借錢。
T	如果買,唔好多過平時嘅金額。唔會自動賣出任何嘢,由你決定。
```

### F-4 (MEDIUM) Step 2: en :50, yue :23

- The Cantonese 「答唔用:咁係借錢」 can be read as "answering no is borrowing", the opposite of what is meant.
- "It is borrowing" is stronger than John's "It **can** leave a currency below zero, which is a debt" (OD :35). Nobody has confirmed that route (WB :18).

```
N	Say no to "cross-currency purchasing power" if asked. It can leave a debt.
N	App 問你用唔用其他貨幣餘額去買(字眼可能唔同),答唔用;用咗可能會欠款。
```

### F-5 (MEDIUM) The page never says QQQ is already over the limits: en :39, yue :12

Every own buy is recorded under the existing breach (OD-1) and "deepens five" of the six breaches (OD :43). "The firm records it" sounds neutral.

```
LEAD	You buy QQQ yourself. We record it as over our limits and prepare no order.
LEAD	QQQ 係由你自己買。本公司會記錄為超出上限,亦唔會準備任何單。
```

### F-6 (LOW) English only: en :40

"Pay with new savings" can read as "buy now". The Cantonese 如果買 is right, so the English should match it.

```
S	If you buy, pay with new savings, not the cash at Futu (about US$1,000).
```

### F-7 (LOW) Two statements are too certain: en :44 and :75, yue :17 and :48

- "It cannot borrow" has no source. For LC-5, John wants a cash account "shown to be one" (C29 :23).
- "**Probably** does not exist, **so neither** meets it" draws a certain result from a probable fact. John's wording is "Unless Webull confirms otherwise in writing, neither Webull nor Futu qualifies" (C29 :23).

```
S	Safest: a cash account at another broker. Confirm first that it has no margin.
G	On LC-5: unless Webull confirms in writing that margin can be off, neither of your accounts meets it.
```
```
S	最安全:另一間券商嘅現金戶口。開之前,先確認佢冇孖展。
G	關於 LC-5:除非 Webull 書面確認可以關孖展,否則你兩個戶口都唔符合。
```

"Probably" stays on the page in en :46 / yue :19.

## Not blocking, for the CEO

1. **The warning price needs all investment cash,** including bank savings kept for investing (OD :19). Step 7 asks only for the cash in the buying account. Ask for the rest when a buy is reported.
2. **How bank savings count towards the 30%** is in John's LC-2 note (C29 :23), and this page has no pointer to it. Point the Owner to it in chat, because savings are being built up now.
3. **John's objections "stay on file"** (OD :47; C29 §7). The page shows the losses but not the objections. One line in chat is enough.

## Bias observations

- The page was careful about "not advice to buy" and less careful about what still counts against the plan (F-1, F-5). Both gaps lean towards making own buys look cleaner than they are.
- The layout notes say that OD-1 to OD-4 "bind the firm, so they are not printed". That is how the two breaches were lost. A rule on the firm can still be a fact the Owner needs.

**For 床狗:** when an instruction tells the Owner to move money or sell, it must say which money, how much and in what order.

*Research and decision support, not financial advice. Markets cannot be reliably predicted.*
