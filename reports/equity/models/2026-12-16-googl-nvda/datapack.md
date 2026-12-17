# GOOGL + NVDA data pack (2026-12-16)

**Source:** Webull, read-only connector, pulled 16 Dec 2026 by a helper limited to `get_*` tools. Files in `webull/` are saved exactly as returned.
**Write check (CEO, 16 Dec, after the pull):** read-only order history 1–16 Dec shows one order only, the Owner's own AVGO sale of 4 Dec (2 shares, limit 330.22, filled). Open orders: none. No agent placed, changed or cancelled any order.

## Files (`webull/`)
| File | Content |
|---|---|
| `GOOGL_bars.json`, `NVDA_bars.json`, `SPY_bars.json`, `QQQ_bars.json` | 520 daily bars each, 2024-11-18 to 2026-12-15 |
| `*_is_q.json` / `*_is_a.json` | income statement, 8 quarters / 5 years |
| `*_bs_q.json` | balance sheet, 2 quarters |
| `*_cf_q.json` / `*_cf_a.json` | cash flow, 8 quarters / 5 years |
| `*_ind_q.json` | financial indicators, quarterly |
| `*_earnings.json` | last two reported quarters, EPS and revenue v estimate |
| `*_targets.json`, `*_rating.json` | analyst targets and ratings (**valuation must not open these**; see rules) |
| `QQQ_holdings.json` | QQQ top 10 only, Webull update time 2026-12-16 11:12 UTC |

**Spot-check (CEO):** each file's last daily close equals the same-day snapshot's previous close: GOOGL 262.57, NVDA 119.22, QQQ 626.53, SPY 688.57 (2026-12-15).

## Betas (`betas.py` → `betas.json`): 2-year weekly v SPY (erratum 2026-12-13 window), Blume = 0.67 × raw + 0.33
| | Weeks | Raw β | Blume β | Corr. | Ann. vol (weekly) |
|---|---|---|---|---|---|
| GOOGL | 108 | 1.246 | 1.165 | 0.596 | 34.4% |
| NVDA | 108 | 2.043 | 1.698 | 0.724 | 46.4% |
| QQQ | 108 | 1.268 | 1.179 | 0.951 | 21.9% |

## Snapshot, 16 Dec 2026, regular session (intraday, not a close)
| | Price | 52-week range | Snapshot P/E | EPS TTM | Shares outstanding |
|---|---|---|---|---|---|
| GOOGL | 264.73 | 262.07 – 407.79 | 13.82 | 19.1543 | 10,975,783,486 (class A line; total 12,294,000,000) |
| NVDA | 121.65 | 119.11 – 242.98 | 13.07 | 9.3068 | 23,023,663,738 (total 24,000,000,000) |
| QQQ | 637.92 | 554.41 – 762.86 | | | |
| SPY | 695.88 | 626.11 – 781.62 | | | |

**Flag for 巴爺爺 and 𢦀鳩仔 (CEO, not a finding):** GOOGL's reported EPS for FY2026 Q2 was 9.11 against an estimate of 2.90 (`GOOGL_earnings.json`). A gap that size usually means a non-operating item. Check whether the TTM EPS behind the 13.8 snapshot P/E includes it before using any P/E.

## QQQ top 10 (Webull, % of fund)
AAPL 8.56 · MSFT 5.61 · NVDA 5.14 · AMZN 4.84 · MU 4.15 · META 3.50 · TSLA 3.44 · AMD 3.35 · SPCX 3.16 · AVGO 2.98 (sum 44.75%). **Neither Alphabet line is in the top 10**, so on this list each is at most 2.98%. That is unexpected for a company of Alphabet's size; confirm against the issuer's full list (Invesco) before relying on it. invesco.com and indexes.nasdaqomx.com are blocked from this session (16 Dec).

## Not available here
- 10-year Treasury yield (home.treasury.gov, fred.stlouisfed.org blocked): option B's required return cannot be computed; only a break-even yield can.
- Full QQQ holdings (see above).

## 10-year yield check (CEO, 16 Dec, after the Owner chose B)
`webull/TNX_snapshot_2026-12-16.json`: Webull read-only snapshot of `TNX` (category US_INDEX), saved as returned. Its `last_trade_time` 1712343594400 is 2024-04-05 21:39:54 UTC, so the feed is stale and is **not** a 10-year source. No 10-year figure enters any valuation.
