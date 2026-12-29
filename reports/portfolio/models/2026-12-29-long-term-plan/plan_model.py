"""What saving HK$2,000 a month for 20 years would have become, on real past prices. Not a forecast.

Rules (fixed before the first run):
- Start: US$5,063.91 of QQQ (7.469 shares at the 22 Dec 2026 close). Savings: HK$2,000 / 7.80 = US$256.41, added at each month-end close, 240 times.
- Month returns: close to close, dividends reinvested, from raw_monthly.csv. December 2026 is left out (not finished).
- 'Cash' = T-bill fund (BIL). Before June 2007 there is no BIL data, so cash earns 0% there (too low, stated in the report).
- Mixes are set back to their weights every month. No fees, no tax here; both are sized separately under "costs".
- Every 20-year window in the data is used; they overlap almost completely.
"""
import csv, hashlib, json, os, sys
H = os.path.dirname(os.path.abspath(__file__))
RAW = os.path.join(H, "../../../quant/models/2026-12-29-industry-momentum/data/raw_monthly.csv")
SHA = "210254ed7b7d250b8865827ec7c7ebe0a5e00672a3c9d61d2c67b365f0381869"
START, PAY, N = 5063.91, 2000 / 7.80, 240
MIX = {"QQQ 100%": 1.0, "QQQ 80% / cash 20%": 0.8, "QQQ 60% / cash 40%": 0.6, "Cash 100%": 0.0}

def returns():
    assert hashlib.sha256(open(RAW, "rb").read()).hexdigest() == SHA, "price file changed"
    px = {}
    for r in csv.DictReader(open(RAW)):
        if r["month"] <= "2026-11": px.setdefault(r["symbol"], {})[r["month"]] = float(r["close"])
    q, b, ms = px["QQQ"], px["BIL"], sorted(px["QQQ"])
    return [(m, q[m] / q[p] - 1, b[m] / b[p] - 1 if p in b else 0.0) for p, m in zip(ms, ms[1:])]

def grow(rs, start=START, pay=PAY):
    """Month-end values. First the month's return on the old balance, then the new saving."""
    v, out = start, []
    for r in rs: v = v * (1 + r) + pay; out.append(v)
    return out

def yearly(final, start=START, pay=PAY, n=N):
    """Money-weighted return a year that gives the same final value."""
    lo, hi = -0.05, 0.05
    for _ in range(200):
        mid = (lo + hi) / 2
        if grow([mid] * n, start, pay)[-1] > final: hi = mid
        else: lo = mid
    return (1 + mid) ** 12 - 1

def window(rs, w, add=0.0):
    """w in QQQ, the rest in cash. add: extra yearly return on 10% of the money (the system), taken from the cash return."""
    return [w * q + (1 - w) * b + 0.10 * add / 12 for _, q, b in rs]

def describe(path, paid):
    peak = fall = below = 0
    for i, v in enumerate(path):
        peak = max(peak, v); fall = min(fall, v / peak - 1); below += v < paid[i] - 0.005   # half a cent: rounding only (found by Tom)
    return fall, below

def main():
    R = returns(); starts = range(len(R) - N + 1); paid = [START + PAY * (i + 1) for i in range(N)]
    out = {"paid_in": paid[-1], "windows": len(starts), "first_start": R[0][0], "last_start": R[starts[-1]][0], "mixes": {}}
    rows = []
    for name, w in MIX.items():
        res = []
        for s in starts:
            path = grow(window(R[s:s + N], w)); fall, below = describe(path, paid)
            res.append((path[-1], R[s][0], fall, below)); rows.append([name, R[s][0], R[s + N - 1][0], round(path[-1], 2), round(fall, 6), below])
        res.sort(); mid = res[len(res) // 2]
        out["mixes"][name] = {k: {"final": r[0], "start": r[1], "yearly": yearly(r[0]), "worst_fall": r[2], "months_below_money_in": r[3]}
                              for k, r in (("worst", res[0]), ("middle", mid), ("best", res[-1]))}
        out["mixes"][name]["deepest_fall_any_window"] = min(r[2] for r in res)
    out["assumed"] = {f"{int(g*100)}%": grow([(1 + g) ** (1 / 12) - 1] * N)[-1] for g in (0.0, 0.02, 0.04, 0.06, 0.08)}
    a = out["assumed"]["6%"]
    out["late_crash"] = {"before": a, "fall": -0.810776, "after": a * (1 - 0.810776)}
    # The system at 10% of the money, against the same 10% in cash; middle window of 90% QQQ / 10% cash
    base = sorted((grow(window(R[s:s + N], 0.9))[-1], s) for s in starts); b, s = base[len(base) // 2]
    out["system"] = {"base_final": b, "start": R[s][0], **{f"{x:+.2%}": grow(window(R[s:s + N], 0.9, x))[-1] - b for x in (-0.0072, -0.0023, 0.0, 0.02)}}
    out["system_at_assumed_6%"] = {f"{x:+.2%}": grow([(1.06 + 0.10 * x) ** (1 / 12) - 1] * N)[-1] - a for x in (-0.0072, 0.0, 0.02)}
    m = lambda g: (1 + g) ** (1 / 12) - 1
    out["saving_more"] = {f"HK${h}": {f"{int(g*100)}%": grow([m(g)] * N, pay=h / 7.80)[-1] for g in (0.0, 0.04, 0.08)} for h in (1000, 2000, 3000)}
    ten = sorted((grow([q for _, q, _ in R[s:s + 120]])[-1], R[s][0]) for s in range(len(R) - 119))
    out["ten_years"] = {"paid_in": START + PAY * 120, "windows": len(ten), "worst": ten[0], "windows_below_money_in": sum(v < START + PAY * 120 for v, _ in ten)}
    out["costs"] = {
        "dividend_yield": 3.47895 / 677.99, "withheld_30pct_a_year": 0.30 * 3.47895 / 677.99,   # last four QQQ payouts (Webull, 29 Dec) / 22 Dec close
        "withheld_effect_at_6%": grow([m(0.06 - 0.30 * 3.47895 / 677.99)] * N)[-1] - a,
        "futu_part_share_fee": min(0.0099 * PAY, 0.99), "futu_fee_pct": min(0.0099 * PAY, 0.99) / PAY,
        "years_to_60000": {f"{int(g*100)}%": next(i + 1 for i, v in enumerate(grow([m(g)] * 400)) if v > 60000) / 12 for g in (0.0, 0.04, 0.08)}}
    json.dump(out, open(os.path.join(H, "results", "plan.json"), "w"), indent=1)
    with open(os.path.join(H, "results", "windows.csv"), "w", newline="") as f:
        csv.writer(f).writerows([["mix", "first_month", "last_month", "final_usd", "worst_fall", "months_below_money_in"]] + rows)
    print(json.dumps(out, indent=1))

if __name__ == "__main__":
    g = 0.005; v = grow([g] * N)[-1]; book = START * (1 + g) ** N + PAY * ((1 + g) ** N - 1) / g
    assert abs(v - book) < 1e-6 and abs(yearly(v) - ((1 + g) ** 12 - 1)) < 1e-9, "textbook check failed"
    assert abs(grow([0.0] * N)[-1] - (START + PAY * N)) < 1e-6
    print("textbook check: pass"); main()
