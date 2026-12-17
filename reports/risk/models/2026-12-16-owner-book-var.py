#!/usr/bin/env python3
"""Mo Peter (VaR, Dept 6), 2026-12-16: 1-day VaR of the Owner's book on fresh QQQ bars.

Commission: CRO ruling reports/risk/2026-12-16-owner-portfolio-cro.md section 4 (VaR row UNDETERMINED).
Run:   python3 -I /home/user/horse-monitor/reports/risk/models/2026-12-16-owner-book-var.py
Needs: standard library + PyYAML (already installed; nothing pip-installed for this).

Inputs (all read from files, nothing typed in):
  - Webull read-only daily bars, JSON result[0].result[] (newest first), 2024-11-18 .. 2026-12-15:
    reports/equity/models/2026-12-16-googl-nvda/webull/{QQQ,SPY,GOOGL,NVDA}_bars.json
  - config/portfolio.yaml  (QQQ value_usd_approx, cash_balance, liquid_net_worth_usd_approx; Owner chat 16 Dec,
    NOT broker-verified)
  - config/risk-limits.yaml portfolio.max_var_95_1d

Conventions (stated, not hidden):
  - Simple daily close-to-close returns. Cash is counted at zero return and zero risk.
  - Book return = sum_i (position_i / LNW) * r_i, so every percentage is of LNW (US$6,460), as the CRO uses.
  - Parametric: zero mean, normal, z95 = 1.6449; sigma = sample stdev of the window's returns.
  - Windows: 20d / 60d / 1y = last 20 / 60 / 252 returns; 2y = last 504 returns (2 x 252).
  - Historical simulation (HS): empirical 5th percentile of the window's book returns, linear interpolation
    between order statistics (the numpy 'linear' rule).
  - EWMA (RiskMetrics): var_{t+1} = lam*var_t + (1-lam)*r_t^2, lam 0.94, zero mean, seeded with the sample
    variance of the first 60 returns (seed weight after 519 updates is 0.94^459, i.e. nil).
  - ES97.5: parametric/EWMA = sigma * phi(z97.5)/0.025; HS = mean of the worst ceil(2.5% x n) returns.
  - 10-day = 1-day x sqrt(10) (assumes i.i.d. returns; it understates risk when volatility clusters).
"""
import hashlib
import json
import math
from statistics import NormalDist, stdev, variance

import yaml

ROOT = "/home/user/horse-monitor"
DATA = ROOT + "/reports/equity/models/2026-12-16-googl-nvda/webull"
TICKERS = ["QQQ", "SPY", "GOOGL", "NVDA"]
LAM = 0.94
N = NormalDist()
Z95, Z99, Z975 = N.inv_cdf(0.95), N.inv_cdf(0.99), N.inv_cdf(0.975)
ES_K = N.pdf(Z975) / 0.025  # normal ES97.5 multiplier on sigma
WINDOWS = {"20d": 20, "60d": 60, "1y": 252, "2y": 504}


# ---------------------------------------------------------------- inputs
def sha(path):
    return hashlib.sha256(open(path, "rb").read()).hexdigest()[:16]


pf_path, rl_path = ROOT + "/config/portfolio.yaml", ROOT + "/config/risk-limits.yaml"
pf = yaml.safe_load(open(pf_path))
rl = yaml.safe_load(open(rl_path))
qqq_rows = [h for h in pf["holdings"] if h["ticker"] == "QQQ"]
assert len(qqq_rows) == 1 and len(pf["holdings"]) == 1, "book is not QQQ-only; script must be extended"
QQQ_USD = float(qqq_rows[0]["value_usd_approx"])
CASH = float(pf["cash_balance"])
LNW = float(pf["liquid_net_worth_usd_approx"])
LIMIT = float(rl["portfolio"]["max_var_95_1d"])
W_QQQ = QQQ_USD / LNW
print(f"[C] {pf_path.split(ROOT + '/')[1]} sha {sha(pf_path)}: QQQ US${QQQ_USD:,.2f}  cash US${CASH:,.2f}  "
      f"LNW US${LNW:,.2f}  (QQQ+cash = {QQQ_USD + CASH:,.2f})")
print(f"[C] {rl_path.split(ROOT + '/')[1]} sha {sha(rl_path)}: max_var_95_1d = {LIMIT}")
print(f"[D] QQQ weight of LNW = {W_QQQ:.4%}; cash weight = {CASH / LNW:.4%}")

closes = {}
for t in TICKERS:
    p = f"{DATA}/{t}_bars.json"
    bars = json.load(open(p))["result"][0]["result"]
    d = {b["time"][:10]: float(b["close"]) for b in bars}
    assert len(d) == len(bars), f"{t}: duplicate dates"
    closes[t] = d
    ds = sorted(d)
    print(f"[C] {p.split(ROOT + '/')[1]} sha {sha(p)}: {len(bars)} bars {ds[0]}..{ds[-1]}, last close {d[ds[-1]]}")
dates = sorted(set.intersection(*(set(closes[t]) for t in TICKERS)))
assert all(len(closes[t]) == len(dates) for t in TICKERS), "bar dates differ across tickers"
R = {t: [closes[t][dates[i]] / closes[t][dates[i - 1]] - 1 for i in range(1, len(dates))] for t in TICKERS}
RD = dates[1:]  # date of each return
n = len(RD)
print(f"[D] {n} aligned daily returns {RD[0]}..{RD[-1]}")


# ---------------------------------------------------------------- tools
def hs_q(x, p):
    """Empirical p-quantile, linear interpolation (numpy default)."""
    s = sorted(x)
    h = (len(s) - 1) * p
    lo = math.floor(h)
    hi = min(lo + 1, len(s) - 1)
    return s[lo] + (h - lo) * (s[hi] - s[lo])


def hs_es(x, p=0.025):
    s = sorted(x)
    k = math.ceil(p * len(s))
    return -sum(s[:k]) / k


def ewma_var_series(r, lam=LAM, seed_n=60):
    """Returns list f where f[i] = variance forecast for r[i] made with r[0..i-1]; f[len(r)] = next-day forecast."""
    v = variance(r[:seed_n])
    f = []
    for x in r:
        f.append(v)
        v = lam * v + (1 - lam) * x * x
    f.append(v)
    return f


def cov(a, b):
    ma, mb = sum(a) / len(a), sum(b) / len(b)
    return sum((x - ma) * (y - mb) for x, y in zip(a, b)) / (len(a) - 1)


def ewma_cov_next(a, b, lam=LAM, seed_n=60):
    c = cov(a[:seed_n], b[:seed_n])
    for x, y in zip(a, b):
        c = lam * c + (1 - lam) * x * y
    return c


def book_returns(weights, lo=0):
    return [sum(w * R[t][i] for t, w in weights.items()) for i in range(lo, n)]


def measures(weights):
    """1-day VaR95 (and ES97.5) of a book, as fraction of LNW, for every method."""
    out = {}
    names = list(weights)
    for lab, k in WINDOWS.items():
        lo = n - k
        sig2 = sum(weights[a] * weights[b] * cov(R[a][lo:], R[b][lo:]) for a in names for b in names)
        s = math.sqrt(sig2)
        out[f"Param {lab}"] = (Z95 * s, ES_K * s, s)
    for lab in ("2y", "1y"):
        br = book_returns(weights, n - WINDOWS[lab])
        out[f"HS {lab}"] = (-hs_q(br, 0.05), hs_es(br), stdev(br))
    sig2 = sum(weights[a] * weights[b] * ewma_cov_next(R[a], R[b]) for a in names for b in names)
    s = math.sqrt(sig2)
    out["EWMA 0.94"] = (Z95 * s, ES_K * s, s)
    return out


# ---------------------------------------------------------------- 1 + 2: book VaR, weight at 3%
print("\n=== Task 1/2: book 1-day VaR95, % of LNW; QQQ weight at which VaR95 = limit ===")
q_alone = measures({"QQQ": 1.0})  # QQQ at 100%: book VaR is linear in the QQQ weight (cash = 0)
base = measures({"QQQ": W_QQQ})
print(f"{'method':<11}{'QQQ ann vol':>12}{'VaR95 %':>9}{'VaR95 $':>9}{'ES97.5 %':>10}{'ES $':>7}"
      f"{'vs 3%':>7}{'w at 3%':>9}{'QQQ $ max':>10}{'trim $':>8}{'VaR99 %':>9}{'10d VaR95':>10}{'@40%':>7}")
for m, (v, es, s) in base.items():
    vq = q_alone[m][0]
    wstar = LIMIT / vq
    sig_q = q_alone[m][2] * math.sqrt(252)
    v99 = (Z99 / Z95) * v if not m.startswith("HS") else -hs_q(book_returns({"QQQ": W_QQQ}, n - WINDOWS[m[3:]]), 0.01)
    print(f"{m:<11}{sig_q:>12.1%}{v:>9.2%}{v * LNW:>9.0f}{es:>10.2%}{es * LNW:>7.0f}"
          f"{('FAIL' if v > LIMIT else 'pass'):>7}{wstar:>9.1%}{wstar * LNW:>10.0f}{max(0, QQQ_USD - wstar * LNW):>8.0f}"
          f"{v99:>9.2%}{v * math.sqrt(10):>10.2%}{0.40 * vq:>7.2%}")

# ---------------------------------------------------------------- method comparison diagnostics
print("\n=== Divergence diagnostics (QQQ) ===")
for lab, k in (("2y", 504), ("1y", 252), ("60d", 60), ("20d", 20)):
    x = R["QQQ"][n - k:]
    m = sum(x) / k
    sd = stdev(x)
    sk = sum((y - m) ** 3 for y in x) / k / sd ** 3
    ku = sum((y - m) ** 4 for y in x) / k / sd ** 4 - 3
    worst = min(range(n - k, n), key=lambda i: R["QQQ"][i])
    best = max(range(n - k, n), key=lambda i: R["QQQ"][i])
    print(f"{lab:>4}: {RD[n - k]}..{RD[-1]} mean {m:+.3%} sd {sd:.3%} skew {sk:+.2f} excess kurt {ku:.2f} "
          f"HS5% {hs_q(x, 0.05):+.3%} vs normal {-Z95 * sd:+.3%}; worst {RD[worst]} {R['QQQ'][worst]:+.2%}; "
          f"best {RD[best]} {R['QQQ'][best]:+.2%}; days < -3%: {sum(1 for y in x if y < -0.03)}")

# ---------------------------------------------------------------- volatility regime
print("\n=== Volatility regime (QQQ, annualised) ===")
roll20 = [(RD[i], stdev(R["QQQ"][i - 19:i + 1]) * math.sqrt(252)) for i in range(19, n)]
cur20 = roll20[-1][1]
pct = sum(1 for _, v in roll20 if v <= cur20) / len(roll20)
print(f"20d vol now {cur20:.1%}; percentile within {len(roll20)} rolling 20d windows {roll20[0][0]}..{roll20[-1][0]}: {pct:.0%}")
mx = max(roll20, key=lambda z: z[1])
print(f"max rolling 20d vol {mx[1]:.1%} at {mx[0]}")
mxr = max((z for z in roll20 if z[0] >= "2026-09-01"), key=lambda z: z[1])
print(f"max rolling 20d vol since 2026-09-01: {mxr[1]:.1%} at {mxr[0]}")
for dd in ("2025-04-30", "2025-12-15", "2026-09-30", "2026-10-30", "2026-11-19", "2026-11-23", "2026-12-01", "2026-12-15"):
    hit = [v for d_, v in roll20 if d_ == dd]
    if hit:
        print(f"  20d vol at {dd}: {hit[0]:.1%}")
ew = ewma_var_series(R["QQQ"])
print(f"EWMA vol: forecast for 16 Dec {math.sqrt(ew[-1] * 252):.1%}; peak "
      f"{max(math.sqrt(v * 252) for v in ew[1:]):.1%}")
for dd in ("2026-11-20", "2026-11-23", "2026-11-24", "2026-12-15"):
    i = RD.index(dd)
    print(f"  EWMA vol after {dd} close: {math.sqrt(ew[i + 1] * 252):.1%}")
a2 = [x * x for x in R["QQQ"]]
print(f"clustering: lag-1 autocorrelation of squared returns, full file: "
      f"{cov(a2[:-1], a2[1:]) / math.sqrt(variance(a2[:-1]) * variance(a2[1:])):.2f}")
print(f"days with |r|>3%: last 30 sessions {sum(1 for x in R['QQQ'][-30:] if abs(x) > 0.03)}, "
      f"preceding {n - 30} sessions {sum(1 for x in R['QQQ'][:-30] if abs(x) > 0.03)}")
i23 = dates.index("2026-11-23")
print(f"QQQ close 2026-11-23 {closes['QQQ']['2026-11-23']} -> 2026-12-15 {closes['QQQ']['2026-12-15']} "
      f"({closes['QQQ']['2026-12-15'] / closes['QQQ']['2026-11-23'] - 1:+.2%})")
print("Implied vol: no VXN / QQQ option-chain file in the data folder -> not assessed.")

# ---------------------------------------------------------------- backtest
print("\n=== Calibration: out-of-sample 1-day VaR95 breaches, QQQ (book breach = QQQ breach) ===")
T0 = 252  # first return with a full 1y look-back
tn = n - T0
print(f"test window {RD[T0]}..{RD[-1]}, {tn} days, expected breaches {0.05 * tn:.1f}")


def kupiec(x, t, p=0.05):
    ph = x / t
    ll0 = (t - x) * math.log(1 - p) + x * math.log(p)
    ll1 = (t - x) * math.log(1 - ph) + (x * math.log(ph) if x else 0)
    lr = -2 * (ll0 - ll1)
    return math.erfc(math.sqrt(lr / 2))


rq = R["QQQ"]
fc = {
    "Param 20d": lambda i: Z95 * stdev(rq[i - 20:i]),
    "Param 60d": lambda i: Z95 * stdev(rq[i - 60:i]),
    "Param 1y": lambda i: Z95 * stdev(rq[i - 252:i]),
    "HS 1y": lambda i: -hs_q(rq[i - 252:i], 0.05),
    "EWMA 0.94": lambda i: Z95 * math.sqrt(ew[i]),
}
for m, f in fc.items():
    br = [i for i in range(T0, n) if rq[i] < -f(i)]
    last60 = sum(1 for i in br if i >= n - 60)
    last20 = sum(1 for i in br if i >= n - 20)
    print(f"{m:<10} breaches {len(br):>3} ({len(br) / tn:.1%}) Kupiec p {kupiec(len(br), tn):.2f}; "
          f"last 60d {last60} (exp 3.0); last 20d {last20} (exp 1.0); dates last 60d: "
          f"{[RD[i] for i in br if i >= n - 60]}")
print("Param 2y / HS 2y: no out-of-sample test possible (520 bars give no 2-year look-back before the test window).")

# ---------------------------------------------------------------- CRO stale-input reconciliation
i = RD.index("2026-11-23")
print(f"\n[D] reconciliation: 20d QQQ vol at 2026-11-23 close from these bars = "
      f"{stdev(rq[i - 19:i + 1]) * math.sqrt(252):.1%} (CRO cited 48.0% from 23 Nov inputs)")

# ---------------------------------------------------------------- 3: marginal one share
print("\n=== Task 3: one whole share bought with cash (information only; CRO: no room) ===")
for t in ("GOOGL", "NVDA"):
    px = closes[t][dates[-1]]
    w = {"QQQ": W_QQQ, t: px / LNW}
    new = measures(w)
    print(f"{t}: 15 Dec close US${px} = {px / LNW:.2%} of LNW; cash after US${CASH - px:,.2f} = {(CASH - px) / LNW:.1%}")
    for m in base:
        dv = new[m][0] - base[m][0]
        print(f"   {m:<10} VaR95 {base[m][0]:.3%} -> {new[m][0]:.3%}  delta {dv * 100:+.3f}pp  US${dv * LNW:+.1f}  "
              f"{('FAIL' if new[m][0] > LIMIT else 'pass')}")
    # stand-alone vol and correlation with QQQ, 1y and 20d
    for lab, k in (("1y", 252), ("20d", 20)):
        a, b = R[t][n - k:], R["QQQ"][n - k:]
        rho = cov(a, b) / math.sqrt(variance(a) * variance(b))
        print(f"   {lab}: {t} ann vol {stdev(a) * math.sqrt(252):.1%}, corr with QQQ {rho:.2f}")

# ---------------------------------------------------------------- data checks (added 2026-12-17 on CEO data notes)
print("\n=== Data checks ===")
for t in TICKERS:
    vol = {b["time"][:10]: b["volume"] for b in json.load(open(f"{DATA}/{t}_bars.json"))["result"][0]["result"]}
    print(f"{t}: 2026-11-26 present {('2026-11-26' in closes[t])}; 2026-11-27 present {('2026-11-27' in closes[t])} "
          f"close {closes[t].get('2026-11-27')} volume {vol.get('2026-11-27')} (25 Nov volume {vol.get('2026-11-25')})")
for t in TICKERS:
    raw = {b["time"][:10]: b["close"] for b in json.load(open(f"{DATA}/{t}_bars.json"))["result"][0]["result"]}
    from decimal import Decimal
    sub = sorted(d for d, s in raw.items() if (Decimal(s) * 100) != (Decimal(s) * 100).to_integral_value())
    whole = sorted(d for d, s in raw.items() if (Decimal(s) * 100) == (Decimal(s) * 100).to_integral_value())
    interleaved = [d for d in whole if d < sub[-1]]
    i = RD.index(whole[0]) if whole and whole[0] in RD else None
    print(f"{t}: sub-cent closes {sub[0]}..{sub[-1]} ({len(sub)}); whole-cent {whole[0]}..{whole[-1]} ({len(whole)}); "
          f"interleaved {len(interleaved)}; boundary-day return {R[t][i]:+.2%}" if i is not None else "")
wq = min(range(n), key=lambda i: R["QQQ"][i])
print(f"worst QQQ day on file {RD[wq]} {R['QQQ'][wq]:+.2%} -> book {W_QQQ * R['QQQ'][wq]:+.2%} = US${W_QQQ * R['QQQ'][wq] * LNW:,.0f}")
