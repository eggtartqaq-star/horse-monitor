# CRO pre-review: MRVL and AMD, swing and long-term (2026-12-04)

**John, CRO.** A pre-review for the committee, not an approval to trade.
- **Prices:** 4 Dec intraday, not final: MRVL 154.03, AMD 453.60.
- **Law:** `config/risk-limits.yaml` and `config/portfolio.yaml` (no holdings; Webull US$660.40, settled −0.02; **LNW not disclosed**).
- **Rulings:** `reports/risk/2026-11-17-mu-skhy-style-cro.md`, `reports/risk/2026-07-19-mrvl-risk-review.md`, `reports/risk/2026-12-03-avgo-price-check.md` (AVGO addendum).

**Sources** (4 Dec reports): [T] 老詹 · [V] 𢦀鳩仔 · [Q] Tom/corr-vol · [M] Peterson · [N] 修大哥/The dictator.
- **[D]** marks my arithmetic. The weekly falls come from 老詹's Webull files (SHA-256 prefixes verified).

## 1. Verdicts

| Case | Verdict | Binding reason | Earliest entry | Min LNW, 1 sh | Score |
|---|---|---|---|---|---|
| MRVL swing | **VETOED** | **Valuation gate**: July veto stands, §5.1 unmet (re-rating NO; 2.57× central $60) [V §7, §9]. Also risk: a pullback buy in a weekly downtrend [T §1] | None (floor 21 Dec) | US$4,676 | 35 |
| MRVL long-term | **VETOED** | **Valuation gate**: buy-below $36; held to central −61% [D] | None (floor 21 Dec) | US$6,776 | 34 |
| AMD swing | **APPROVED WITH CONDITIONS** (A-1 to A-10) | Risk containable at the tail size; a trade against valuation, dissent recorded (17 Nov §1.6 precedent) | **Mon 21 Dec, 09:30 ET (22:30 HKT)** | **US$12,926** | 43 |
| AMD long-term | **VETOED** | **Valuation gate**: 3.94× central $115, above the $169 bull case; buy-below $75; held to central −75% [V §1, §3; D] | None (floor 21 Dec) | US$16,357 | 42 |

**Scores** (17 Nov §1.3; instrument/stop/valuation/event/correlation/measurability, weighted 30/15/20/10/10/15): MRVL swing 70/20/10/20/25/30 · MRVL long-term 70/20/5/20/25/30 · AMD swing 85/30/10/25/30/35 · AMD long-term 85/35/5/20/30/35. Below ~40 fails on survivability; above 40 is not an approval.

## 2. Dates

- **E-2 ends at the 18 Dec close. Confirmed.** MU reports after the 17 Dec close (Micron IR via [M]; re-verify before any ticket), so the first full session after it is 18 Dec. The 9 Dec fallback does not apply, and the 18 Dec reaction session stays blacked out.
- **E-1** ends at the 10 Dec close.
- **G-3** lifts once settled USD ≥ 0 on a read-only pull (about 7 Dec, inference).
- **E-3:** AMD's report is about early Feb and MRVL's about early Mar (estimates [N]). Neither binds.
- **E-4:** no entry in a session that opens more than 1 ATR away (MRVL 9.1%, AMD 8.3% [T]; re-check at 17 Dec). Limit orders only.
- **Earliest entry: the 21 Dec open**, replacing 老詹's 18 Dec. The 18 Dec close may serve only as a confirmation close.

## 3. Sizing in LNW

**Formulas:**
- **Tail exit:** T = stop × (1 − planning gap).
- **Cap:** 1% ÷ (1 − T/E).
- **Shares:** floor(min[1% × LNW ÷ (E − T); 10% × LNW ÷ E; (20% × LNW − existing Tier A/B) ÷ E; settled cash ÷ E]).
- **Min LNW for 1 share = 100 × (E − T).**

**Planning gap:**
- **Daily-close stops:** the worst one-day fall: MRVL −16.74%, AMD −17.31% [T §5].
- **Weekly-close stops:** the worst weekly fall [D], since a weekly stop is exposed for a full week: MRVL −28.11% (30 Oct–6 Nov), AMD −20.54% (13–20 Nov).
- Every stop sits inside its gap.

| Case | Stop [T] | T | E | Cap % | Min LNW US$ |
|---|---|---|---|---|---|
| MRVL swing | daily close < 130.00 | 108.24 | 145 / 154.03 / 155 | 3.94 / 3.36 / 3.32 | 3,676 / 4,579 / **4,676** |
| AMD swing | daily close < 400.00 | 330.74 | 440 / 453.60 / 460 | 4.03 / 3.69 / 3.56 | 10,926 / 12,286 / **12,926** |
| MRVL long-term | weekly close < 120.00 | 86.27 | 154.03 | 2.27 | **6,776** |
| AMD long-term | weekly close < 365.00 | 290.03 | 453.60 | 2.77 | **16,357** |

- **Binding constraint:** the tail. The 10% cap (LNW ≥ 10E) and the 20% band (LNW ≥ 5E) never bind.
- **Swing minimums** are taken at the top of the zone.
- **No stop commitment** means `stop_required` fails.

## 4. Limit-by-limit: AMD swing at cap (3.69% at 453.60)

| Limit | Value | Current → post-trade | Result |
|---|---|---|---|
| max_single_position | 10% | 0 → 3.56–4.03% | PASS |
| max_risk_per_trade | 1% | tail 1.00%; stop basis 0.44% | PASS at cap |
| cluster / CRO band | 40% / 20% | Webull 0, elsewhere undisclosed → +3.7% | book NOT COMPUTABLE |
| max_sector | 35% | undisclosed → +3.7% | NOT COMPUTABLE |
| cash_floor | 10% | Webull ~96% after | PASS (Webull) |
| leverage | none | margin account | FAIL until A-3 |
| max_var_95_1d | 3% | 0.29–0.50% (76–130% vol) [D] | PASS |
| max_drawdown | 20% | 1.0% tail; 3.3% held to $52 bear | PASS |
| stop_required | yes | 400.00 filed; no Owner commitment | PENDING |
| committee / record | required | none | FAIL until A-1 |

## 5. Correlation and concentration

- **Replacing AVGO with either name keeps the same Tier A bet at more risk per dollar:** correlation with AVGO 0.57–0.90, volatility 1.5–1.8× AVGO's, beta to SPY 3.3 [Q; T §6]. On 4 Dec: MRVL −4.6%, AMD −7.5%, AVGO −7.7%.
- **MRVL–AMD correlation is 0.83** [Q], so the two are one position.
- **MRVL adds deal risk:** about 49% more shares, and SAMR as the gate [V; N].

## 6. Conditions: AMD swing (binding on Zac and 死潘狗)

- **A-1 Process.** The committee approves it as a trade, with 𢦀鳩仔's dissent recorded (3.94× central). The decision record comes before any ticket. The Owner places every order.
- **A-2 Entry.** Only on 老詹's setup, confirmed in a dated note: a pullback into 440–460 that holds SMA200/448 on closes, then a close above the prior day's high. Not before the 21 Dec open. E-4 applies. Limit orders only.
- **A-3 Funding.** A cash account or margin disabled (17 Nov §1.5; G-1 structural). Settled cash ≥ the order value. G-3 met on a read-only pull.
- **A-4 Size.** Shares = floor(min[1% × LNW ÷ (E − 330.74); 10% × LNW ÷ E; (20% × LNW − existing Tier A/B) ÷ E]). Below 1 share, no trade. The Owner discloses LNW and every holding first.
- **A-5 Stop.** A daily close below 400.00 → sell all at the next US open. Never lowered; only 老詹 raises it. The Owner's commitment is recorded verbatim.
- **A-6 Time stop.** Exit at the earlier of the close of the 30th session after entry, or the close of the last session before AMD's Q4 report day. That date comes from AMD IR, before the ticket.
- **A-7 No drift.**
  - A stopped or timed-out swing never becomes a long-term holding.
  - No averaging down.
  - No adds unless 老詹 raises the stop and the tail risk stays ≤ 1%.
  - No options as a substitute entry.
- **A-8 One AI position.** All Tier A/B names together: tail risk ≤ 1% of LNW and cluster ≤ 20% of LNW.
- **A-9 Before the ticket.**
  - Mo Peter's VaR, filed.
  - Mario's stress tests, filed: a 5 Nov-type cluster day, and FOMC with the 10Y at 5.25%.
  - My re-ruling of the §4.4 bands after the 18 Dec close. Until then they carry forward unchanged.
- **A-10 Not V6.6.** No V6.6 signal, alert or setting.

## 7. What lifts the vetoes

- **MRVL:** the July §5 door, with §5.1 restated on today's valuation.
  - **Entry:** at or below $36, which is 40% below the post-Lumentum central value of $60 [V §1]. Alternatively, a documented re-rating [V §7].
  - **No technical substitute.** 老詹's map is a pullback buy in a weekly downtrend, the case 17 Nov §1.6 excludes.
  - **Other July terms:** July §5.2–5.9 stand.
  - **Owner override:** in writing, logged as dissent. §3 still binds.
- **AMD long-term:**
  - **Committee:** may meet at ≤ $115.
  - **Entry:** ≤ $75 (≤ $80 at 菲比斯's 30%), or a documented re-rating.
  - **Then:** 老詹's weekly stop, and §3 sizing at that price.

## 8. Real-money swing trades outside V6.6

**Permitted, as an ordinary committee-approved trade that the Owner places by hand.**
- **Why:** the real-money veto binds V6.6 itself [Q §3], and the limits file has no trading carve-out (17 Nov §1.5).
- **But:** a real-money order that follows a V6.6 signal stays vetoed.
- **Inside V6.6, neither name trades:** MRVL is outside the universe (adding it is a rule change); AMD is ~3.5× the US$128.21 one-share cap [Q].

## 9. Not obtained

- **From the Owner:** LNW, holdings and account types.
- **From the firm:** the Mo Peter and Mario runs.
- **Dates:** the AMD and MRVL report dates, and the HSR expiry (~21 Dec, unverified).

*Limit of the AI: this is risk arithmetic on past prices, not a forecast. Research and decision support, not financial advice. No agent places orders.*

---

## Addendum 2026-12-06 — John, CRO

This answers flag 9 of the Ai 管理層 audit (`reports/committee/2026-12-04-mrvl-amd-research-audit.md`). Nothing else changes.

1. **Method.** The planning tail for weekly-close stops in §3 is a **new CRO method, first used here**. It takes the worst weekly close-to-close fall. The 16 Nov standard uses the worst single day. A weekly stop can sit below its line for a week before it fires. At the §3 prices, the 16 Nov method would give minimums of US$5,411 (MRVL) and US$15,180 (AMD). The stricter figures stand.
2. **A-4, added:**
   - cash ≥ 10% of LNW after the trade (`cash_floor: 0.10`);
   - Information Technology across all holdings ≤ 35% of LNW (`max_sector: 0.35`);
   - order value ≤ 5% of AMD's average daily dollar volume (`max_adv_participation: 0.05`).

   **ADV check:** 1 share at 451.14 is ~0.000003% of the 60-session average of ~US$15.7bn (Webull bars to 3 Dec [D]). PASS.
3. **Attribution.** The CEO ran the corr-vol note (`reports/quant/2026-12-04-mrvl-amd-corr-vol.md`), not Tom. [Q] means the CEO in §5 and Tom in §8.

**Final closes** (MRVL 151.91, AMD 451.14) change no verdict, gate or binding minimum. The long-term minimums were quoted at intraday prices; at the closes they become US$6,564 and US$16,111. Both cases stay vetoed.
