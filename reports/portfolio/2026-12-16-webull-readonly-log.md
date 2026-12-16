# Webull read-only pull log, 2026-12-16

**CEO, after the Owner re-signed the Webull connector on 16 Dec.** Read-only `get_*` calls only. Account number and ID are withheld from this file (firm rule).

| Call | Result |
|---|---|
| Account list | one account, class INDIVIDUAL_MRGN (margin) |
| Balance | USD cash 660.40, settled 660.40; buying power 1,320.80 (margin; never used, CRO L-1); total HKD 5,159.71 |
| Positions | none |
| Order history, 1–16 Dec | one order: the Owner's own AVGO sale, 4 Dec, 2 shares, limit 330.22, filled |
| Open orders | none |
| Snapshots, bars, financials, QQQ top 10 | see `reports/equity/models/2026-12-16-googl-nvda/datapack.md` |

**What this does not show.** These calls show that reads work. They do not show that the connector cannot place orders: it lists order tools, which the firm never loads or calls (CLAUDE.md rule 1). That is a behavioural control, not a structural one. Ai 管理層's 25 Nov audit (Q-6) gap stays open.

**Not covered:** the Owner's other account (QQQ, about US$5,800 in total), which only the Owner can read.
