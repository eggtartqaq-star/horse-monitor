# Decision Record — Owner's 10 Dec request (model signal or undervalued stocks): INTU, MDT, WFC — NO ACTION — 2026-12-11

**Status:** CLOSED (negative decision: no action, no ticket, no position). The model has 0 real signals because the gate is closed. The screen's three picks are all **CRO-VETOED** on the valuation gate. Three price triggers stay on watch: INTU, MDT and WFC (see Binding triggers).
**Type:** negative decision (a decision *not* to act is still a decision and is journalled)
**Decided by:** the CRO's veto of all three picks (standing rule 3). No committee file exists for these names: nothing on disk is dated 10–11 Dec. The CRO lists "committee" among the items "Also failing" (CRO L20). 腦大裝草 journalled this at the CEO's request on 11 Dec.
**Inputs:**
- model scan `reports/quant/2026-12-10-model-scan.md` (Tom; the CEO's fixes are appended at L117-121)
- screen `reports/equity/2026-12-10-value-screen.md` (rule pre-registered in commit `7f1058c`)
- picks `reports/equity/2026-12-10-value-picks.md` (𢦀鳩仔)
- `reports/equity/2026-12-10-intu-mdt-wfc-financials.md` (巴爺爺), `-moat.md` (菲比斯), `-valuation.md` (𢦀鳩仔)
- `reports/technical/2026-12-10-intu-mdt-wfc-technicals.md` (老詹)
- CRO `reports/risk/2026-12-10-value-picks-cro.md` (John), cited below as "CRO"
**Supersedes:** no decision record.
**Changes another ruling:** the CRO's 17 Nov AI-cluster list (`reports/risk/2026-11-17-mu-skhy-style-cro.md` §4.3, Tier A at L271) did not include QCOM. The CRO has now added it (see CRO rulings logged). The 17 Nov file is not edited; this record and the 10 Dec CRO file are the trail.
**Prices at decision** (recorded for any later post-mortem of this "no"): final 10 Dec closes, Webull read-only, pulled 11 Dec: **SPY 703.50, INTU 279.31, MDT 89.86, WFC 76.81.**
**This record is append-only.**

## The Owner's question (10 Dec, verbatim, screen L3)

> "Please give me some stock report of undervalued or there's a signal using the model build by myself. You may choose the stock which is not in the stock pool."

## Thesis (the "no", in one paragraph)

The firm answered both halves of the question.

**The model.** The Owner's model (V6.6, run through Tom's research tool) gives **no signal**. On 9 Dec SPY was below its 200-day average, so the market gate was closed, and there were **0 real signals on 102 names** (scan §1–2). At the 10 Dec close SPY was "about −4% vs MA200" (CRO L4). The 19 names that pass with the gate forced open are **NOT A SIGNAL**. The CRO rules that none of them may receive real money because of the scan, even if the gate reopens (CRO §5).

**The value screen.** Its rule was committed before any data was read. 28 names passed its filters and were ranked against their sector peers. 𢦀鳩仔 took INTU, MDT and WFC from the top 8 and dropped five. Full valuation found that **none of the three clears its required margin of safety, even at 𢦀鳩仔's own-beta discount rates**, which he names as his largest bullish choice. At the 10 Dec close:

| | Margin of safety | Required |
|---|---|---|
| INTU | 21.5% | 35% |
| MDT | −6.3% | 30% |
| WFC | 8.2% | 35% |

(CRO §1.) The CRO vetoed all three on the valuation gate. At the house 12% rate, MDT and WFC closed above their central values.

**What the screen does and does not show.** These names are cheap *against their peers in a hand-picked list*. The screen does not show they are below fair value (screen L89).

**No action. No ticket.** The Owner is the final authority and places every order.

## Part 1: the model result (V6.6 research scan, Tom)

- **The tool is validated; the model is not.** Tom (scan L7): "The tool is VALIDATED WITH CONCERNS, for research use only. ... **The model itself is not validated**."
- **Gate: CLOSED.**
  - 9 Dec: SPY 724.75 against an MA200 of 733.06, a gap of −1.13% (scan L11-12).
  - 10 Dec close: 703.50, "about −4% vs MA200" (CRO L4).
  - "The gate has flipped three times since 18 Nov." (scan L13)
- **Real signals: 0 on 102 names** (scan L17).
- **The 19-name "if the gate were open" list is NOT A SIGNAL.** It holds 26 rows on 19 names, produced with the gate forced open (scan L21). The names are listed here for the record only. Their levels are in scan §3 and are deliberately not reproduced.
  - E1: TSLA, ADBE, WFC, MDT, ISRG, ORCL, T.
  - E2: V, SPGI, CSCO, IBM, DIS, CMCSA, MA, COST, MCD, AMGN, PG, MMM.
  - "All 19 pass the guardrails only because the earnings check is off." (scan L49) "Earnings dates were not checked in this run." (scan L110)
  - The CRO's ruling on all 19 is quoted verbatim under CRO rulings logged.
  - WFC and MDT appear both here and in the screen. The CRO (L21): "The scan's MDT and WFC rows are NOT A SIGNAL."
- **Model caveat** (scan L106): "The model has no proven edge. E2's edge came from picking known winners, and E1 made +0.05% per trade". V6.6 real money is vetoed (scan L108).
- **Tool fixes** (CEO, 10 Dec, scan L117-121):
  - The self-audit blind spot is fixed in `research_scan.py` and `shadow_run.py`.
  - The 100-bar minimum and the missing-MA200 stop now match the scanner.
  - The re-run output is byte-identical, and the fingerprint is still `2b7b62182068`.
  - *Memory-desk note:* the only re-test on file is the CEO's own. No independent re-review of the fix is on file.

## Part 2: the value screen

**Pre-registration.** The rule was committed in `7f1058c` ("Value screen 10 Dec: rule pre-registered before any data is read").
- *Verified on disk (L-005):* the git reflog records the commit at 18:03:43 UTC on 10 Dec. The screen's snapshots were quoted at 18:05–18:06 UTC (screen L53).
- The rule (screen L46): "The rule will not be changed after the data is seen. If it produces something odd, the oddity is reported, not fixed."

**Universe and inputs.**
- 102 names, hand-picked, not an index (screen L9).
- 11 were excluded before ranking: the 10 AI-cluster names under the CRO's 17 Nov §4.3, and BRK.B, whose Webull fields were unusable (screen L57-59).
- **28 of 91 passed every filter** (screen L60).
- Prices are **intraday 10 Dec, not closes** (screen L53).

**Top 8** (screen L64-73, verbatim figures; prices intraday 10 Dec):

| # | Ticker | Sector | Price | P/E | P/B | ROE, 4 qtrs | Debt/assets | Score |
|---|---|---|---|---|---|---|---|---|
| 1 | OXY | Energy | 53.20 | 7.2 | 1.23 | 20.5% | 0.45 | 100.0 |
| 2 | HON | Industrials | 229.70 | 10.4 | 3.25 | 41.9% | 0.57 | 100.0 |
| 3 | WFC | Financials | 77.07 | 10.9 | 1.32 | 12.7% | 0.92 | 100.0 |
| 4 | MDT | Health care | 90.32 | 17.4 | 2.34 | 13.5% | 0.47 | 100.0 |
| 5 | INTU | Technology | 274.01 | 15.6 | 3.98 | 24.6% | 0.49 | 90.0 |
| 6 | QCOM | Technology | 154.21 | 12.1 | 5.44 | 54.4% | 0.50 | 80.0 |
| 7 | CB | Financials | 367.11 | 12.8 | 1.92 | 14.1% | 0.72 | 75.0 |
| 8 | TMO | Health care | 676.83 | 35.7 | 4.58 | 13.4% | 0.52 | 75.0 |

CB ranks above TMO on the tie-break, the higher earnings yield (screen L75).

**The 3 picks** (𢦀鳩仔, picks L7-9, verbatim):
- **INTU:** "Cleanest cheapness: no one-off in quarterly ROE, P/E 15.6, 59% below its 52-week high after a weak FY27 outlook (Aug) and a revenue-guidance cut (Nov) [S5]."
- **MDT:** "About 15× FY27 non-GAAP guidance ($5.94–6.00), organic growth guided 7.25–7.75% [S3]; defensive, far from AI." With his flag: "GAAP P/E 17.4 includes a $1.98B MiniMed gain; ex-gain about 25×, and 4-quarter ROE about 10.3% would fail the 12% filter. Add-backs need testing."
- **WFC:** "Steady quarterly ROE (2.9–3.5%), price 19% below high." With his flag: "its rank is an artefact: JPM, GS, MS, BAC and C all failed filters, so it was ranked against insurers and brokers. ... Value it against banks."

**The 5 dropped, with reasons** (picks L13-17, verbatim):
- **OXY:** "value-trap flag. TTM EPS $7.43 includes about $3.1/share OxyChem gain [S1] and a record Q2 marketing gain [S7]; FY2025 EPS $1.61. OXY kept OxyChem's legacy tort and environmental liabilities [S1b]."
- **HON:** "artefact. TTM straddles the 29 Jun Aerospace spin and 1-for-2 reverse split [S8]; Q3 adjusted EPS $2.27 × 4 is about 25×, not 10× [S2]."
- **QCOM:** "one-off flag. FY26 EPS $12.70 includes a $5.32/share tax release; non-GAAP EPS fell 12% [S4]. AI-blackout status disputed." (The CRO has since ruled on that status. See CRO rulings logged.)
- **CB:** "near cycle top, second financial. Q3 helped by $511M reserve releases; commercial combined ratio 81.5 → 86.3 [S6]."
- **TMO:** "not cheap in absolute terms. P/E 35.7; 56% above 52-week low."

**𢦀鳩仔's prior, stated before valuation** (picks L19): "only INTU has a clear chance of clearing a margin of safety; MDT and WFC may land near fair value." Afterwards he flagged that his results "match my value-picks prior" (valuation L104).

## Committee scores — TWO AXES, as filed (no committee convened; no composite formed)

The chair forms composites and assigns the quadrant. No committee sat, so neither is formed here. The scores below are the filed inputs.

| | INTU | MDT | WFC |
|---|---|---|---|
| **Axis A:** financials (巴爺爺, fin L8-10) | 74 (B+) | 57 (C+) | 63 (B−) |
| **Axis A:** moat / business quality (菲比斯, moat L9-11) | 63 (Narrow, eroding; QuickBooks wide, stable) | 57 (Narrow, stable) | 56 (Narrow, stable) |
| Axis A: management (Peter) · industry (Elon Musk) | not filed | not filed | not filed |
| **Axis B:** price attractiveness (𢦀鳩仔, val L91) | 65 | 47 | 54 |
| **Axis B:** margin-of-safety score, 6 Dec rule (val L92) | 42 | 33 | 35 |
| **Axis B:** technical (老詹, tech L77) | 30 | 55 | 38 |
| Risk (John, 17 Nov method, CRO L17) | 51 | 55 | 50 |
| Macro (Peterson) · News (修大哥) | not filed | not filed | not filed |

- 𢦀鳩仔's two Axis B scores are computed on the **intraday** prices (274.01 / 90.32 / 77.07), not the closes.
- The CRO (L21): "Scores above 40 mean survivable at tail size, not approval."

**Binary gates** (recorded, never scored as a zero):
- **Margin of safety: NOT met for any name.** Required (菲比斯, moat L60-62): INTU 35%, MDT 30%, WFC 35%. Delivered at the 10 Dec close: 21.5% / −6.3% / 8.2% (CRO §1). At the intraday price: 23.0% / −6.9% / 7.9% (val L18).
- **CRO veto: YES on all three.**

**Verdict: NO ACTION.** No ticket is cut.

## The CRO's verdicts (CRO §1, L9-21, verbatim)

> | | INTU | MDT | WFC |
> |---|---|---|---|
> | **Verdict** | **VETOED** | **VETOED** | **VETOED** |
> | Margin of safety at close / required | 21.5% / 35% | −6.3% / 30% | 8.2% / 35% |
> | Buy-below: own β / 12% [V; D] | $231 / ~$188 | $59 / ~$39 | $54 / ~$43 |
> | Fall to own-β buy-below | −17.3% | −34.3% | −29.7% |
> | Risk score (17 Nov method) | 51 | 55 | 50 |
>
> - **Ground: valuation gate not met.** The July (MRVL) and 4 Dec (long-term) precedent applies: veto at any size.
> - **Also failing:** committee, decision record, and leverage (Webull margin).
> - **Scores above 40 mean survivable at tail size, not approval.** The scan's MDT and WFC rows are NOT A SIGNAL.

## The CRO's trigger and conditions (CRO §2, L23-39, verbatim, not summarised, per L-009)

> ## 2. What lifts each veto
>
> **Trigger:** a **daily close** at or below the buy-below in force (§5), or a documented re-rating by 𢦀鳩仔.
>
> **Then all of:**
> - committee approval and a decision record;
> - a new 老詹 weekly stop (today's 265/88/75 and 250/85/72 are void below them);
> - §3 sizing on disclosed LNW;
> - a cash account;
> - outside E-3, the E-4 gap rule, limit orders;
> - Mo Peter and Mario filed;
> - my re-score ≥ 40.
>
> **Per name:**
> - **INTU:** 40% margin ($213) if the central assumes re-acceleration [Mo; V].
> - **MDT:** stock-based pay obtained; 35% margin if non-GAAP EPS is used without recurring charges [Mo].
> - **WFC:** revalued on the Q4 tangible book; 40% margin if the target ROTCE is capitalised [Mo].

**The binding text is not restated elsewhere in this record. The rest of it is at:**
- **§3, the minimum LNW for 1 share at the buy-below** (the weekly gap is binding, and the 12% minimums are given): CRO L41-53.
- **§4, windows and correlation**, including E-2 for INTU and the E-3 dates: CRO L55-68.
- **§6, the limits table:** CRO L84-95.

**Memory-desk note (no interpretation offered):** "a decision record" in the conditions above means a new record for an entry. **This record is the record of the "no". It is not to be amended into an approval.** Any future entry gets its own record, cross-referenced here, before any ticket.

## Per name: values, veto, trigger, stops

**Values: own beta and the house 12% rate**

| | INTU | MDT | WFC |
|---|---|---|---|
| **Central, own β** (CoE) [val L16, L29] | **$356** (9.7%) | **$84.5** (8.8%; β floored at 0.80) | **$84** (9.5%) |
| Range, own β [val L15] | $320–410 | $70–100 | $75–100 |
| **Buy-below, own β** (required margin) [val L20] | **$231** (35%) | **$59** (30%) | **$54** (35%) |
| 12% model value (𢦀鳩仔) [val L50, L97] | $296 | $55 | $62 |
| **Central at 12%**, ⅔ model + ⅓ comps [memory-desk arithmetic; see note] | **≈ $289** (⅔ × 296 + ⅓ × 274) | **$55** (comps not used, val L54) | **≈ $66** (⅔ × 62 + ⅓ × 75) |
| **Buy-below at 12%** (CRO §1; **binding in the interim**, CRO §5) | **~$188** | **~$39** | **~$43** |
| Margin of safety at 10 Dec close (own β) / required | 21.5% / 35% | −6.3% / 30% | 8.2% / 35% |

**Note on the 12% central values.**
- The CRO states only the 12% buy-belows: "Those figures blend 𢦀鳩仔's 12% model values by his ⅔/⅓ rule [D]" (CRO L82). The central values above are the memory desk's application of that stated rule, and they reproduce his buy-belows exactly:
  - INTU: 288.7 × 0.65 = 187.6
  - MDT: 55 × 0.70 = 38.5
  - WFC: 66.3 × 0.65 = 43.1
- Treat them as derived, not as a filed valuation.
- The CRO adds: "The CEO's $296 and $62 are unblended." Those are 12% *model* values, not central values, and must not be quoted as central values.

### INTU
- **Scores:** financials 74 · moat 63 · price attractiveness 65 · margin-of-safety score 42 · technical 30 · risk 51.
- **Values:** central $356 / buy-below $231 at own β; ≈ $289 / ~$188 at 12%. Close 279.31: 17.3% above the own-β buy-below (CRO §1).
- **CRO: VETOED** (valuation gate).
- **Trigger and conditions:** CRO §2, quoted in full above. INTU's own line is "40% margin ($213) if the central assumes re-acceleration [Mo; V]."
- **Buy-below in force today: the 12% figure, ~$188** (CRO §5 interim). **A close at $231 does not lift the veto** until the CIO rules in writing.
- **Windows** (CRO L58-63, verbatim): "**E-2 (to the 18 Dec close): INTU is OUT.** It is not in Tier A or Tier B. ... **It is not a hedge:** it fell with AI on 20 Nov. If the 60-session residual turns positive before a ticket, I re-rule." E-3: FQ2 date **NOT OBTAINED**; the CRO's *estimate* is the second half of Feb 2027 (CRO L67).
- **Stops** (老詹, close basis, tech L37, L41): **daily close below 265.00**, then sell at the next US open. Long-term: **weekly close below 250.00**.
  - The CRO (L29): these are "void below them", so a new 老詹 weekly stop is required at the trigger.
  - The CRO's provisional sizing stop at the own-β buy-below is 203.03 (12.1% carried down, CRO L48). It is for sizing only.
  - The scan has no INTU row.
  - Gap warning (tech L57): "INTU's 21 May gap was 2.7× the distance to its 265 stop."

### MDT
- **Scores:** financials 57 · moat 57 · price attractiveness 47 · margin-of-safety score 33 · technical 55 · risk 55.
- **Values:** central $84.5 / buy-below $59 at own β; $55 / ~$39 at 12%. The 10 Dec close of 89.86 is **above** the central value at both rates.
- **CRO: VETOED** (valuation gate).
- **Trigger and conditions:** CRO §2, quoted in full above. MDT's own line is "stock-based pay obtained; 35% margin if non-GAAP EPS is used without recurring charges [Mo]."
- **Buy-below in force today: ~$39** (12%, CRO §5 interim). **A close at $59 does not lift the veto** until the CIO rules.
- **Windows:** not in the AI cluster. "**MDT** is the diversifier (β 0.13)" (CRO L64). E-3: FQ3 date **NOT OBTAINED**; *estimate* second half of Feb 2027 (CRO L67).
- **Stops** (老詹, tech L37, L41): **daily close below 88.00**; long-term **weekly close below 85.00**. Both are void below them (CRO L29).
  - The scan's model stop was 88.23 (NOT A SIGNAL; 老詹's is 0.23 lower, tech L40).
  - The CRO's provisional sizing stop at the buy-below is 53.92 (CRO L49).
  - The CRO (L53): "**MDT and WFC are understated.** A 30%+ fall lies outside their 300-session history. Re-measure the gap at the trigger and use the larger."

### WFC
- **Scores:** financials 63 · moat 56 · price attractiveness 54 · margin-of-safety score 35 · technical 38 · risk 50.
- **Values:** central $84 / buy-below $54 at own β; ≈ $66 / ~$43 at 12%. At 12% the 10 Dec close of 76.81 is **above** the central value.
- **CRO: VETOED** (valuation gate).
- **Trigger and conditions:** CRO §2, quoted in full above. WFC's own line is "revalued on the Q4 tangible book; 40% margin if the target ROTCE is capitalised [Mo]."
- **Buy-below in force today: ~$43** (12%, CRO §5 interim). **A close at $54 does not lift the veto** until the CIO rules.
- **Windows** (CRO L64-66, verbatim): "**WFC** is market-driven (20-session SPY correlation 0.66)." "**WFC:** 14 Jan 2027 (Webull expected date, unconfirmed). Blackout from the open of 7 Jan to the close of 15 Jan; the next session is 19 Jan."
- **Stops** (老詹, tech L37, L41): **daily close below 75.00**; long-term **weekly close below 72.00**. Both are void below them (CRO L29).
  - The scan's model stop was 75.29 (NOT A SIGNAL; 老詹's is 0.29 lower, tech L40).
  - The CRO's provisional sizing stop at the buy-below is 48.99 (CRO L50).
  - Early warning, not a stop (tech L42): "A close below 77.50 is an early warning, not the stop." The 10 Dec close of 76.81 is below 77.50.

## CRO rulings logged (CRO §5, L70-82, verbatim)

**1. QCOM: added to Tier A, in E-2 until the 18 Dec close.** This changes the CRO's 17 Nov §4.3 list, whose Tier A (L271) did not name QCOM.

> - **QCOM: IN E-2 to the 18 Dec close, and added to Tier A** (100% in the cluster).
>   - The Owner's checklist (`strategy/v6.6/電腦待辦清單.md`) lists it, and the stricter list governs.
>   - It is a chip designer, with no measured correlation against.
>   - 18 Dec supersedes the checklist's "~17 Dec".

**2. The 19 "gate open" names:**

> - **The 19 "gate open" names: no real money because of the scan, even if the gate reopens.**
>   - V6.6 real money stays vetoed (28 Nov), and an order following a V6.6 signal is vetoed (4 Dec §8).
>   - Any of them may trade only as an ordinary trade: own pipeline, committee, stop, decision record, my review and an E-3 check. All 19 passed with the earnings check off.

**3. The discount rate: an interim binding rule.**

> - **Discount rate: a valuation-method issue for the CIO to rule and the committee to apply.** It touches risk only through the trigger.
>   - 4 Dec used the firm's β 1.5 (12.0%); today own betas (8.8–9.7%), which 𢦀鳩仔 calls his largest bullish choice.
>   - **Interim, binding:** until the CIO rules in writing for all names, my veto lifts only at the **12% buy-below**.
>   - Those figures blend 𢦀鳩仔's 12% model values by his ⅔/⅓ rule [D]. The CEO's $296 and $62 are unblended.

## Key assumptions (numbered — attribution will grade each)

1. **Fair values at own beta:** INTU $356, MDT $84.5, WFC $84. Each is ⅔ model + ⅓ peer P/E. MDT is model-only because comps were not used.
   - Owner: **𢦀鳩仔**.
   - *Contested:* by the CRO's interim rule (12%), and by 𢦀鳩仔's own anti-anchoring note (Dissent 1).
2. **Discount rate:** CoE = 10Y 5.0% + β × ERP 4.75%, using own betas (0.99 / 0.80 floor / 0.95), against 4 Dec's house β 1.5 (12.0%).
   - Owner: **𢦀鳩仔** (the choice); **CIO** (the ruling, pending).
   - *Memory-desk note:* valuation L24 labels the formula "the 4 Dec convention", although the β input changed from the 4 Dec value. See Lesson 4.
3. **Required margin of safety:** 35% / 30% / 35%, rising to 40% / 35% / 40% under the conditions in moat L60-62.
   - Owner: **菲比斯** (the schedule) and **𢦀鳩仔** (applying it).
   - *The schedule has been contested since 28 Jul and awaits the Owner's ruling.*
4. **Normalised earnings and cash** (fin, "For 𢦀鳩仔" table):
   - INTU: EPS $18.27; FCF $28.85/share ($21.31 after SBC).
   - MDT: EPS $3.64–4.07, against $5.97 non-GAAP guidance; FCF $4.21/share.
   - WFC: EPS $6.83; ROTCE 16.3%; TBVPS $44.46 (secondary).
   - Owner: **巴爺爺**.
   - *Unverified:* company figures are search extracts, because www.sec.gov and the IR sites failed (fin L4).
5. **INTU's 59% fall prices three businesses as one AI loss.** The evidence splits them: QuickBooks wide; TurboTax narrow and eroding "on price so far rather than AI"; Credit Karma none.
   - Owner: **菲比斯**. Test: the 2027 IRS filing statistics (moat L60).
   - The bear case ($202) carries a 30% weight (val L41).
6. **MDT's recurring "unusual" charges are an operating cost** ($914M / $977M / $620M / $668M over FY23–26). The add-backs are 2.4× and unreconciled (fin L71). ROIC on total capital is about 6.9% after tax, against a 10–11% working cost of capital (moat L26). That cost of capital is from July and was not re-fetched.
   - Owner: **巴爺爺 / 菲比斯**.
   - MDT's stock-based pay was not obtained: each $100M cuts value by $1.6/share (val L36).
7. **WFC is valued on its delivered ROTCE** (15.5% base; Q3 16.3%). TBV was not rolled forward to Q4, which is due with results on 14 Jan.
   - Owner: **𢦀鳩仔 / 巴爺爺**.
   - Peer comps: JPM, BAC and C (val L52).
8. **None of the three adds AI-cluster exposure.**
   - INTU's residual correlation to AVGO/NVDA is −0.13 (−0.23 over 60 sessions), and 0.69 to software.
   - MDT's β to SPY is 0.13.
   - WFC's 20-session correlation to SPY is 0.66.
   - Owner: **老詹**; applied by the **CRO** (§4). These are past correlations, not forecasts.
9. **The screen measures cheapness against peers, not value** (screen L42-45, L89).
   - Owner: **CEO** (author of the rule).
   - The universe is hand-picked, which carries survivorship and selection risk (scan L92).
10. **The model's gate decides whether there is a signal.** The gate is closed, and the model has no proven edge.
    - Owner: **Tom** (tool validation); the Owner (the model).

## Dissent and contested points (verbatim)

No committee voted, so there is no formal dissent. These are the disagreements and self-flags on file, quoted verbatim. They are what a post-mortem should test.

**1. 𢦀鳩仔, against his own method** (val L97):
> "Each name's own beta instead of the house β 1.5. This is the largest single choice: at 12%, INTU is worth $296, MDT $55 and WFC $62."

**2. 𢦀鳩仔, on INTU's comps** (val L50-51):
> "the peers are priced for AI disruption. The price implies a 13.75% CoE on my base case, against my 9.7%; at the house 12% the DCF gives $296."
> "**The gap is the discount rate, not the cash flows.**"

**3. 𢦀鳩仔's anchoring flags** (val L104-105):
> "These results match my value-picks prior."
> "INTU's central equals Webull's mean target ($356.21), which I read before fixing the rules."

**4. 菲比斯, the case for INTU** (moat L19):
> "AI has hit Credit Karma, not QuickBooks, and TurboTax's erosion is self-inflicted. Consumer plus Credit Karma are 52% of FY26 revenue (calc [I1][W]). The 59% fall [picks S5] prices all three as one AI loss; the evidence splits them."

**5. 菲比斯, the case against INTU** (moat L23):
> "**Disruption case at full strength.** An LLM does the interview and a thin e-file pipe does the rest, so price goes to near zero. Bank-feed agents bypass the ledger and the accountant channel."

**6. 菲比斯 on MDT** (moat L26):
> "The franchises are good; the acquisitions were overpaid."

**7. 𢦀鳩仔 on MDT, in the other direction** (val L33):
> "Without the floor (8.4%), MDT is worth $91."

**8. MDT passed the screen only because of a one-off.** Two figures are on file and are not reconciled. Both are under the 12% filter.
- 𢦀鳩仔 (picks L8): "4-quarter ROE about 10.3% would fail the 12% filter."
- 巴爺爺 (fin L78): "Ex-gain, summed WB ROE is 2.33+2.50+2.92+1.67 = 9.4%, under the 12% filter."

**9. 菲比斯 on WFC** (moat L43):
> "**Disruption case.** The deposit moat is inertia, and daily-sweep software ends it. What remains is a 12.7x-levered spread business (calc [W]) earning its cost of equity."

**10. 老詹, the technical case in each direction** (tech L26, L42):
> "**INTU, bullish but unconfirmed.** Equal closing lows of 270.44 and 270.54 came with RSI rising from 26.8 to 29.8. Up-day volume was only 0.74× down-day volume over 20 sessions."
> MDT swing setup: "**Forming, not confirmed.** Zone 89.2–91.0. It needs closes that hold 89.2, then a close above the prior day's high. Reward:risk 1.9–2.6. The stop is 0.88 ATR away, so whipsaw risk is high"

*Memory-desk note:* a technical setup does not override the valuation veto, which applies "at any size" (CRO L19).

**11. Tom, on the model** (scan L106):
> "**The model has no proven edge.**"

## Binding triggers (watchlist)

All three follow the CRO §2 trigger quoted above: "a **daily close** at or below the buy-below in force (§5), or a documented re-rating by 𢦀鳩仔", then every condition in CRO §2.

**The buy-below in force until the CIO rules in writing is the 12% figure** (CRO §5):

| | In force now (12%) | Own β (does NOT lift the veto in the interim) |
|---|---|---|
| INTU | **~$188** | $231 |
| MDT | **~$39** | $59 |
| WFC | **~$43** | $54 |

- If the CIO rules for own betas, the trigger moves to the own-β buy-below. If the Owner moves the margin-of-safety schedule, all buy-belows move. Either change goes in a new dated update or record, never an edit.
- **QCOM:** no trigger. It is Tier A and in E-2 until the 18 Dec close (CRO §5). It was dropped by 𢦀鳩仔 (one-off flag) and has had no pipeline.

## Override path

**None is recorded.** All three are CRO vetoes. Under standing rule 3 they do not proceed, and the route is escalation to the Owner, not an override. If the Owner chooses to act under rule 2, that act gets its own new decision record, cross-referenced to this one, before any ticket. CRO §2 is quoted above in full for that purpose.

## Open Owner items (not decided by the firm)

1. **LNW and all holdings, and account types.**
   - CRO L95: "**Not obtained:** LNW, holdings and account types; INTU and MDT dates; MDT stock-based pay; WFC Q4 tangible book."
   - Without LNW, the §3 sizing and the sector, cash-floor and VaR limits are not computable.
   - "leverage none | FAIL until margin disabled" (CRO §6).
2. **The margin-of-safety schedule ruling.** Contested since 28 Jul (`memory/decisions/2026-07-28-five-name-review-no-action.md`). 菲比斯 (moat L63): "If the Owner rules, move all three".
3. **The CIO's discount-rate ruling.**
   - The CRO (L79): "a valuation-method issue for the CIO to rule and the committee to apply."
   - Until it is made, the 12% buy-below binds.
   - *Memory-desk note:* this is the same convention question that sits at the top of the CIO's research agenda from 6 Dec (`memory/decisions/2026-12-06-mrvl-amd-review.md`, Open firm items). On 6 Dec the question was whether 12% / β 1.5 is too strict for AI semis. On 10 Dec own betas were used for non-AI names. One ruling should cover both.

## Open firm items

- **Not filed** (no file on disk dated 10–11 Dec):
  - Peter (management), Elon Musk (industry), Peterson (macro), 修大哥 (news), The dictator (regulatory).
  - Mo Peter and Mario: the CRO says "Not run" (CRO L7). Both are CRO §2 conditions.
  - No Ai 管理層 audit of the 10 Dec package is on disk.
- **Not obtained** (CRO L95; val L107-112):
  - INTU and MDT earnings dates
  - MDT stock-based pay
  - WFC Q4 TBV (due 14 Jan)
  - the beta pages
  - Mailchimp's cash flow
  - INTU's capitalised software
- **Unreconciled or unverified:**
  - MDT ex-gain ROE: 9.4% (fin) vs ~10.3% (picks)
  - MDT add-backs, 2.4× (fin L71)
  - MDT's Q2 tax of 38% ex-gain, unexplained (fin L124)
  - the fall in WFC's Q3 equity (fin L118)
  - company figures are search extracts (fin L4; moat L4)
- **老詹's re-check after the 10 Dec close** (tech L44): not on file.
- **The Owner's checklist still says "~17 Dec" for E-2** (`strategy/v6.6/電腦待辦清單.md` L113). The CRO's 18 Dec supersedes it, and QCOM is already on that list. Per L-011, the CEO should grep the Owner-facing documents for the E-2 end date. This record does not edit them.
- **Owner-facing reply:** follows the CLAUDE.md route (排版師 → 翻譯官 → Ai 管理層), with CRO §2 quoted or pointed to (L-009). No Owner document for this request was on disk when this record was written.
- **The CEO's self-audit fix** (scan L117-121): no independent re-review is on file.

## Pre-registered review conditions

- **INTU, MDT and WFC** return to committee **only** on their CRO §2 triggers, at the buy-below in force.
- **Supersession:** a new record supersedes this one, rather than any edit to it, if any of these happens:
  - the CIO rules on the discount rate;
  - the Owner rules on the margin-of-safety schedule;
  - 𢦀鳩仔 files a documented re-rating;
  - WFC is revalued on the Q4 tangible book.
- **Dated checkpoints** (estimates marked):
  - E-2 ends at the 18 Dec close (QCOM is inside it).
  - WFC reports on 14 Jan 2027 (Webull expected date, unconfirmed). The E-3 blackout runs from the open of 7 Jan to the close of 15 Jan; the next session is 19 Jan.
  - INTU FQ2 and MDT FQ3: **NOT OBTAINED**. *Estimate:* second half of Feb 2027 (CRO L67).
  - The 2027 IRS filing statistics: 菲比斯's test for INTU (moat L60).
  - INTU: the CRO re-rules "If the 60-session residual turns positive before a ticket" (CRO L63).
- **For a later post-mortem of this "no":** the prices at decision are recorded above.
  - The fair test is against both buy-belows (own β and 12%), because the discount-rate question is open.
  - INTU sits closest to its trigger. MDT and WFC sit above their 12% central values.
  - Price moves cannot be forecast. Whether any miss came from method or from luck turns on the discount-rate ruling.

## Lessons routed (candidates; not yet entered in `memory/lessons.md`, for the CEO and 床狗)

1. **The bank exception should cover the cash-flow filter too.**
   - JPM, GS and MS failed on 4-quarter operating cash flow per share (JPM −31.65, GS −127.65, MS −37.17). For banks and brokers that figure swings with trading assets and deposits.
   - The exception was written only for debt-to-assets.
   - Knock-on: WFC was ranked against insurers and brokers, and its #3 rank is an artefact.
   - Evidence: screen L29, L80-83; picks L9.
   - Candidate action: the next screen's pre-registered rule extends the financials exception to the cash-flow filter.
2. **Small-group percentiles are coarse.**
   - With 3–6 passing names per sector, one name can reach 100. Four names tied at 100 (OXY, HON, WFC, MDT).
   - Evidence: screen L37, L85.
   - Candidate action: fix a larger minimum group size, or rank against the whole passing set, before the run.
3. **The debt-to-assets filter is biased against buyback-heavy companies.**
   - "Debt-to-assets ≤ 0.60 removes many quality names that carry buyback-driven negative or thin equity: AAPL, V, MA, KO, MCD, HD and others." (screen L87)
   - *Memory-desk flag:* the screen's heading for this oddity reads "A filter rewards high leverage", but its body describes the opposite effect. The body is what the evidence supports. The screen file is not edited.
   - Candidate action: choose, before the run, a leverage measure that buybacks do not distort.
4. **The discount rate must stay consistent across sessions, or each change must be disclosed.**
   - 4 Dec used 12% (β 1.5; `reports/equity/2026-12-04-mrvl-amd-valuation.md` L21). 10 Dec used own betas, 8.8–9.7% (val L24, L28-29).
   - The change was disclosed only in the anti-anchoring note (val L97). The method line calls the formula "the 4 Dec convention" (val L24).
   - Downstream, the CEO quoted 12% model values as if they were comparable central values: "The CEO's $296 and $62 are unblended." (CRO L82)
   - Evidence: CRO L79-82.
   - Candidate action: every valuation states its discount rate against the previous session's and labels any change in the headline table.
5. **Webull data errors.**
   - Citigroup's snapshot showed `eps_ttm` 0.0000 next to `eps` 6.99, so C failed the EPS filter on a data error (screen L84).
   - The same family on file:
     - BRK.B's P/E 0.010 and P/B 0.001 are per-A-share figures set against the B price (screen L59);
     - WFC's P/B of 1.32 includes preferred, against 1.46× on common (fin L126);
     - Webull's MDT normalised EPS double-counts the gain (fin L73, L126);
     - C's EPS field is blank in the comps (val L52).
   - This is the L-002 family.
   - Candidate action: sanity-check each snapshot field a filter uses (for example `eps_ttm` against `eps`) before the run, and list every failure caused by data rather than by the rule.

**Memory-desk additions** (not in the CEO's list; for the CEO to accept or drop):

6. **A one-off gain carried MDT through the ROE filter.** Ex-gain, MDT's 4-quarter ROE is 9.4% (fin L78) or ~10.3% (picks L8), under 12%. OXY's TTM EPS carried a similar gain (picks L13). A screen on reported figures should flag one-offs before ranking, not after.
7. **The AI-cluster exclusion must use the CRO's latest tier list.** QCOM ranked #6 because the 17 Nov list did not name it (screen L86). It is now Tier A (CRO L72).
8. **The screen and the valuation priced on intraday quotes** (13:06 ET), not closes (val L3; screen L53). The CRO re-based to closes, and the margins moved (INTU 23.0% → 21.5%). Date-stamp which price is used in every headline table.
9. **Confirmed strength: the pre-registration held.**
   - The rule commit precedes the data pull by about two minutes, per the reflog timestamps.
   - The oddities were reported, not fixed (screen L46, L78-87).
   - 𢦀鳩仔 fixed R1–R8 before his first run and disclosed his own anchoring flags (val L7, L104-105).

## Updates (append-only, dated)

- 2026-12-11 — Record created by 腦大裝草. In `config/watchlist.yaml`:
  - INTU, MDT and WFC were added to `research`, with their triggers and a pointer here.
  - A comment-only QCOM line was added under `ai`, because the watchlist had no QCOM entry to update.
  - No other structure was changed.

*Limits of the AI: the firm cannot predict prices, and its agents share one data pack, so their agreement is consistency, not independent confirmation (`knowledge/ai-limitations.md`). Fair values are models, not forecasts. Research and decision support, not financial advice.*

---

**Correction 2026-12-13 (CEO, per CRO rounding ruling in `reports/risk/2026-12-10-value-picks-cro.md`):** price triggers are the unrounded rule rounded **down** to the whole dollar, never up. INTU: daily close ≤ $187 (not $188). MDT: ≤ $38 (not $39). WFC stays $43. These are 12%-rate triggers; per the CRO's 13 Dec confirmation they lapse as buy triggers if the Owner picks option B or D.
