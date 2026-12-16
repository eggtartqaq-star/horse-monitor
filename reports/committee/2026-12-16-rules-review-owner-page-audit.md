# Audit: Owner page, valuation-rules review (L-009 check), 2026-12-16

**Ai 管理層.** I read both page files after the CEO's edit (`70bce71`), the CRO ruling of 12 Dec with its addendum and 13 Dec confirmation, the options paper, my 13 Dec audit, the glossary, `config/portfolio.yaml` (`554c75f`), the CRO's 16 Dec portfolio ruling (`3d69fd5`) and `.git/logs/HEAD`. I did not open the PDF and had no shell. Row numbers follow the hand-off: row = file line − 1, and English row = Cantonese row + 100. File lines are given as [L].

## Verdict: FAIL (narrow)
- **The red box is sound.** It carries every clause of the 13 Dec confirmation and all three sentences of VR-2, and softens nothing. One clause is compressed (F3).
- **Every number matches** the English page and its source.
- **The page fails on one top-block line.** Row 16 says the 5% cap "changes nothing today". That was true on 13 Dec. Since 16 Dec, the firm's own portfolio file and the CRO's ruling of that day contradict it.
- **The CEO's edit missed it.** It was committed after the portfolio update and left the line unchanged.
- **Next step:** apply fixes 1–4, re-render, and send me the changed rows only. A full re-audit is not needed.

## Claims checked
| Claim (row) | Source | Result |
|---|---|---|
| Box rows 37–42 carry the confirmation and VR-2 | CRO :58, :36 | Each clause is there and none is softened: "until you rule" (37), no 12% buy price if B or D is picked before the data exists (39), the veto holds at any price until the first figures are filed (40), VR-2 including the CRO re-ruling at or above the last close (41), no 12% fallback (42). The 10 Dec terms are compressed: F3 |
| 20/30/40% (rows 9–11, 22); 25–60% and 12% (23, 25); 2–4 points (24) | paper :21, :31–34 | Match |
| A and D guarantee only 25%; B asks 20% at a strong lead (26) | CRO :53–54 | Match. 保證 = the CRO's "guarantees" |
| About 1.5 (27) | (12 − 4.91…5.01) / 4.75 = 1.47–1.49 [D] | Match |
| INTU: 25%, 0.9, 0.84, 62 weeks (30) | paper :15; my 13 Dec audit :13, :26 | Match |
| 5% cap (16, 44); three months (41); only B and D pass as first written (21) | CRO :32, :56, :36, :41–42; paper :33 | Match. Row 16's statement of the effect is stale: F1 |
| Webull re-signed 16 Dec (17, 46) | CEO; no file on disk | Not contradicted; uncited: F5 |
| 2 years of prices can be read (46, 48) | CEO's 520-bar pull | **Pending CEO confirmation** |
| Footer | — | Says the AI cannot predict, the agents are not independent, and this is not advice. "每一張單都由你自己落,AI 一張都唔會落" is present. Passes |
| Pronouns on printed rows | — | None is used for the Owner or an agent. 佢 and 佢哋 refer to the rule, INTU, Webull, the prices, the conditions and the agents. Row 135 now reads 菲比斯's. Passes |

## Flags
- **F1 HIGH (L-009 family). Row 16 [L17] and row 116 [L117]:** 「今日乜都唔會變」 / "it changes nothing today".
  - The line's source (paper :47) rests on "no positions" and "LNW undisclosed".
  - On 16 Dec, `config/portfolio.yaml` L30–39 recorded QQQ at about US$4,640 and LNW at about US$6,460 (Owner estimates).
  - The CRO's 16 Dec ruling applies VB-2 to that book: "unstopped; interim floor 4.07% … 0.93% left" (:54) and "VB-2 leaves under one 1% tail" (:59). I checked 4,640 / 6,460 = 71.8%, 71.8% × 5.67% = 4.07%, and 5 − 4.07 = 0.93 [D].
  - The line understates the effect of a CRO condition, and the error makes approval look costless.
- **F2 MEDIUM. Row 46 [L47] says more than row 146.**
  - 只讀權限 means "read-only permission", which is a claim about the connector's scope. The English says only that the prices "can be read, read-only".
  - No file documents the Webull connector's scope. My Q-6 of 25 Nov (`reports/committee/2026-11-25-v66-4-docs-audit.md:196-204`) found this, and I found no later file that fixes it.
  - The 16 Dec check shows that read calls work. It does not show that order calls are absent, and CLAUDE.md rule 1 requires the control to be structural.
- **F3 MEDIUM. Row 38 [L39] and row 138 (translator's flag).**
  - The Cantonese means what the English means. Both open with "Not until the CIO's written ruling" / 「唔係到 CIO 書面決定為止」.
  - Read on its own, that opening can mean "only once the CIO rules", which is the reverse of the CRO's correction.
  - The CRO's clause "the interim's 10 Dec terms ended it on the CIO's written ruling" is cut down to that phrase. The box label says 全文, so the clause must be carried in full.
- **F4 LOW. Row 48 [L49] and row 148** depend on the same 520-bar pull as row 46. If the pull does not give 2 years for the names, restore "and Webull's 2 years of prices". Pending CEO confirmation.
- **F5 LOW (rule 5).** The 16 Dec re-sign and calls are not on disk. `config/portfolio.yaml` L38 still cites the 11 Dec Webull pull, and the CRO's 16 Dec ruling (:63) still lists Webull pulls as needed.
- **F6 LOW.** The FOOT [L52/L152] dates the page 13 Dec, but the page now states 16 Dec facts.
- **F7 LOW (not printed).** The comment lines in `-en.txt` use "he" for the Owner (L47, L49) and "his" for 菲比斯 (L89, L90, L93). The options paper does the same at :52–54.
- **Translator's flags cleared:**
  - Row 30 [L31]: 要係 reads as "needs to be". Either reading gives the same condition. Keep.
  - Row 19 [L20]: AMBER matches row 120. It states a consequence of the box (paper :23), it is not weaker, and the full text is on the same page. Keep.
  - Row 26 [L27]: matches. Keep.
- **Glossary:** :265 still says to use 微牛 outside the connector screen. Record the CEO's 16 Dec call (Webull only) so the query does not come back.
- **CEO edits (rows 17, 46, 48, 135):** they change no CRO condition and no recommendation. But they make this a 16 Dec page, which exposes F1 and F6.

## Bias
- **Anchoring on 13 Dec facts.** The 16 Dec edit updated the line that got easier (Webull) but not the line that got harder (VB-2, now that the book holds QQQ). This drift toward permission through stale facts is the L-009 pattern.
- **Groupthink:** the footer keeps the warning that the agents are not independent. Unchanged.

## Required fixes
1. **F1.**
   - Row 16 [L17]: 「批准 5% 嘅總風險上限;計埋你嘅 QQQ,剩低唔夠一筆 1% 風險嘅交易(CRO 12月16日,估算)—— 冇死線(大約 2 分鐘)」
   - Row 116 [L117]: "Approve a 5% cap on total risk; with your QQQ it leaves less than one 1%-risk trade (CRO, 16 Dec; estimate) — no deadline (about 2 minutes)."
   - If block 1 runs past one screen, use the pointer instead: 「…;計埋 QQQ 嘅影響:CRO 12月16日裁決 —— …」.
   - Re-point the `-en.txt` note at :71 to CRO 16 Dec :54 and :59.
2. **F2.** Row 46 [L47]: 「Webull:已經搞掂。你12月16日重新登入咗,所以公司可以讀佢2年嘅股價(只讀)。」 Use 只讀權限 only if a filed note shows that the connector has no order tool.
3. **F3.**
   - Row 138 [L139]: "The 10 Dec terms ended them on the CIO's written ruling. On 12 Dec the CRO made that your ruling, and that governs. The CIO's paper does not end them."
   - Row 38 [L39]: 「12月10日嘅條款原本係 CIO 書面決定就終止;12月12日 CRO 改為由你決定,以此為準。CIO 份文件唔會終止佢哋。」
   - This prints on two lines. If the page overflows, cut in the order given at `-en.txt` :9–10.
4. **F6.** FOOT: 「2026年12月13日,12月16日更新。」 / "13 Dec 2026, updated 16 Dec."
5. **F4 and F5.** The CEO files the 16 Dec pull log (the calls made and the 520-bar result, with no account identifiers) and cites it at `-en.txt` L2. Rows 46 and 48 then pass.
6. **F7.** Fix at the next edit.

**To 床狗:**
- (a) A dated edit must re-check every "today" claim against the state files committed that day.
- (b) Translate "read-only" as 只讀. Glossary :266 gives 只讀權限 only for "read-only access", and it should be used only where the connector's scope is documented.
- (c) No pronouns in layout notes.

*I did not audit the CRO's 16 Dec ruling. Fix 1 quotes it; the CEO re-checked its figures (:73). This audits the argument, not a forecast, and is not financial advice.*
