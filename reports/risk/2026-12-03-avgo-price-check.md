# AVGO price check before the G-2 deadline (2026-12-03)

**Asked by:** the Owner, 3 Dec: "Check AVGO price at current to check need to change the action or not."
**Source:** Webull MCP, read-only.
- `get_stock_snapshot` at 2026-12-03 10:56:53 UTC (05:56 ET, pre-market);
- `get_stock_bars_single`, daily;
- `get_stock_earnings_calendar`.

**Holding:** 2 AVGO at an average cost of US$353.16 (`reports/risk/2026-11-25-webull-readonly-snapshot.md`).

## Prices

| Item | Value |
|---|---|
| Close, 2 Dec | **US$340.36** |
| Closes, 1 Dec / 27 Nov / 25 Nov | 341.86 / 312.34 / 300.86 |
| Pre-market, 3 Dec 05:56 ET | 339.50 (bid 339.61 / ask 340.32) |
| Earnings | **2026-12-09**, expected (Webull calendar). Unchanged. |
| 52-week range | 278.00 – 493.32 |

## Effect on G-2 (6.6% of LNW; CRO R-7, 25 Nov §1.2)

Derived estimates at the 2 Dec close. **The binding check uses the 3 Dec close**, pending the CRO's confirmation below.

| Keep | AVGO value | LNW needed | Front page (at US$303.50, 26 Nov) |
|---|---|---|---|
| 2 shares | US$680.72 | **≥ US$10,314** (≈ HK$80,450 at 7.8) | ≈ US$9,200 |
| 1 share | US$340.36 | **≥ US$5,157** (≈ HK$40,220) | ≈ US$4,600 |

- **Position vs cost:** (340.36 − 353.16) × 2 = **−US$25.60**, i.e. −3.6%. It was −16.8% on 25 Nov.

**What does not change:**
- **the deadline** (3 Dec close = 4 Dec 05:00 HKT);
- **the thesis** in the Owner's words before 9 Dec;
- **the stop:** commit to 老詹's close-basis stop before 9 Dec;
- **no adds,** and the 4–10 Dec no-new-positions window;
- **if any item is missed,** the CRO recommends selling all before the 9 Dec print;
- **the 1-share exception:** sell 1, keep 1;
- **reducing risk** is allowed at any time.

## Gap on the firm's side

**老詹's AVGO close-basis stop has never been filed** (`reports/risk/2026-11-25-v66-4-verification.md:302`, "AVGO has no stop — FAIL until 老詹's stop is filed"). The Owner cannot commit to a stop the firm has not issued. 老詹 is dispatched today, and the CRO reads it.

*Research and decision support, not financial advice. No agent of this firm places orders.*

---

## Addendum 2026-12-03 (AVGO) — John, CRO

1. **Stop: VALID for G-2.** 老詹's US$300.00 close-basis stop (`reports/technical/2026-12-03-avgo-close-stop.md`, commit `b0b9f2f`) is the stop "on file before 9 Dec": it is 老詹's own, dated, and states the level, the close basis, the action, and the never-lowered rule. Two conditions: it applies to **whatever AVGO is kept** (1 or 2 shares), and the Owner's commitment to it goes verbatim into the decision record, which is still missing. `stop_required` passes once he commits. The "Gap on the firm's side" above is closed.
2. **Mark: yes, the 3 Dec close** (16:00 ET = 05:00 HKT 4 Dec) is the binding mark. The cap is then re-tested at every close up to the print. If a close puts AVGO over the cap, reduce in the next session. The last such session is 9 Dec, before the print.
3. **Yes, and the cap gets tighter. 6.6% was the no-stop interim.** My 17 Nov ruling (§5.2 item 4) says that once 老詹 sets a stop, "the cap is recomputed with the tail formula". My 25 and 26 Nov restatements of G-2 left that clause out. The omission is mine.
   - **The stop sits inside the planning gap.** At −11.86% from 340.36, a 15% gap (to 289.31) or the June −14.66% gap goes straight through it. Tail exit = 300 × 0.85 = **US$255.00**, so cap = 1% ÷ (1 − 255 ÷ close) = **3.99% of LNW** at 340.36.
   - **LNW needed = shares × (3 Dec close − 255) × 100.** At the 2 Dec close: **2 shares ≥ US$17,072 (≈ HK$133,200)**; **1 share ≥ US$8,536 (≈ HK$66,600)**. Each US$1 on the close adds US$200 for 2 shares or US$100 for 1. This supersedes the US$10,314 / 5,157 above and the front page's US$9,200 / 4,600.
   - **The options are otherwise unchanged.** Keep 2 only if LNW clears the 2-share line. Sell 1 if it clears only the 1-share line. Sell both if it clears neither, or if LNW is not disclosed by the 3 Dec close; my recommendation to exit before the 9 Dec print stands. No adds. Reducing risk is allowed at any time. The Owner places every order.
   - **For 排版師 and Ai 管理層 (L-009):** the front page's 6.6% figures must be replaced by these, not summarised. *Limit of the AI: this is arithmetic on a planning gap, not a forecast of the print.*

---

## 4 Dec: the binding mark (CEO, for the record)

**Asked by:** the Owner, 4 Dec: "Check current targets".
**Source:** Webull MCP, read-only, pulled 2026-12-04 10:19 UTC:
- `get_stock_bars_single`, daily;
- `get_stock_snapshot` with extended hours;
- `get_analyst_target_price`.

| Item | Value |
|---|---|
| **Close, 3 Dec (binding mark, CRO addendum item 2)** | **US$344.08** (open 343.57, high 345.67, low 337.81) |
| Pre-market, 4 Dec 05:19 ET | 330.36, −3.99% vs the 3 Dec close (bid 330.24 / ask 330.58). The cause was not checked; none is assumed. |
| Distance to the US$300.00 stop | The stop is 9.2% below the pre-market price (老詹's convention). Only a close below it triggers the stop. |

**G-2 at the 3 Dec close** (CRO addendum item 3 formula; arithmetic, not an estimate):
- **cap:** 1% ÷ (1 − 255 ÷ 344.08) = **3.86% of LNW**;
- **2 shares:** LNW ≥ 2 × (344.08 − 255) × 100 = **US$17,816** (≈ HK$139,000 at 7.8);
- **1 share:** LNW ≥ **US$8,908** (≈ HK$69,500).

**Position:** (344.08 − 353.16) × 2 = −US$18.16 at the 3 Dec close; −US$45.60 at pre-market (estimate).

**The deadline has passed. No LNW figure reached the firm by the 3 Dec close** (05:00 HKT on 4 Dec). Under CRO addendum item 3, "sell both … if LNW is not disclosed by the 3 Dec close; my recommendation to exit before the 9 Dec print stands."
- **Late disclosure:** see the CRO's ruling below ("Addendum 2026-12-04 (AVGO late LNW)"). It replaces the CEO's earlier line.
- The last session to reduce is 9 Dec, before the print.
- The Owner places every order.

**Analyst targets** (Webull consensus, effective 2026-12-02): mean US$521.05, median 520, low 398.47, high 660. These are third-party forecasts, not the firm's view. They play no part in G-2. *Limit of the AI: neither they nor the firm can predict the 9 Dec print.*

---

## Addendum 2026-12-04 (AVGO late LNW) — John, CRO

1. **A late LNW figure revives keep-1 / keep-2, but only if it arrives before the 9 Dec US open (22:30 HKT), together with the Owner's thesis in [the Owner's] own words and [the Owner's] verbatim commitment to the US$300.00 close-basis stop.** If any is missing, sell both before the print.
2. **Test:** use the last close before the figure arrives. The 3 Dec lines are the floor: 2 shares need LNW ≥ US$17,816, 1 share ≥ US$8,908. If that close is above 344.08, use shares × (close − 255) × 100 instead. A lower price gives no relief for lateness. Then the cap is re-tested at every close up to the print (item 2). No adds.
3. **The CEO's line** is incomplete. This ruling replaces it on Owner documents.
4. Until all three arrive, my recommendation to exit stands. The Owner places every order.

*[the Owner's]: the CEO's edit of a pronoun in John's text; the meaning is unchanged.*
