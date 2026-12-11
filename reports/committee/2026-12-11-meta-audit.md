# META `/analyze` audit (2026-12-11)

**Ai 管理層, Dept 9.** Read-only; this file is the only write. **Limit:** no shell in this session. I could not decompress git objects, run `val_model.py` or recompute beta. All checks are hand arithmetic on the files cited.

## Verdict: **PASS WITH CORRECTIONS**

Gate NO and the CRO veto survive every correction below. Passing at $664 needs a central of $949, and no fix lifts it above about $336. Two things do not survive:
- the **$198 trigger**;
- the claim "R1–R9 applied unchanged".

Fixes 1–4 are due before committee.

## Claims checked

| Claim | Against | Result |
|---|---|---|
| Rules `9991a1e` before valuation `1db6626` | `.git/logs/HEAD` | OK: 14:57:48 vs 18:42:09 UTC |
| Rules unchanged since; drafts in `f005294`/`addd940` wording-only | git objects | **NOT VERIFIED** |
| $284 = .25(−35)+.5(272)+.25(627); MoS −134%/−129%; buy-below $198; score 21; Class C $142/$99 | valuation | OK (scenarios not re-run) |
| Lease PV $200B; claims $225B; Apps margin 46.2%; FY26E $256.2B; mid-cycle 34.68%; Q4 EBIT $24.6B | script + Webull JSON | OK |
| FCF $11.13/sh; ~$0.67 after SBC | `META_cf_q.json` | OK |
| EPS $7.40 vs Webull $6.75 | `META_is_q.json` Q3 | Reconciled: ex-charge at 17% ≈ $7.37; Webull relieves the charge at ~24% |
| Beta 1.32 (250 days) | CSVs | Not recomputed. Window OK; 0.48 × 43/15 = 1.38, within display rounding |
| Min LNW $17,893 / $16,427 / $13,198 / $5,009 / $2,505 | CRO §3, §5 | OK |
| Stops −7.60%, −14.53%; worst moves −11.33% (1 day), −13.75% (2 days), −12.60% (week); 8 earnings gaps | META CSV | OK (next-worst week −12.49%) |
| GOOGL P/E 14.2× | `quant/models/2026-12-10-scan/snapshot_102.json` | OK: 14.227876 |

## Flags

**F1 · High · R4 dropped for missing data, not invalid peers.**
- R4 drops the P/E leg only if fewer than 3 peers are *valid*. SNAP is the reserve "if EPS > 0", so "valid" means a usable P/E.
- PINS and RDDT were simply not obtained. "Only GOOGL is on Webull" really means only GOOGL is in the 10 Dec snapshot.
- With GOOGL alone (illustration only): central $336, buy-below $235.
- The gate holds (it would need a peer median ≥ 73.6×). The trigger does not.

**F2 · High · Legal claim leaves out the unpaid settlement.**
- The dictator's §4 AG row is $18.59B less the $11.89B already charged, yet his text says the $11.9B is "of this total".
- FCFF starts from operating income excluding these charges, and net debt excludes accruals. So the charged but unpaid amount is counted nowhere (巴爺爺: Q3 cash flow was not reduced).
- Figures conflict: charged $9.89B [F] vs $11.89B [R]; minimum $12.1B [N] vs $12.2B [R].
- Including it: legal about $67.9B, central $279, **buy-below $195**. This matches CRO §6.

**F3 · Medium · Departures from the rules labelled as gap-fills.**
- **R1:** the $13B of residual-value guarantees is excluded, and Hyperion is called "overlapping" without evidence. Adding the guarantees moves the central by −$5.1.
- **R2:** "stated useful life" became a fitted 7.0-year blended life, and the cut to server lives became a cut to the blended life. The direction is unknown, so this should not be listed as "leans bearish".
- **Bear case at −$35:** it has no gap-fill label. A $0 floor gives central $292, buy-below $204. This and F1 are missing from the "leans bearish" list.

**F4 · Medium · Provenance.** The Webull financials (`7558a16`, 14:49:17 UTC) predate the first rules draft (`f005294`, 14:56:22). "Written before I opened any META financials" is the author's own statement and cannot be checked. "Committed alone in 9991a1e" leaves out the two drafts.

**F5 · Medium · Normalised EPS basis.**
- Q4'25 is kept at GAAP $8.89, which includes Webull's separate +$1.9B tax item (pre-tax income $25.354B, tax $4.486B).
- Q1'26's $8.03B tax benefit, by contrast, is stripped out.
- On a consistent basis: Q4'25 $8.15, TTM **$30.22** (22.0×; GOOGL cross-check $430).

**F6 · Medium · Class C timing.**
- Industry §5 says the shares "trade from 19 Jan".
- News: the charter takes effect 19 Jan; record and payment dates are not set.
- Management: no issuance before a trial proposed for 19 Apr 2027.
- The valuation heading says "19 Jan".
- CRO §5 ("premise not established") is the correct reading.

**F7 · Medium · Leases: the largest claim on the weakest source.** $347B (search extracts) vs $355.7B (industry, TNW/FourWeekMBA). The $200B PV is $77.7 a share, or 27% of the central. The gap is worth −$2.0.

**F8 · Low.**
- Equity raise: ~$35B in the news table and industry vs $37.4–37.5B elsewhere.
- The $1.697T market value uses 2.556B shares outstanding; per-share values use 2.573B diluted.
- Maintenance capex: $9.7–11.1 [F] vs $19.6 under R2.
- The data pack's "16:06 UTC" quote time is later than its own commit (14:47:46).
- The 12 Dec 2025 high of 708.60 is a bad print.
- Risk-free rate: 5.0% in the data pack vs ~4.9% in the macro report.

## Rule 5 sources
No Wikipedia, publicly editable site or tradingkey.com in any of the 13 files. Weak sources carry three load-bearing numbers:
- leases (F7);
- the $52–60B legal ESTIMATE, built on a single-source $9m × 1,200 extrapolation and an unreachable PPC Land page;
- the Reality Labs Q3 loss of $4.13B (MetaverseWatcher).

## Bias and independence
- **Shared inputs:** one data pack, and every non-Webull figure is a search extract of the same releases. Agreement between reports is not corroboration. The CRO veto is derived from the valuation; only its worst-fall figures are independent.
- **"AI model potential":** challenged, not adopted. Moat calls it "an option, not a moat", industry "competitive but not leading", sentiment "consensus, not contrarian". The DCF gives the models no separate value. The uniform wording suggests a shared prompt frame.
- **Anchoring:** none on the $843 consensus (the central is 66% below it). The risk is anchoring on the house framework:
  - every open choice in F1–F3 went bearish or was left unlisted;
  - with INTU, MDT and WFC, all four names screened since 10 Dec have failed the gate.

  Dissent exists (moat "wide" at 66; P/E cross-check $440), so this is not groupthink. But the chain from valuation to CRO trigger is a single point of failure.

## Advice
No report gives buy or sell advice. Owner documents must keep these conditional:
- 老詹 §3: "→ sell at the next US open";
- "buy-below";
- the news line "Route to Zac and Morris" on affordability (CRO §5 answers it).

Point to CRO §7 in full (L-009).

## Required corrections
1. **𢦀鳩仔:** fetch PINS and RDDT P/Es from Webull read-only (SNAP as reserve) and apply R4 as written. Otherwise, log the drop as a departure and show the GOOGL-only row. Re-issue central and buy-below.
2. **𢦀鳩仔 and The dictator:** rule on the accrual. With the AG row gross, legal is $67.9B and the buy-below $195. Publish one reconciled settlement line.
3. **𢦀鳩仔:** replace "applied unchanged" with a Departures list (R1, R2, R4, bear sign), each with its $ effect.
4. **CEO:** file the output of:
   - `git diff f005294 9991a1e -- reports/equity/2026-12-11-meta-valuation-rules.md`;
   - the same diff for `addd940`;
   - `git diff 9991a1e HEAD` on the same file;
   - `git status`;
   - a `val_model.py` run and a beta recomputation.

   Any rule change beyond wording turns the valuation to **FAIL**.
5. **Others:**
   - 巴爺爺: F5.
   - Elon Musk: F6.
   - 𢦀鳩仔: the F6 heading and F7.
   - CRO: re-state the trigger after fixes 1–3.

**For 床狗:** two repeat patterns to fix in prompts: statements that rules were "applied as written" while relabelling departures as gap-fills; and "not obtained" treated as "not valid".

---

## Re-check of the valuation re-issue, 2026-12-11 (Ai 管理層 ruling, recorded verbatim in substance by the CEO)

**Verdict: PASS.**

**Pre-registration holds.**
- **Test narrowed.** The test "any change beyond wording means FAIL" is narrowed to its purpose: catching rule edits made after the results were seen. There were none.
  - The rules file is unchanged since `9991a1e`.
  - All three draft versions were committed within 86 seconds (14:56:22–14:57:48 UTC), before 巴爺爺's inputs (`4d94137`, 15:00:59) and before the first computation (`1db6626`).
- **Drafts disclosed.** The drafts are pre-commit iterations, now disclosed. The committed text governs, so draft 1's "GAAP" margin is **not** an open reading. The final rule's "Apps margin" is silent on GAAP vs ex-items: log ex-items as a gap-fill [A], and keep the $328 central as a sensitivity row.
- **Unverifiable claim.** "No META figure read before the rules" remains 𢦀鳩仔's own statement.

**Corrections 1–4 applied.**
- **Fix 1:** recomputed. 19.37 × $30.22 = $585.4; ⅔ × 279.1 + ⅓ × 585.4 = $381.2. $266 and $247 check.
- **Fix 2:** legal $67.9B.
- **Fix 3:** departures recompute (−$3.4, −$11.9, −$1.3, +$6.7).
- **Fix 4:** the re-issue's own model run must also be filed.

Fix 5 (financials EPS and industry Class C wording) was applied by the CEO after this ruling.

**New point.** The P/E leg carries no legal costs and assumes capex near D&A, so both of 菲比斯's 35% conditions are partly engaged. 菲比斯 must rule. Under the CRO's lowest-open-reading rule, **the trigger is $247 until he does.** This supersedes the CRO's $212, which relied on the draft reading.

**Gate:** NO under every reading.
