# Audit: daily-briefing Owner page, Fri 25 Dec 2026 (L-009 pre-delivery check)

**Ai 管理層 (Dept 9), 25 Dec 2026.** Page: `reports/owner-summaries/2026-12-25-daily-briefing.txt`. HEAD is ffeab1e (`.git/logs/HEAD` :94). I have no shell, so I read the working-tree file, not the committed blob. English source: `reports/owner-summaries/2026-12-25-daily-briefing-en.txt`. CEO25, NEWS, MACRO, GEO, SNAP, EARN, PX and CRO23 are as defined in the page header (:5-8). I checked the page against those files only. No web source was re-fetched; the page already labels news and economic items as search extracts. I did not edit the page and did not commit anything.

**Verdict: PASS WITH CORRECTIONS.** QE-6 is quoted in full, clause by clause. One MEDIUM L-009 finding, the cash row, must be fixed before delivery. Three LOW fixes are recommended. Every number, date and time matches its source. Layout cost is about 50 px of the 170 px spare: the F-1 pointer may wrap (about 20 px) and the F-2 AMBER line will wrap (about 28 px).

## QE-6 clause by clause (CRO23 :42 → page :166-167)

| CRO23 :42 | Page | Result |
|---|---|---|
| "If QQQ closes at or below 576.61," | 「如果 QQQ 收市價等於或低過576.61,」 | Exact |
| "the firm tells the Owner the same day it sees it;" | 「本公司見到嗰日就會話你知;」 | Exact. Owner → 你. 見到嗰日 is kept and 收市當日 is not used (glossary :376) |
| "the Owner decides;" | 「由你決定;」 | Exact. Owner → 你 |
| "nothing is sold automatically." | 「唔會自動賣出任何嘢。」 | Exact: 任何嘢 after 唔會 = "nothing" |

Label 「CRO 嘅規則全文:」. Nothing is added or dropped.

**Other CRO conditions.** §4 NVDA (:50): the recommendation is stated (:141) and every condition is a pointer to 第4部分; 冇死線 and 唔急 match "without urgency". The pointer at :169 covers QE-1, QE-2, QE-3, QE-5 and QE-7. QE-2's "the 17 Dec vetoes … stand" appears at :158 as 「買 Nvidia 仍然被否決」, a status line in the CRO's own sense with no clause reworded: accepted. The 15.3% row (:165) is a measurement, not the rule. QE-4 (:40) at :168 fails: see F-1.

## Findings

| # | Row | Severity | Issue | Fix (exact text) |
|---|---|---|---|---|
| F-1 | Block 3 cash row :168, plus pointer :169 | **MEDIUM, required** | The first half, 「現金高過 CRO 嘅10%下限」, is a fair status line. The second half, 「提走超過大約 US$595 就會違反」, restates QE-4's breach clause ("a withdrawal below that is a breach") with a new figure and drops its consequence ("escalated to the Owner the same day"). That is the L-009 pattern: it now reads as a withdrawal allowance. Against it: CRO23 :17 says "Every further withdrawal raises QQQ's weight", and cash is already US$714.15 short of QE-3's 30% (SNAP :31). It rests on the unverified US$1,160 (tile :163). It also does not match the figure in QE-4 itself. QE-4's "about US$563" is the cash level at the floor (1,160.01 − 597.14 = 562.87, 23 Dec [D]), not the withdrawal. The pointer 「CRO 對 QQQ 嘅全部規則」 does not visibly cover a cash rule. The # mapping at :110 ("breach … clause is not printed or paraphrased") stopped being true after the CEO's fix (:2). | :168 → 「現金佔18.6%,高過 CRO 嘅10%下限。」 · :169 → 「CRO 對 QQQ 同現金嘅全部規則,包括2027年3月31日嘅檢討,都喺 CRO 12月23日裁決第3部分。」 (about 44 of 45 width, may wrap). US$595 (SNAP :30) can be given in chat if asked, labelled as the largest withdrawal on unverified cash, with QE-4 quoted in full. |
| F-2 | AMBER :144 | LOW | The 81% rests on Owner figures: the 7.469 shares and the 16 Dec cash are "not broker-verified" (SNAP :3; CRO23 :84). The top block is read on its own (rule 5: mark estimates). The 17 Dec page carried 按你嘅估算 after audit F7 (`reports/committee/2026-12-17-googl-nvda-owner-page-audit.md` :30), and this page dropped it. | 「你最大嘅風險集中:按你嘅估算,QQQ 佔你流動資產淨值(Webull 加 Futu)大約81%。」 (one wrap) |
| F-3 | Item 2, :151 | LOW | 「如果法案簽咗」: the source says "if the bill is enacted" (NEWS :8). CEO25 :19 changed it to "signed" while citing NEWS §1.3. The page itself dropped "sign or veto" because the bill can also be left unsigned (GEO :11), so "signed" is narrower than the source. | 「中國揚言,如果法案成為法律,就會採取「堅決反制措施」。」 |
| F-4 | Item 2, :152 | LOW | No QQQ weights were fetched (GEO :13). 好大部分 reads as "most", which is stronger than the English "a large part" and stronger than the evidence. | 「對你:QQQ 持有美國大型 AI 晶片股。」 (GEO :13: "QQQ, which holds the large US chip names") |
| F-5 | # comments only (not printed) | — | After the fixes, the stale mapping notes need updating. yue :2, :86 and :110 (en :2, :85, :109) should say: QE-4 → pointer (block 3 last G, "QQQ and cash") plus a status line; no QE-4 clause printed. yue :96 (en :95, "CEO25 does not, so the page does not") is stale against :4. | — |

English mirror, so the record matches: en :143 "Your biggest exposure: QQQ is about 81% of your total liquid assets, on your estimates." · en :150 "China threatens "resolute countermeasures" if it becomes law." · en :151 "For you: QQQ holds the large US AI chip makers." · en :167 "Cash is 18.6%, above the CRO's 10% floor." · en :168 "All the CRO's rules on QQQ and cash, including the 31 Mar 2027 review: part 3 of its 23 Dec ruling."

## Claims checked (all match)

| Page | Source | Result |
|---|---|---|
| 680.84, +0.53% | PX :2: close 680.84, change_ratio 0.005286 ((680.84 − 677.26) ÷ 677.26) | Match |
| US$6,247 | SNAP :12: 6,247.21 = 5,085.19 + 2.01 + 1,160.01 | Match |
| US$5,085, 81.4% | SNAP :9: 7.469 × 680.84 = 5,085.19; 81.40% | Match |
| US$1,160, 18.6% | SNAP :11: 1,160.01; 18.57% | Match |
| US$183, 3.5% | SNAP :14: −183.21, −3.48%; cost 5,268.40 (CRO23 :13) | Match |
| 15.3%, 576.61 | SNAP :29: −15.31%. CRO23 :42, :56 (0.8 × 759.66 − 0.2 × 1,161.94 ÷ 7.469 = 576.61) | Match |
| US$595 | SNAP :30: 594.77 = (1,160.01 − 624.72) ÷ 0.9 | Arithmetic matches; the wording is F-1 |
| about 86% | MACRO :23 (FXStreet, 24 Dec, search extract) | Match |
| AA−, 22 Dec | NEWS :12 | Match |
| 10 Jul 2027 | NEWS :6; GEO :11 | Match |
| 1 Jan (Fri) | GEO :12 (decision due); NEWS :20, :26 (closed). Fri 25 Dec → Fri 1 Jan | Match |
| Mon 28 Dec 22:30 HK (09:30 NY) | CEO25 :42; NEWS :18. EST is UTC−5 and HKT is UTC+8, so HK = NY + 13 h | Match |
| Thu 31 Dec 03:00 HK (Wed 30 Dec 14:00 NY) | MACRO :12 | Match |
| 24 Dec half day | NEWS :16; PX :1 (last trade 1798135200 s = 24 Dec 18:00 UTC = 13:00 ET) | Match |
| 31 Dec: HK half day, US hours not confirmed | NEWS :19, :26; MACRO :13 | Match |
| 14 Jan | EARN :6-7, :13 | Match |
| 31 Mar 2027 | CRO23 :43, :72 | Match |

## Checks 3-5

- **Disputed facts.** Item 2 does not present Trump's decision as settled (:149-150). Neither 41.4% nor 126 is printed; they appear only in the # comment at :100. The other search extracts on the page: the truce (NEWS and GEO both), the 1 Jan deadline (GEO, Korea Times plus a [D] count), AA− (NEWS :12, one source), 86% (MACRO :23, one source) and the minutes time (MACRO :12). No other input contradicts any of them, and all sit under the 「嚟自新聞搜尋」 banner and the FOOT. 「繼續」 for Iran rests on the confirmed 16–17 Dec attacks (GEO :6), not on the unconfirmed 24 Dec report: acceptable. No fixes beyond F-3 and F-4.
- **Rule 5.** The FOOT (:177) says news and economic items are search extracts and that prices are from Webull. No 10-year yield is printed (a grep for 孳息, 債息, 10年 and 5.02 finds nothing).
- **Neutral wording.** No 他 or 她 anywhere in the file, comments included. The Owner is 你 and the firm is 本公司.

## Bias observations

- Dissent is preserved: GEO's challenge to NEWS on Trump's position is on the page (:150).
- MACRO :25's bear case ("a January skip could lift QQQ sharply") is not on the page. Item 4 carries only Peterson's view, labelled 「唔係預測」. Acceptable given the space; noted only.
- Item 1's "For you" line puts the 0.53% rise under the truce. The causal link is CNBC's view ([OUTLET], NEWS :6), and the page does not state it. Acceptable.
- **For 床狗 (recurring patterns).**
  - (1) A clarity fix made after translation re-paraphrased a CRO condition (F-1). Proposed rule: a status line says where the book stands against a CRO rule, never what action would breach it. Any edit to a CRO-related row after the audit mapping re-opens the L-009 check.
  - (2) An AMBER fix accepted on 17 Dec did not carry over to the next page (F-2). Proposed rule: make 按你嘅估算 the AMBER default in `templates/owner-brief.md` whenever the figures are Owner-supplied.
