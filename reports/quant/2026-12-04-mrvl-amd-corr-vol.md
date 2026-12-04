# MRVL, AMD and AVGO: correlation and volatility (2026-12-04)

**Run by:** CEO, for the committee pack.
- **Data:** Webull read-only daily closes:
  - MRVL and AMD: 300 bars to the 3 Dec close, pulled 4 Dec;
  - AVGO: 300 bars to the 2 Dec close, pulled 3 Dec.
- **Method:** simple daily returns on common dates ending 2 Dec, Pearson correlation, and annualised volatility (sample standard deviation × √252).
- **Scope:** arithmetic on history only. It does not forecast future correlation.

| Window | MRVL–AMD | AMD–AVGO | MRVL–AVGO | Vol MRVL | Vol AMD | Vol AVGO |
|---|---|---|---|---|---|---|
| 20 sessions (3 Nov → 2 Dec) | 0.83 | 0.90 | 0.79 | 131% | 130% | 85% |
| 60 sessions (8 Sep → 2 Dec) | 0.83 | 0.86 | 0.75 | 98% | 91% | 58% |
| 120 sessions (11 Jun → 2 Dec) | 0.80 | 0.74 | 0.68 | 95% | 82% | 51% |
| 250 sessions (3 Dec 2025 → 2 Dec) | 0.63 | 0.62 | 0.57 | 89% | 76% | 50% |

**Reading:**
- In every window, both names move with AVGO, and more tightly the more recent the window.
- Both are **1.5 to 1.8 times as volatile as AVGO**. Over 250 sessions, AMD is 76% and MRVL 89%, against AVGO's 50%.
- Swapping AVGO for either name **raises** risk per dollar. It does not diversify it.
- This matches 老詹's 20-session figures (`reports/technical/2026-12-04-mrvl-amd-technicals.md`) and Elon Musk's hand calculation (`reports/industry/2026-12-04-mrvl-amd-industry.md`).

*Research and decision support, not financial advice.*
