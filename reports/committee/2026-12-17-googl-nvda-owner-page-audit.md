# Audit: Owner page, Google and Nvidia (L-009 pre-delivery check)

**Ai 管理層 (Dept 9), 18 Dec 2026.** Page: `reports/owner-summaries/2026-12-17-googl-nvda.txt` (ea1da7a). I checked it against the sources, not against the English page. The page was not edited and nothing was committed. CRO16 = `reports/risk/2026-12-16-owner-portfolio-cro.md`. CRO17 = `reports/risk/2026-12-17-googl-nvda-cro.md`. AUDIT = `reports/committee/2026-12-17-googl-nvda-audit.md`.

**Verdict: PASS WITH CORRECTIONS.** The red box carries every clause of T-1 and T-2 unchanged. Seven corrections are needed, and none of them touches the box. Two are MEDIUM scope errors: the funding-rules pointer and the Friday data list. Expected layout cost is one wrapped G line (F2), plus possibly one AMBER wrap (F7). That is about 40 px of the 65 px spare.

## Red box, clause by clause (CRO16 :114-115)

| CRO clause | Page row | Result |
|---|---|---|
| "Full QQQ holdings … from Invesco or Nasdaq, supplied by the close of Tue 22 Dec" | box N1 | Exact. 「交」 = "supplied" |
| "with GICS weights, dated 21 Dec 2026 or later" | box T1 | Exact. 行業 names the level the tests use (CRO16 :18; `config/risk-limits.yaml` :19). Not a tightening |
| "I re-rule within one session." | box G1 | Exact |
| "The A-9 band re-ruling remains due by the close of Mon 21 Dec." | box G2 | Exact. A-9 = the §4.4 bands in % of LNW (`reports/risk/2026-12-04-mrvl-amd-cro-prereview.md` :93; `reports/risk/2026-11-17-mu-skhy-style-cro.md` :278-280) |
| "By the close of Wed 23 Dec 2026, QQQ ≤ 35% of LNW" | box N2 | Exact |
| "(about US$2,261; sell about US$2,379 at the 16 Dec estimates)" | box G3 | Exact. 35% × 6,460 = 2,261; 4,640 − 2,261 = 2,379 |
| "unless holdings under T-1 show the sector and cluster tests pass at a larger size" | box T2 | Exact. 第1項 = box item 1, because the renderer restarts N numbers at each banner (`scripts/owner_pdf_generic.py` :91, :103). Box T and G rows are indented under their item (:34), so 除非 sits under item 2 |
| "Measured on a same-day Futu read-only export." | box T3 | Exact |

## Findings

| # | Row | Issue | Source | Fix (exact text) |
|---|---|---|---|---|
| 1 | Block 3, last G (funding pointer) | **MEDIUM.** "Futu" narrows the scope. L-1 to L-5 bind both accounts, and Webull holds the US$660.40 that CRO17 :4 proposed to spend. | CRO16 :32, :122, :128-129; `config/portfolio.yaml` :31-32 | 「喺 Webull 或 Futu 落任何單之前(包括賣單),先睇 CRO 嘅資金規則(12月17日補充)。」 (about 42 of 48 width; no wrap) |
| 2 | Block 1, G under N1 (Friday data) | **MEDIUM.** The list drops §5's "other positions or orders" and gives no pointer, so it reads as complete. "Any security held is in the book." Already answered: broker and type, margin-off, HK stocks (decision record :11). Read-only access is the T-2 export. | CRO16 :25, :65 | 「QQQ 股數、成本、買入日;有冇其他持倉或掛單;每種貨幣現金,交收咗定未;有冇欠款或孖展利息。唔要戶口號碼。」 (one wrap, about 20 px; 掛單 is a NEW glossary term) |
| 3 | Block 2, Google conflict G | **MEDIUM.** Under the Google heading, 「公司嘅 AI 係 Anthropic 整嘅」 reads as "Google's AI is made by Anthropic", which is false. The FOOT also uses 公司 for Google and Nvidia (公司申報文件). | CEO summary :68; glossary :268 v :305 | 「利益衝突:本公司嘅 AI 係 Anthropic 整嘅,而據報 Alphabet 有投資 Anthropic。」 |
| 4 | Block 2, both break-even T rows | **LOW.** Same ambiguity (item 3f). | VAL :12; glossary :305 | 「用本公司嘅計法,美國10年期國債息率要0.42%或以下先過關。」 · 「用本公司嘅計法,國債息率要0.09%或以下先過關。」 |
| 5 | Block 2, last G (reopen pointer) | **LOW.** The literal "last part" of CRO17 is the CEO's break-even note (:89). The reopen list is §6. | CRO17 :61-85, :89 | 「CRO 每個否決理由,單獨都足夠。要重新考慮任何一隻:睇 CRO 12月17日檢討第6部分。」 |
| 6 | Block 2, Nvidia CEO T | **LOW.** 11 Nov is the 8-K date, not a confirmed resignation date. Ruling 2 printed it as "(8-K date)". | AUDIT :25; CEO summary :16 | 「Nvidia 嘅 CEO 辭職(11月11日公布);11月23日宣布復職。」 |
| 7 | AMBER | **LOW.** The 72% comes from Owner estimates that no broker has verified, and the top block is read on its own (rule 5: mark estimates). | CRO16 :3, :5; `config/portfolio.yaml` :42 | 「你更大嘅風險係 QQQ:按你嘅估算佔流動資產淨值(Webull 加 Futu)大約72%。」 (+3 characters; accept a wrap if it comes) |

The English source has the same issues as F1, F2, F5, F6 and F7 (en :188, :152, :170, :166, :157). Fix it too, so that the record matches.

## 翻譯官's open choices

- **(a) …前 for "by": accept.** This is the standard Chinese deadline form. "Before" the close is at most a hair stricter than "by", and that errs on the safe side.
- **(b) 投資收益: accept.** The source is "equity-securities gains" (FIN :5), and glossary :307 already fixes this term.
- **(c) 有冇欠款或孖展利息: accept.** CRO16 :65 asks for debits or margin interest, and an explicit "none" is better evidence under L-4 (CRO16 :128). The data request is unchanged.
- **(d) CRO 每個否決理由,單獨都足夠: accept.** This matches the binding ground plus "Each also sufficient" (CRO17 :11, :16).
- **(e) CEO edits: accept both.** N2's 12月19日朝早5點前 equals N1's deadline (CRO16 :25, Fri 18 Dec close). Box 「交」 = "supplied by" (CRO16 :114). The 589 date is the CEO's, not the CRO's (CRO16 :28, :108), and the page does not attribute it to the CRO.
- **(f) 公司嘅計法: change to 本公司嘅計法** (F3 and F4). Under a Google or Nvidia heading, and with the FOOT's 公司申報文件 on the same page, 公司 can mean the company. Keep 「按公司嘅規則」 in LEAD, which comes before any company heading. Add a glossary note: under a company heading, write 本公司 for the firm.

## Other checks

- **Numbers and dates: all match.**
  - US$262.57 and US$119.22: VAL :5; TECH :5.
  - US$19.15: FIN :5 (19.1543).
  - US$8.21: FIN :5; AUDIT :17.
  - 0.42% and 0.09%: VAL :12.
  - 1.09%: VAL :74, printed directly after 0.09%.
  - 72%, US$6,460 and US$4,640: CRO16 :5.
  - US$2,261 and US$2,379: CRO16 :115.
  - 589.00: TECH :72.
  - US$278: TECH :11, :78 (4,640 × 37.53 ÷ 626.53 = 277.94).
  - 11 Nov and 23 Nov: AUDIT :25.
  - 9 Dec: CRO17 :44.
  - Times: EST is UTC−5 and HKT is UTC+8, so a 16:00 ET close is 05:00 HKT the next day (18→19, 22→23, 23→24 Dec).
  - 17 Dec 2026 is a Thursday.
- **Excluded items stay off the page:** no 22 Nov, no 10-year figure and no 20–23 Nov moves.
- **Neutral wording: pass.** The only 他 is in a # comment (:37, 其他). 佢哋 refers to Google and Nvidia, or to the AI roles. The Owner is 你.
- **Rule 5: pass.** The search extracts on the page are US$8.21, 11 Nov, 23 Nov, 9 Dec, the probes (CRO17 :43) and the Anthropic stake (據報). The FOOT covers them all. Read literally, the FOOT line also covers model, 老詹 and Owner-estimate figures. Each of those is labelled in its own row (公司嘅計法, 老詹, 你嘅估算), and F7 labels the AMBER. No fix needed.
- **Timing (not a page fix):** delivery now falls after 02:15 HKT. N1 and N2 are due at 05:00 HKT, which is at night. If they are missed, the defaults govern (CRO16 :26), and T-2 is unchanged.
- **For 床狗 (recurring pattern):** a pointer picked up a qualifier the source does not have ("Futu", F1). Proposed rule: a pointer carries the source's scope, not the scope of the case at hand.
