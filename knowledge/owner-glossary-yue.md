# Owner glossary: English → Cantonese (maintained by 翻譯官)

These are the firm's fixed terms for Owner-facing documents. Every term here is
already used in `strategy/v6.6/電腦待辦清單.md` and `README.md` (seeded
2026-11-27). The first time a term appears in a document, add the English in
brackets in the long detail files only. In Owner front pages and PDFs, give no English in brackets (Owner, 27 Nov). Commands, file names, tickers and numbers are never translated.

## Trading and orders

| English | Cantonese | Note |
|---|---|---|
| stop / stop-loss | 止蝕 | "system stop" = 系統止蝕 |
| stop order | 止蝕單 | |
| take-profit / target | 止盈 | |
| trailing stop | 移動止損 | Engine 2 (引擎二) |
| maximum limit price | 限價上限 | CRO N-15 |
| limit order | 限價單 | |
| DAY order (all-day) | 全日有效(DAY)/ 全日單 | |
| cancel-at-open | 開市冇成交就取消 | CRO F-3 option (a) |
| fill / filled | 成交 | record with `fill open` / `fill close` |
| position / slot | 倉位 | "2 slots" = 最多 2 倉 |
| stop new entries | 停開新倉 | CRO N-11 |
| trade list | 交易清單 | scanner section ① |
| paper trading / paper account | 模擬交易 / 模擬盤 | |
| shadow log | 影子記錄 | C-7 (B) |
| ledger | 記錄簿 | `ledger/` |
| short selling | 沽空 | |
| at the open / at the close | 開市 / 收市 | always give 美東 and 香港時間 |
| Engine 1 / Engine 2 | 引擎一 / 引擎二 | |

## Account and risk

| English | Cantonese | Note |
|---|---|---|
| margin / margin account | 孖展 / 孖展戶口 | |
| cash account | 現金戶口 | CRO C-6 |
| debit (negative cash) | 欠款 | |
| settled cash | 已交收現金 | |
| cash equivalent | 現金等價物 | CRO R-1 |
| liquid net worth (LNW) | 流動資產淨值(LNW) | |
| notional cap | 名義上限 | 10% |
| risk per trade | 每筆風險 | 1% |
| drawdown | 回撤 | |
| monthly breaker | 每月熔斷 | CRO C-10 |
| breach | 違規 | |
| blackout (no new positions) | 禁止開倉期 | E-1, E-2 |
| withholding tax | 預扣稅 | 30% on US ETF payouts |
| contract note | 成交單據 | V-1 |

## System

| English | Cantonese | Note |
|---|---|---|
| rules fingerprint | 規則指紋 | copy the 12 characters exactly |
| self-test | 自我測試 | V-2 |
| parity check | 對照測試 | V-3 |
| gate | 關卡 | V-1, V-2, V-3 |
| switch (go live) | 轉用 | `switch_date` |
| bull / bear market | 牛市 / 熊市 | SPY vs its 200-day line |

## Style

- Written Hong Kong Cantonese in Traditional characters: 嘅、咗、唔、喺、冇、佢、睇、搵.
- Full-width punctuation(,。:;())in Cantonese text; ASCII inside commands and code.
- CRO conditions: translate in full. In the long detail files, label them 「CRO 原文翻譯」 with the source path. In Owner front pages and PDFs, label them 「CRO 嘅全部條件」 with no path or code; the source path goes in the hand-off for the audit.

## Added 2026-11-27 (翻譯官's first job, the front page 先睇我.md)

| English | Cantonese | Note |
|---|---|---|
| print (earnings) | 業績公佈 | |
| close-basis stop | 收市價止蝕 | 老詹's stop for AVGO |
| planning gap | 規劃用跳空幅度 | the assumed −15% gap in CRO sizing |
| retrospective decision record | 事後補寫嘅決策紀錄 | |
| thesis | 投資論點 | |
| no adds | 唔准加注 | stronger form; older text says 唔加注 |
| alert (TradingView) | 警報 / 提示 | |
| two-source rule | 兩個來源規則 | CRO R-6 |
| open check | 開市檢查 | |
| switch day | 轉用日 | CRO R-5 |
| Task Scheduler | 工作排程器 | Windows label: copy as shown on screen |
| estimate | 估算 | add 「(估算)」 to every derived number (CLAUDE.md rule 5) |

## Added 2026-11-28 (V6.6 keep/retire decision brief, `reports/owner-summaries/2026-11-28-v66-decision.txt`)

| English | Cantonese | Note |
|---|---|---|
| retire (a system) | 退役 | CEO, 28 Nov |
| archive | 封存 | "archived, not deleted" = 封存,唔會刪除 |
| pause | 暫停 | |
| paper order | 模擬盤單 | |
| real fee | 真實收費 | as in 電腦待辦清單 D |
| committee record | 委員會紀錄 | |
| T-bill / plain T-bills | 美國國庫券 / 淨係買美國國庫券 | front pages and PDFs; older detail files keep "T-bill" |
| broker cash interest | 券商嘅現金利息 | 電腦待辦清單 says 閒置現金利息 |
| restart (re-activate) | 重新啟用 | "restart terms" = 重新啟用嘅條件 |
| Windows daily task | Windows 每日排程 | the task `schedule_v66.bat` creates |
| cloud task | 雲端排程 | |
| revoke (a token) | 作廢 | as on 先睇我 |
| leaked | 洩露咗 | |
| Webull | 微牛 | as on 先睇我 |
| "3 of 4 votes" | 4票有3票 | |
| "by <date>" | <日期>或之前 | inclusive; "before <date>" = <日期>前 |

## Added 2026-11-28 (Webull fee sheet, `reports/owner-summaries/2026-11-28-webull-fees.txt`)

| English | Cantonese | Note |
|---|---|---|
| commission | 佣金 | as on the Webull HK screen |
| platform fee | 平台費 | as on the Webull HK screen |
| regulatory fee | 證監會規費 / 規費 | on-screen label. *Derived, not verified:* it looks like the US SEC's fee on sells, but an overnight **buy** was also charged (2026-11-28 audit). Say 「似係…但未核實」 |
| detail fee page | 詳細收費頁 | Webull's 「詳細費用」 page |
| DAY (Webull screen label) | 「當日有效」 | same meaning as 全日有效(DAY) above; quote the screen label when you point to a Webull order |
| good-till-cancelled (GTC) | 長期有效 | plain word; the broker's own label may differ |
| overnight session | 夜盤 | Webull 全時段交易 orders can fill here |
| regular hours | 正常時段 | |
| spread and slippage | 買賣差價同滑價 | |
| promotion end date | 優惠完結日期 | |
| minimum fee per side | 每次買或賣最少收 | "per side" = each buy and each sell, not per round trip |

## Added 2026-11-28 (CRO V-1 ruling, `reports/risk/2026-11-28-v1-ruling.md`: README top box and 轉用條件; 電腦待辦清單 D1 and G3)

| English | Cantonese | Note |
|---|---|---|
| edge | 優勢 | "not proof of an edge" = 唔證明有優勢 |
| in-sample / out-of-sample (OOS) | 樣本內 / 樣本外 | |
| 90% confidence interval | 90% 區間 | as in README 第七節 |
| per side (detail files) | 每邊 | front pages and PDFs use 每次買或賣 (above) |
| assumed (cost) | 假設嘅 | bold it; the 10 bp spread and slippage is an assumption, not measured |
| HK-2 (realistic Hong Kong execution basis) | 按香港實際落單情況計(HK-2) | keep the code in detail files: V1-b and K-6 name the HK-2 row |
| slippage estimate | 滑價估算 | Messi, V1-b |
| primary (data) | 第一手 | |
| measured cost | 量度到嘅成本 | V1-b |
| re-review (CRO) | 重新審核 | |
| pricing page | 收費頁 | webull.hk/pricing |
| monthly reconciliation | 每月核對 | C-7 |
| switch conditions | 轉用條件 | CRO's 8-row table, 28 Nov; replaces the top box's five |
| supersede | 取代 | |
| written sign-off | 書面簽署 | |
| veto (real money) | 否決 | |
| 2022 universe | 2022 年股票名單 | K-6 |
| network approval | 批准連網 | K-6: SEC EDGAR or the issuer |
| stop persistence | 止蝕單持續有效 | switch condition 7 |
| working (order) | 掛緊 | "working stop" = 掛緊嘅止蝕單 |
| expired (order) | 已失效 | not yet checked against the Webull screen label |
| re-place (an order) | 重新落 | |
| validity (order field) | 有效期 | Webull screen label, quote it 「有效期」 |
| keep (V6.6), KEEP | 保留 V6.6 | Owner's 28 Nov decision; the decision page called this option 暫停 |
| binding | 一定要遵守 | |
| resume paper | 恢復模擬盤 | |
| real account (app) | 真戶口 | as in 電腦待辦清單 G3 |
| cap A | 上限 A | the 10% notional cap; not B1 (A), the account choice |

## Added 2026-12-06 (MRVL vs AMD committee brief, `reports/owner-summaries/2026-12-06-mrvl-amd.txt`)

| English | Cantonese | Note |
|---|---|---|
| swing trade | 短線 | one word in every place; "short trades" = 做短線, never 沽空 |
| long-term (investment) | 長線 | |
| long-term holding | 長線持倉 | 排版師 proposed 長線持股; 持倉 keeps "holding" as broad as the English (see next row) |
| holding / every holding | 持倉 / 全部持倉 | as in 電腦待辦清單 (「睇餘額、持倉」). Not 持股, which can read as shares only and narrow what the Owner discloses |
| total liquid assets (Owner-page wording for LNW) | 流動資產淨值 | front pages and PDFs: gloss once, in the top block only, as 流動資產淨值(所有戶口加埋), as on 先睇我; no "LNW" |
| the next US open | 下一個美股開市 | keep 「美股」: it must not read as Webull's overnight session (夜盤) |
| "not now" (committee verdict) | 暫時唔買 | |
| "not recommended" | 唔建議 | |
| price level (committee trigger) | 價位 | "the committee looks again" = 委員會會再睇; "low enough to consider buying" = 先低到可以考慮買 |
| buy signal | 買入訊號 | |
| estimate of value | 公司估算嘅價值 | |
| trading day | 交易日 | "the 30th trading day" = 第30個交易日 |
| addendum (CRO) | 補充 | as in 電腦待辦清單 (「CRO 12-3 補充」) |
| CRO review (4 Dec MRVL/AMD) | CRO 12月4日檢討 | CEO wording, 6 Dec; the file is a pre-review, which 電腦待辦清單 B3 calls 預審 |

## Added 2026-12-11 (model and value brief, `reports/owner-summaries/2026-12-11-model-and-value.txt`)

| English | Cantonese | Note |
|---|---|---|
| undervalued | 被低估 | the Owner's own word (10 Dec request) |
| 200-day line | 200 日線 | as in 電腦待辦清單 (「SPY 喺 200 日線下面」). Not 200日平均線. "above / below the line" = 喺 200 日線上面 / 下面 |
| flagged (by the model) | 揀出 | **never 訊號**: names the model flags with its market gate closed are not signals |
| what-if list | 假設清單 | "not a buy list" = 唔係買入清單 |
| less strict / stricter method (valuation) | 較寬鬆嘅計法 / 較嚴格嘅計法 | "the firm's two methods" = 公司兩種計法. Use the same pair everywhere on a page. Don't print 折現率 unless it is glossed once in plain words |
| the veto lifts | 解除否決 | "vetoes ... for now" = 暫時否決. "lifts only at" = 淨係可以喺…解除否決 (can, not will) |
| ordinary trade | 普通交易 | a trade through the firm's full process, not because of a model signal |
| results-date check | 業績公佈日檢查 | the firm's check for earnings blackouts |
| CIO | CIO | a title: copy it as is, like CRO. Never 「公司」 |
| rule in writing (CIO) | 書面決定 | |
| no proven edge | 冇證明到有優勢 | see "edge" above |
| a daily close at or below | 收市價等於或低過 | |
| committee vote | 委員會批准 | |
| decision record | 決策紀錄 | |
| after checks | 查核後 | |
| CRO review (10 Dec value picks) | CRO 12月10日檢討 | as for 4 Dec |
| AI stocks | AI 股 | the CRO's AI list; 電腦待辦清單 also says AI 相關股 |
| left out (of a screen) | 冇計埋 | |

## Added 2026-12-11 (META brief, `reports/owner-summaries/2026-12-11-meta.txt`)

| English | Cantonese | Note |
|---|---|---|
| mid-session (price) | 盤中 | "META, 11 Dec, mid-session" = META,12月11日盤中; not a close |
| daily close (trigger tile) | 收市價 | "US$X or below" = US$X 或以下; see "a daily close at or below" above |
| best case (valuation) | 最好情況 | "the firm's best case" = 公司估算嘅最好情況 |
| "at any size and in any account" (veto) | 買幾多都唔得,用邊個戶口都唔得 | |
| "already counts on it" (price) | 已經計埋 | name what is counted: 已經計埋呢個潛力 |
| building AI data centres | 起 AI 數據中心 | plain words for AI capex; don't print 資本開支 on front pages |
| the cash its business made | 業務賺返嚟嘅現金 | plain words for operating cash flow; don't print 經營現金流 |
| building costs | 建設開支 | |
| staff share pay | 員工股票薪酬 | plain words for stock-based pay |
| cash flow | 現金流 | don't print 自由現金流 on front pages |
| selling new shares (to raise money) | 發新股 | not Meta's planned Class C share: see next row |
| planned new share (Meta's Class C) | 新一類股 | **not 新股**: in Hong Kong 新股 reads as an IPO. Not 發新股 either (raising money) |
| non-voting share | 冇投票權嘅股 | |
| 2-for-1 split | 一拆二 | |
| "for either share" (old or new class) | 兩種股都一樣 | |
| lawsuit | 官司 | "a lawsuit may delay it" = 有單官司可能令佢延遲 |
| legal bills | 官司開支 | |
| young users | 年輕用戶 | |
| analysts | 分析員 | |
| ad prices | 廣告價錢 | |
| apps (Meta's) | App | as in 電腦待辦清單 (「模擬盤嘅 App」) |
| "turn margin off" | 關咗孖展 | |
| part of a share (fractional share) | 唔夠一股嘅碎股 | 碎股 alone can read as a Hong Kong odd lot; always gloss it |
| options | 期權 | traded options only. A choice ("option B") = 方案: see 2026-12-16 |
| "does not get round the veto" | 都避唔開否決 | |
| "the firm pauses all new AI-stock buys" (front pages) | 公司暫停買入任何 AI 股 | plain words for the E-2 window. 禁止開倉期 can read as new positions only; the English also covers adding to a holding |
| results pause / "the pause" | 暫停期 | "until the first full trading day after its results has closed" = 要到業績公佈後第一個完整交易日收市先結束. Never shorten to 業績後一日 |
| "the earliest date, not a buy date" | 最早日期,唔係買入日期 | |
| "Main points only" | 只列重點 | as on the 6 Dec page |
| CRO review (11 Dec META) | CRO 12月11日檢討 | as for 4 and 10 Dec |
| New York (time) | 紐約 | Hong Kong time first: 香港時間晚上10:30(紐約早上9:30). Times stay as digits |
| "3.6 billion" | 36億 | the only unit change on the META page |

## Added 2026-12-16 (valuation-rules decision brief, `reports/owner-summaries/2026-12-13-rules-review.txt`)

| English | Cantonese | Note |
|---|---|---|
| option (a choice: option A, B, C, D) | 方案 | "option B" = 方案 B. **Never 期權**, which means traded options (row above) |
| options paper (CIO) | 方案文件 | "the 13 Dec options paper" = 12月13日嘅方案文件 |
| the firm's value test | 公司嘅估值規則 | |
| safety test | 安全測試 | the firm's first test: protection against permanent loss. "fails" = 過唔到; "pass" = 過關 |
| required return / "the return it asks of a stock" | 要求嘅回報 | always the full phrase: a bare 回報 can read as the return a stock earns. Don't print 折現率、資本成本 or 貝他 on front pages |
| measured risk | 量度到嘅風險 | |
| how much a stock swings against the market | 股價相對大市嘅波動 | "0.9 times the market" = 大市嘅0.9倍; "about 1.5 times" = 大市嘅大約1.5倍 |
| below value | 低過價值 | "20% or more" = 20% 或以上 |
| discount (how far below value) | 折扣 | chosen over 折讓; one word in every place on a page |
| lead over rivals (replaces "moat") | 領先對手 | strong lead = 對手好難追; some lead = 比對手有啲領先; "no lead, or a shrinking one" = 冇領先,或者領先緊縮細; "counts as shrinking" = 算係領先緊縮細. Don't print 護城河、闊 or 窄 |
| lead label (菲比斯's rating) | 領先評級 | |
| where losses are likeliest | 最易蝕錢嘅情況 | |
| 10-year US government bond rate | 美國10年期國債息率 | "bond rate" = 國債息率; "at recent bond rates" = 按最近嘅國債息率 |
| percentage points | 百分點 | "2 to 4 points" = 2至4個百分點 |
| buy price (valuation level) | 買入價位 | see "price level" = 價位. **Never 買入訊號**: it is not a signal |
| stay in force | 繼續有效 | |
| "no 12% price counts as a buy price any more" | 所有用12%計嘅價位都唔再當係買入價位 | keeps "as buy prices": they lapse as buy prices, not as figures |
| "no falling back to 12%" | 唔會退返用12% | |
| ruling (CRO) | 裁決 | "a new ruling from the CRO" = CRO 重新裁決; "in full" (box label) = 全文 |
| "that governs" | 以此為準 | |
| the CIO's paper | CIO 份文件 | "the CIO's written ruling" = CIO 書面決定 (row "rule in writing" above) |
| "holds at any price" (veto) | 去到咩價都唔會解除 | |
| filed (figures) | 存檔 | "first figures" = 第一批數字 |
| re-set (quarterly) | 重新計 | "every three months" = 每三個月 |
| "stands still" (price) | 唔郁 | |
| the last close | 上一個收市價 | |
| cap on total risk | 總風險上限 | "may risk at most 5% of your total liquid assets" = 最多只可以冒你流動資產淨值5%嘅風險; "all open positions together" = 全部持倉加埋 |
| environment settings (network) | 你個環境設定入面嘅網絡設定(允許嘅網站) | CEO wording, 13 Dec. "allow <host>" = 加入 <host> (the host names to add) |
| connector | 連接器 | "sign in to the Webull connector again" = 喺 claude.ai 嘅連接器設定入面重新登入 Webull (CEO wording). From 16 Dec (CEO): write "Webull" everywhere on Owner pages, never 微牛, so one app has one name |
| read-only | 只讀 | "read-only access" = 只讀權限 only when a filed note shows the tool has no order function; otherwise "(只讀)" after the verb (Ai 管理層, 16 Dec) |
| sign in again | 重新登入 | |
| company filings | 公司申報文件 | |
| extra conditions (菲比斯's add-ons) | 附加條件 | |
| the firm's auditor | 公司嘅審核員 | |
| drafts | 起草 | |
| "as first written" | 按最初嘅寫法 | |
| "best first" | 由好到差排列 | |
| "might pass" | 可能過關 | |
| most likely | 好大機會 | |
| Optional | 可選 | |
| the AI's agents | AI 嘅各個角色 | |
| "not independent agreement" | 唔算獨立嘅共識 | |
| "No option is shown to earn more" | 冇證據顯示任何一個方案賺得多啲 | |

## Added 2026-12-17 (Google and Nvidia front page, `reports/owner-summaries/2026-12-17-googl-nvda.txt`)

| English | Cantonese | Note |
|---|---|---|
| Futu (the Owner's second broker) | Futu | Latin letters in every place, never 富途 (the Owner's own word, 17 Dec; one app, one name, as for Webull from 16 Dec). If the Owner's screen shows a Chinese name (富途牛牛) or moomoo, ask the CEO before changing it |
| total liquid assets (Owner pages from 17 Dec) | 流動資產淨值 | gloss once, in the top block only, as 流動資產淨值(Webull 加 Futu). **Replaces 所有戶口加埋**: money outside the two accounts is living expenses and is not counted (`config/portfolio.yaml` :27-28). Later lines print 流動資產淨值 with no gloss |
| "Full report" (the Owner's words, 17 Dec) | 完整報告 | |
| "send ... by chat" / "tell ... by chat" | 喺對話入面傳… / 喺對話入面話 AI 知 | |
| shares (number held) | 股數 | |
| cost (of a holding) | 成本 | |
| date bought | 買入日 | 排版師 proposed 買入日期; the short form keeps the top-block list to one printed line. Either is correct |
| cash per currency | 每種貨幣現金 | |
| "settled or not" (cash) | 交收咗定未 | plain form of 已交收定未交收. "settled cash" stays 已交收現金 |
| margin interest | 孖展利息 | |
| account number | 戶口號碼 | "No account number" = 唔要戶口號碼 |
| "accept or decline in writing" | 書面接受或拒絕 | |
| sell level (a price that triggers a sale) | 賣出價位 | see "price level" = 價位 |
| weekly close | 每週收市價 | the week's last session |
| "same time" (same deadline as the row above) | 同一時間 | CEO wording, 17 Dec, when the full deadline does not fit |
| "by <time>" / "by the US close" | <時間>前 / 美東…收市前 | a close is one moment: as in 電腦待辦清單 (「收市前」) and 排版師's 「仍然要喺…前出」. Whole dates keep <日期>或之前 (row "by <date>" above). 翻譯官, 17 Dec: CEO to confirm |
| red box | 紅框 | |
| "the CRO's two QQQ conditions" (box label) | CRO 對 QQQ 嘅兩個條件 | "in full" = 全文. Not 「CRO 嘅全部條件」 when the box holds only some of the CRO's conditions |
| bond-rate source | 國債息率來源 | the data source for the 10-year rate |
| "not now" (the Owner's own answer) | 暫時唔要 | the Owner's answer, 17 Dec. A committee verdict stays 暫時唔買 (row above) |
| the firm's method (valuation) | 公司嘅計法 | "passes only if" = …先過關 |
| profit a share | 每股盈利 | "over the last 12 months" = 過去12個月 |
| investment gains | 投資收益 | 排版師's 持有其他公司股份嘅收益 fits the longer wording "gains on shares it owns" |
| conflict of interest | 利益衝突 | |
| "is reported to have invested in" | 據報有投資 | |
| "a return was announced" (a chief executive) | 宣布復職 | resigned = 辭職 |
| quarterly report | 季度報告 | "came late" = 遲咗交 |
| US probes | 美國當局嘅調查 | covers federal and state |
| export fines | 出口罰款 | "reasonably possible" = 有合理可能; "cannot be estimated" = 估計唔到; "amount unknown" = 金額未知 |
| running costs | 營運開支 | plain words for operating expenses |
| share of sales | 佔收入嘅比例 | |
| for information only | 只供參考 | |
| "each enough on its own" (the CRO's reasons) | 每個否決理由,單獨都足夠 | names them as veto reasons, so the line cannot read as "enough to buy" |
| reopen (a stock) | 重新考慮 | |
| CRO review (17 Dec Google and Nvidia) | CRO 12月17日檢討 | as for 4, 10 and 11 Dec |
| holdings list (a fund's own contents) | 持股名單 | **not 持倉**, which is the Owner's holdings. "from Invesco or Nasdaq" = Invesco 或 Nasdaq 出嘅: 出嘅 names the issuer. Don't write 「Invesco 嘅 QQQ…」, which can read as "Invesco's fund" and leave the source open |
| GICS sector weights | GICS 行業比重 | keep GICS by name: Nasdaq's own classification is not GICS |
| "the ranges for each kind of holding" | 每類持倉嘅比例範圍 | |
| sector limit | 行業上限 | |
| AI-group limit / AI-stocks-together limit | AI 股合計上限 | the CRO's cluster test |
| "at a larger size" (QQQ) | QQQ 再大啲 | |
| "same-day read-only export from Futu" | 同一日由 Futu 導出嘅只讀資料 | 只讀 is right: the script has a filed self-audit and no order function |
| export (from the broker app) | 導出 | "The export:" (how to do it) = 導出方法: |
| "more if it opens lower" | 開市價再低就蝕多啲 | loss = 蝕 |
| "never lowered" (a level) | 永遠唔會調低 | "raises" = 調高 |
| "a new dated report" | 註明日期嘅新報告 | |
| funding rules (CRO) | 資金規則 | "sells included" = 包括賣單 |
| news reports | 新聞報道 | |
| open order (pending, not filled) | 掛單 | "any other positions or orders" = 有冇其他持倉或掛單 (Ai 管理層, 18 Dec) |
| "the firm's" under a company heading | 本公司嘅 | use 本公司 where a plain 公司 could be read as the company named above (Ai 管理層, 18 Dec); a plain 公司嘅 stays fine before any company heading |

## Added 2026-12-25 (daily briefing, `reports/owner-summaries/2026-12-25-daily-briefing.txt`)

| English | Cantonese | Note |
|---|---|---|
| daily briefing | 每日簡報 | "the CEO's 25 Dec briefing" = CEO 12月25日嘅簡報 |
| open items (waiting on the Owner) | 未完成嘅事 | "Two open items" = 有兩件事未完成 |
| "no rush" | 唔急 | |
| "sell or keep?" | 賣定留? | |
| no deadline | 冇死線 | top-block form 「{action} —— 冇死線(大約 N 分鐘)」 |
| reward share (Nvidia, given by Webull) | Webull 送嘅 Nvidia 碎股 | later 「Webull 送嘅碎股」. Printed without the 唔夠一股 gloss on 25 Dec: "Webull 送嘅" and a US ticker (no board lots) rule out the odd-lot reading (排版師). Everywhere else keep the gloss (row "part of a share" above) |
| "recommends selling" | 建議賣 | |
| "part N of its <date> ruling" (CRO) | CRO <日期>裁決第N部分 | e.g. CRO 12月23日裁決第4部分; as for 檢討第6部分 on 17 Dec |
| biggest exposure | 最大嘅風險集中 | "bigger risk" = 更大嘅風險 (17 Dec) |
| "For you:" (top-5 lead-in) | 對你: | the same lead-in on every item |
| US–China trade truce | 中美貿易休戰 | "is extended to" = 延長到 |
| chip-export bill | 晶片出口法案 | |
| Trump | 特朗普 | Hong Kong usage |
| "Trump's decision on it is due by <date>" | 特朗普對法案嘅決定,限期係<日期> | neutral: no "sign or veto", and no 要決定 (which can read as "must act") |
| "Reports conflict on which way Trump will go" | 報道互相矛盾,未知特朗普會點揀 | never print either reported quote |
| threatens (a government) | 揚言 | |
| "resolute countermeasures" | 「堅決反制措施」 | keep the quote marks: the reports' wording |
| AI chip makers | AI 晶片公司 | "a large part of QQQ" = 佔 QQQ 好大部分 |
| Iran | 伊朗 | "attacks on Gulf shipping continue" = 繼續襲擊海灣船隻 |
| Gulf shipping | 海灣船隻 | |
| "no talks known" | 暫時未見有談判 | not 冇談判, which is stronger than the source |
| oil / inflation / rates | 油價 / 通脹 / 利率 | "higher oil means inflation" = 油價升會帶嚟通脹 |
| "pressure QQQ" / "main pressure" | 壓住 QQQ / 主要壓力 | |
| rate rise | 加息 | |
| "Markets see about an 86% chance" | 市場估…嘅機會大約86% | the odds are the markets', not the AI's |
| "<name>'s view, not a forecast" | <name> 嘅睇法,唔係預測 | keep 唔係預測 in every version |
| growth (economic) | 經濟增長 | |
| S&P | S&P | Latin letters (CEO, 25 Dec). 排版師 proposed 標普; not used |
| credit rating | 信貸評級 | "cut to" = 降到; AA− is copied as it is |
| "stays vetoed" | 仍然被否決 | 排版師's 仍然否決 can read as "still vetoes"; 被 keeps it passive |
| watch level / warning price (CRO, QE-6) | 警戒價位 | see "price level" = 價位. The firm tells the Owner; nothing is sold. **Never 止蝕 or 賣出價位** |
| floor (the CRO's cash minimum) | 下限 | "the CRO's floor of 10% of your total liquid assets" = CRO 嘅下限…下限係你流動資產淨值嘅10% |
| "what you paid" | 你嘅成本 | see "cost" = 成本 |
| "not checked" (a figure) | 未核實 | |
| "no new risk alert" | 冇新嘅風險警報 | |
| "The CRO's rule, in full" (one rule, not a box) | CRO 嘅規則全文 | a full set of conditions stays 「CRO 嘅全部條件」 |
| "the firm tells you the same day it sees it" | 本公司見到嗰日就會話你知 | **never 收市當日**: the firm sees a close only when you message it or at a check-in (CRO 23 Dec ruling :59; L-014) |
| "you decide" | 由你決定 | |
| "nothing is sold automatically" | 唔會自動賣出任何嘢 | keeps "nothing"; 唔會自動賣出 alone leaves the subject to the reader |
| US central bank | 聯儲局 | one name per page; 美國央行 is also correct |
| minutes (central bank) | 會議紀錄 | |
| "key date" | 重要日子 | |
| "US markets reopen" | 美股重開 | |
| half day (market) | 半日市 | "Thursday's half day" = 12月24日星期四半日市 |
| closed (a market, all day) | 休市 | |
| "US hours" (stock market) | 美股交易時間 | the source (CEO 25 Dec :43) means stock-market hours; the bond market's early close is known |
| "not confirmed" | 未確認 | |
| watchlist | 觀察名單 | |
| "none on file before <date>" (results) | <日期>前暫時未有公佈日期 | |
| "from news searches" | 嚟自新聞搜尋 | |
| official sites | 官方網站 | "were blocked" = 開唔到 |
| economic items | 經濟資料 | |
| "extracts from search results" | 搜尋結果摘錄 | |
| "Research, not investment advice" | 研究,唔係投資建議 | only when the English drops "and decision support"; otherwise 研究同決策支援,唔係投資建議 |
| "Hong Kong time first" | 先列香港時間 | |

## Added 2026-12-29 (daily briefing, `reports/owner-summaries/2026-12-29-daily-briefing.txt`)

| English | Cantonese | Note |
|---|---|---|
| "No market action is needed" | 唔使喺市場做任何嘢 | not a bare 冇 when the top block still holds requests |
| "Two requests, no rush" | 有兩樣嘢想你傳嚟,唔急 | both requests are things for the Owner to send |
| arrival date (Webull reward share) | 到帳日期 | Webull's own word (terms §5.2: 「贈股到帳當日」). "the date your Nvidia share arrived" = 你啲 Nvidia 碎股嘅到帳日期 |
| Webull menu path to the reward | 菜單 → 快捷入口 → 我的獎勵 | on-screen labels: copy character by character, with the arrows and spaces of the English row; add no 【】 or 「」 |
| "Recorded: you keep … and decline …" (the Owner's decision) | 已記錄你嘅決定:留低…,亦拒絕… | 你嘅決定 keeps it the Owner's recorded decision; a bare 你留低… can read as an instruction |
| keep (a holding, the Owner's choice) | 留低 | |
| "decline the 108.00 exit" | 拒絕108.00嘅賣出價位 | see "sell level" = 賣出價位 (17 Dec) |
| "The CRO's rule for this decision: part N of its <date> ruling, in full there" | CRO 對呢個決定嘅規則,全文喺 CRO <日期>裁決第N部分 | a pointer: print no clause of the rule |
| voucher (Webull) | 現金券 | Webull's own word (「500現金券禮包」). "Webull vouchers" = Webull 現金券 |
| "up to" (an amount) | 最多 | |
| "not guaranteed" | 冇保證 | |
| "a sale cancels the rest" (vouchers) | 一賣出嗰啲碎股,餘下全部取消 | names what is sold. Webull's terms: 「不能獲發餘下所有現金券」. A Webull term, not a CRO condition |
| "the CRO's rule on buys that use a voucher" | CRO 對用現金券買入嘅規則 | names the topic only |
| becomes law | 成為法律 | **never 簽署**: the chip bill becomes law without a signature (as on 25 Dec, audit F-3) |
| "reports differ" | 報道講法唔一致 | 25 Dec's "reports conflict" = 報道互相矛盾 |
| countermeasures (not quoted) | 反制措施 | no quote marks unless the line quotes a report (then 「堅決反制措施」, 25 Dec) |
| "has named none" | 但未講明係乜 | |
| says (a government or armed force; unconfirmed) | 話 | weaker than 揚言 ("threatens"); never 證實 |
| "CNBC reports" | CNBC 報道 | |
| "a search extract only" | 只係搜尋結果摘錄 | |
| strike (military) | 襲擊 | |
| Cuba | 古巴 | |
| "spiked, then settled lower" (oil) | 急升,之後回落 | 回落 = fell back, true on either reading of "settled lower". Use 收低 only when the source means "closed below the day before" |
| Strait of Hormuz / Hormuz | 荷姆茲海峽 | Hong Kong press form; 霍爾木茲海峽 is also seen. One name per page |
| Iran's Revolutionary Guard | 伊朗革命衛隊 | |
| "hit mines" | 觸雷 | |
| "five more tankers" | 又有五艘油輪 | |
| UK Maritime Trade Operations (UKMTO) | 英國海事貿易行動辦公室 | CEO, 29 Dec (排版師 proposed 英國海事貿易行動處). Owner pages print the Chinese name only, with no English or code |
| US Central Command (CENTCOM) | 美軍中央司令部 | the command's Chinese name is 中央司令部; not 中部司令部. Owner pages print the Chinese name only |
| "Not confirmed by X or Y" | X 同 Y 都未確認 | neither has confirmed |
| US 2-year bond sale (Treasury auction) | 美國2年期國債拍賣 | the digit is copied, as in 10年期. 排版師 proposed 兩年期 |
| rate (bond auction) | 息率 | see "bond rate" = 國債息率 |
| "highest since <month> <year>" | <year>年<month>月以嚟最高 | e.g. 2024年5月以嚟最高 |
| "US stocks trade a full day" | 美股全日交易 | the opposite of 半日市 |
| "<date> ruling, part N, and <date> ruling, part M" (CRO) | CRO <日期>裁決第N部分同<日期>裁決第M部分 | one CRO for both pointers; 同 carries "and" |

## Added 2026-12-29 (sector momentum page)

Page: `reports/owner-summaries/2026-12-29-industry-momentum.txt`.

| English | Cantonese | Note |
|---|---|---|
| sector | 行業 | as in GICS 行業比重 (17 Dec). "all nine" = 全部九個行業; "broad sectors" = 大類行業, only where the page contrasts them with narrower industries |
| momentum | 動力 / 動力效應 | "show momentum" = 有動力效應. Not 動量 or 動能: one word on every page |
| "Not shown" (a test verdict) | 未能證明有 | **never** 證實冇 or 失敗. "is not proof that none exists" = 唔等於證明咗冇 |
| "did not beat" / trailed | 贏唔到 / 跑輸 | |
| bets / "the bigger the bets" | 注碼 / 注碼愈大 | size of each position. **Not 加注**, which means adding to a holding |
| bigger positions / raise the position size | 倉位大啲 / 加大每個倉位 | each position's size, not the number of positions |
| gap (between two results) | 相差 / 差距 | in 百分點 |
| test version (variant) | 測試版本 | |
| worst drop | 最大跌幅 | plain words for maximum drawdown on Owner pages; 回撤 stays in detail files |
| month-end prices / within a month | 月底價格 / 月內 | |
| after costs | 已扣成本 | |
| "No order follows" | 因此冇任何單要落 | |
| override (the Owner, a CRO veto) | 推翻 | "the Owner may override" = 你可以推翻 (Owner = 你, audited 25 Dec). 可以 = may; never 應該 |
| "item N" of a CRO ruling | 裁決第N項 | "part N" stays 第N部分 |
| "still stand" (rules) | 仍然有效 | |
| fragile (a test) | 脆弱 | |
| price data refreshed | 更新咗價格數據 | |
| hindsight | 「事後孔明」 | "hindsight flattered X" = 「事後孔明」令 X 睇落好過實際 |
| "Likely result: a fail" | 結果好可能係過唔到關 | likely = 好可能; most likely = 好大機會 (16 Dec) |
| required (before real money) | 必須 | |
| filing (SEC) | 申報文件 | |
| Period of report (SEC page) | Period of report(報告期) | English first, because the SEC page is in English. The label is not yet checked against the screen |
| 95% range | 95% 區間 | as for 90% 區間 |
| dividends (of a fund) | 股息 | |
| "Markets cannot be reliably predicted" | 市場係冇辦法可靠預測嘅 | |

## Added 2026-12-29 (long-term plan sheets)

Pages: `reports/owner-summaries/2026-12-29-long-term-plan.txt` and `reports/owner-summaries/2026-12-29-long-term-plan-conditions.txt`.

| English | Cantonese | Note |
|---|---|---|
| long-term plan | 長線計劃 | |
| core (QQQ core) | 核心持倉 | "core buys" = 核心持倉嘅買入 |
| the book / the whole book | 投資組合 / 整個投資組合 | all investment accounts together, living money not counted (LC-2). "your investments" on front pages = 你嘅投資 |
| living costs / living money | 生活費 | "12 months of living costs" = 12個月生活費; "put aside" = 預留 |
| both trading accounts | 兩個交易戶口 | |
| new savings | 新儲蓄 | "goes to cash" = 留做現金 |
| "Assumptions, not forecasts" | 呢啲係假設,唔係預測 | |
| bad case | 壞情況 | **never 最壞情況** (worst case) |
| "2000–02 again" | 2000–02年重演 | |
| ahead / lead (between two returns) | 領先 | opposite of 跑輸. Not 領先對手, which is about a company's rivals (16 Dec) |
| "loosens limits" | 放寬上限 | |
| written yes / say yes in writing | 書面同意 | "only if" = 只有…先. Never word it as already given |
| government money fund | 政府貨幣市場基金 | as in 電腦待辦清單 (R-3) |
| "US Treasury bills of one year or less" | 一年期或以下嘅美國國庫券 | |
| lump sum | 一筆過大額買入 | "no lump sums" = 唔准… |
| carried forward (unspent money) | 滾存到之後 | "not carried forward" = 唔可以咁樣滾存. Not 留落去: it reads like 留做現金 (stay in cash), which is the opposite case in LC-3 |
| core buy | 核心持倉嘅買入 | |
| "if the fall reaches 40%" | 如果跌幅達到40% | a fall OF 40%. **Never 跌到40%**, which can read as a fall TO 40% |
| the cap in force | 當時生效嘅上限 | |
| whole share | 完整一股 | |
| one-day risk limit | 單日風險上限 | plain words for VaR on Owner pages |
| peak (of the book) | 最高位 | |
| "counts in full" | 全數計入 | |
| linked holdings (cluster) | 互相關連嘅持倉 | |
| exit price (stop) | 離場價位(止蝕) | |
| "falls through" a limit | 跌穿 | |
| "exception only" (the Owner's 23 Dec choice) | 「只作例外」 | |
| reverse (an earlier choice) | 推翻 | |
| order ticket | 單 | "prepare orders" = 準備…嘅單; the Owner places it |
| the case against | 反對理由 | |
| US estate tax / your estate must file | 美國遺產稅 / 你嘅遺產必須申報 | 申報 = file; it does not say tax is due |
| US person (tax) | 「美國人士」(稅務定義) | "not a US person" = 唔係「美國人士」(稅務定義) |
| tax adviser | 稅務顧問 | |
| "not financial or tax advice" | 唔係財務或稅務建議 | the plain "not financial advice" stays 唔係投資建議 |

## Added 2026-12-30 (own QQQ plan)

Page: `reports/owner-summaries/2026-12-30-own-qqq-plan.txt`.

| English | Cantonese | Note |
|---|---|---|
| "Not advice to buy" | 唔係建議你買入 | keep it wherever the English has it |
| advice (the CRO's, on the Owner's own buys) | 意見 | not 建議: 「John 嘅建議」 on a buying page can read as John advising a buy |
| "does not bind your own buys" | 對你自己嘅買入冇約束力 | |
| probably | 好可能 | not certain; never 一定 |
| buying power (Webull app label) | App 話你可以買到幾多 | a plain description, no quote marks. The app's Chinese label has not been seen; replace this once the Owner's screen shows it |
| cross-currency purchasing power (Webull app label) | 用其他貨幣餘額去買 | as above; add (字眼可能唔同) |
| change HKD to USD by hand | 自己手動將港元兌換做美元 | |
| "shows as settled" | 顯示已交收 | |
| "below zero" (a currency) | 低過零 | "clear it that day" = 當日就要清 |
| add money and convert it, or sell | 存錢再兌換,或者賣出持倉 | 持倉 is named so "sell" cannot read as selling a currency |
| help pages (a broker's) | 說明頁 | "read through search only" = 只係透過搜尋睇過 |
| cash minimum (CRO) | 下限 | as "floor" (25 Dec) |
| all into QQQ / cash first (ways to split savings) | 全部放入 QQQ / 先儲現金 | |
| the usual amount | 平時嘅金額 | |
| conditions sheet | 條件頁 | the 29 Dec sheet with LC-1 to LC-8 |
