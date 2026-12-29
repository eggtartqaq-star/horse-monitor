# -*- coding: utf-8 -*-
"""
Tom's independent version of the industry-momentum test (IM-11: one run, two coders).

Written only from reports/quant/2026-12-29-industry-momentum-prereg.md. Amendments IM-1 to IM-12
and the CEO decision override sections 1 to 4 of that file where they differ.

usage: python3 tom_check.py --data raw_monthly.csv --out result.json

Input : one CSV, columns symbol,month,open,high,low,close,volume; month as YYYY-MM.
Output: one JSON file, full precision. Returns are fractions (0.05 = 5% a year).
        worst_drop is negative or zero (-0.35 = a 35% drop).

Research only. No broker connection, no network, no order. It refuses to run if an order-placing
or network call appears in its own source.

NOT done here: the data checks that must come before the run (IM-1 XLF payout, IM-2 moves above
15% and the 2025 splits, IM-3 dividend check). This file only computes.
"""
import argparse
import hashlib
import json
import math
import pathlib
import re
import sys

import numpy as np
import pandas as pd

FORBIDDEN = ("place_order", "modify_order", "replace_order", "cancel_order", "unlock_trade", "send_message",
             "send_text", "load_token", "sendMessage", "api.telegram.org", "requests.", "urlopen", "urllib",
             "http.client", "import socket", "subprocess", "os.system", "webull", "futu", "append_signals",
             "append_run")

FUNDS = ["XLB", "XLE", "XLF", "XLI", "XLK", "XLP", "XLU", "XLV", "XLY"]     # already alphabetical
SYMBOLS = FUNDS + ["SPY", "QQQ", "BIL"]
LAST_MONTH = "2026-11"
FIRST_HALF_END = "2013-06"
RATE = 0.00108            # IM-6: 10.8 bp a side
RATE_P5 = 0.0020          # P5: 20 bp a side
INVESTED = 0.90
LOOKBACKS = {"3m": (0, 3), "6m": (0, 6), "9m": (0, 9), "12m": (0, 12), "12-1m": (1, 12)}
HOLDS = (1, 2, 3, 4)
WARMUP = 12               # month 12 gives the first signal; the first trade is the next open
GATE_MONTHS = 10
BIL_GAP = 0.0015          # 0.15 percentage points


def self_audit() -> None:
    src = pathlib.Path(__file__).read_text(encoding="utf-8")
    head, rest = src.split("FORBIDDEN = (", 1)
    body = head + rest.split(")", 1)[1]                 # the whole file except the list itself
    hits = [w for w in FORBIDDEN if re.search(re.escape(w), body)]
    if hits:
        print(f"SELF-AUDIT FAILED: forbidden calls in this file {hits}. Refusing to run.")
        sys.exit(2)


def stop(msg: str) -> None:
    print(f"STOPPED: {msg}")
    sys.exit(1)


# ---------------------------------------------------------------- data

def month_no(m: str) -> int:
    return int(m[:4]) * 12 + int(m[5:7]) - 1


def month_name(n: int) -> str:
    return f"{n // 12:04d}-{n % 12 + 1:02d}"


def load(path: str, last: str = LAST_MONTH) -> dict:
    """Return {symbol: {"start": month number, "open": array, "close": array}}, all ending at `last`."""
    df = pd.read_csv(path, dtype={"symbol": str, "month": str}, float_precision="round_trip")
    if not df["month"].str.fullmatch(r"\d{4}-(0[1-9]|1[0-2])").all():
        stop("a month is not in YYYY-MM form")
    df["n"] = df["month"].map(month_no)
    end = month_no(last)
    df = df[df["n"] <= end]
    out = {}
    for sym in SYMBOLS:
        d = df[df["symbol"] == sym].sort_values("n")
        if d.empty:
            stop(f"{sym} has no rows")
        n = d["n"].to_numpy()
        if len(set(n)) != len(n):
            stop(f"{sym} has a month twice")
        gaps = sorted(set(range(n[0], end + 1)) - set(n))
        if gaps:
            stop(f"{sym} is missing {[month_name(g) for g in gaps]}")
        o, c = d["open"].to_numpy(float), d["close"].to_numpy(float)
        if not (np.isfinite(o).all() and np.isfinite(c).all() and (o > 0).all() and (c > 0).all()):
            stop(f"{sym} has an empty, zero or negative open or close")
        out[sym] = {"start": int(n[0]), "open": o, "close": c}
    return out


def bil_returns(bil: dict) -> tuple:
    """IM-4. {month number: return} after repair, and the repaired months. No return for the first bar."""
    raw = bil["close"][1:] / bil["close"][:-1] - 1.0
    fixed, repaired = {}, []
    for i, r in enumerate(raw):
        med = float(np.median(raw[max(0, i - 3): i + 4]))      # window uses unrepaired returns only
        m = bil["start"] + 1 + i
        if med - r > BIL_GAP:
            fixed[m] = med
            repaired.append(month_name(m))
        else:
            fixed[m] = float(r)
    return fixed, repaired


# ---------------------------------------------------------------- signals (closes up to t only)

class Market:
    """Prices lined up so that index 0 is month 0 (IM-5)."""

    def __init__(self, data: dict):
        used = FUNDS + ["SPY"]
        self.m0 = max(data[s]["start"] for s in used)
        cut = {s: self.m0 - data[s]["start"] for s in used}
        self.close = {s: data[s]["close"][cut[s]:] for s in used}
        self.open = {s: data[s]["open"][cut[s]:] for s in used}
        self.n = len(self.close["SPY"])

    def top(self, t: int, look: str, k: int) -> list:
        """The k best funds at month-end t. Ties go to the earlier name in the alphabet."""
        near, far = LOOKBACKS[look]
        score = {s: self.close[s][t - near] / self.close[s][t - far] - 1.0 for s in FUNDS}
        return sorted(FUNDS, key=lambda s: (-score[s], s))[:k]

    def gate_open(self, t: int) -> bool:
        last10 = self.close["SPY"][t - GATE_MONTHS + 1: t + 1]
        return not self.close["SPY"][t] < math.fsum(last10) / GATE_MONTHS


def momentum(look: str, k: int, gated: bool = False):
    def weights(mk: Market, t: int) -> dict:
        if gated and not mk.gate_open(t):
            return {}
        return {s: INVESTED / k for s in mk.top(t, look, k)}
    return weights


def all_nine(gated: bool = False):
    def weights(mk: Market, t: int) -> dict:
        if gated and not mk.gate_open(t):
            return {}
        return {s: INVESTED / len(FUNDS) for s in FUNDS}
    return weights


def spy_only(mk: Market, t: int) -> dict:
    return {"SPY": INVESTED}


PORTFOLIOS = {
    "M1": momentum("12-1m", 3),
    "M2": momentum("12-1m", 3, gated=True),
    "C": all_nine(),
    "Cgate": all_nine(gated=True),
    "SPY90": spy_only,
}


# ---------------------------------------------------------------- simulation

def simulate(mk: Market, weights, cash_ret: dict, rate: float) -> np.ndarray:
    """Month-end values. Element 0 is the 1.0 start; element j is the close of the j-th traded month."""
    units, cash, path = {}, 1.0, [1.0]
    for t in range(WARMUP, mk.n - 1):
        target_w = weights(mk, t)                                     # signal at the close of t
        now = t + 1                                                   # trade at the next open
        old = {s: u * mk.open[s][now] for s, u in units.items()}
        v = math.fsum(old.values()) + cash
        target = {s: w * v for s, w in target_w.items()}
        traded = math.fsum(abs(target.get(s, 0.0) - old.get(s, 0.0)) for s in sorted(set(old) | set(target)))
        cash = v - math.fsum(target.values()) - rate * traded         # the fee comes out of cash
        units = {s: x / mk.open[s][now] for s, x in target.items()}
        cash *= 1.0 + cash_ret.get(mk.m0 + now, 0.0)                  # 0% up to and including BIL's first bar
        path.append(math.fsum(u * mk.close[s][now] for s, u in units.items()) + cash)
    return np.array(path)


# ---------------------------------------------------------------- measures

def annual(start: float, end: float, months: int) -> float:
    return (end / start) ** (12.0 / months) - 1.0


def worst_drop(path: np.ndarray) -> float:
    return float((path / np.maximum.accumulate(path) - 1.0).min())    # the 1.0 start counts as a high


def inc_beta(a: float, b: float, x: float) -> float:
    """Regularised incomplete beta function, by continued fraction (Lentz)."""
    if x <= 0.0:
        return 0.0
    if x >= 1.0:
        return 1.0
    if x > (a + 1.0) / (a + b + 2.0):
        return 1.0 - inc_beta(b, a, 1.0 - x)
    front = math.exp(math.lgamma(a + b) - math.lgamma(a) - math.lgamma(b)
                     + a * math.log(x) + b * math.log1p(-x)) / a
    tiny = 1e-300
    c, d = 1.0, 1.0 - (a + b) * x / (a + 1.0)
    d = 1.0 / (d if abs(d) > tiny else tiny)
    f = d
    for m in range(1, 1000):
        for num in (m * (b - m) * x / ((a + 2 * m - 1) * (a + 2 * m)),
                    -(a + m) * (a + b + m) * x / ((a + 2 * m) * (a + 2 * m + 1))):
            d = 1.0 + num * d
            d = 1.0 / (d if abs(d) > tiny else tiny)
            c = 1.0 + num / c
            c = c if abs(c) > tiny else tiny
            f *= c * d
        if abs(c * d - 1.0) < 1e-15:
            return front * f
    raise ArithmeticError("incomplete beta did not converge")


def t_upper(t: float, df: int) -> float:
    """P(T > t) for Student's t with df degrees of freedom."""
    half = 0.5 * inc_beta(df / 2.0, 0.5, df / (df + t * t))
    return half if t >= 0 else 1.0 - half


def newey_west(x: np.ndarray) -> tuple:
    """IM-9. Mean x 12, t statistic, one-sided p."""
    n = len(x)
    mean = float(x.mean())
    e = x - mean
    lrv = float(e @ e) / n
    for lag, w in ((1, 0.75), (2, 0.50), (3, 0.25)):
        lrv += 2.0 * w * float(e[lag:] @ e[:-lag]) / n
    t = mean / math.sqrt(lrv / n)
    return mean * 12.0, t, t_upper(t, n - 1)


def holm(p1: float, p2: float) -> tuple:
    """Step-down for two tests at 5%: the larger p is tested only if the smaller one passes."""
    lo, hi = min(p1, p2), max(p1, p2)
    lo_ok = lo <= 0.025
    hi_ok = lo_ok and hi <= 0.05
    return (lo_ok, hi_ok) if p1 <= p2 else (hi_ok, lo_ok)


# ---------------------------------------------------------------- the test

def run(data: dict) -> dict:
    mk = Market(data)
    cash_ret, repaired = bil_returns(data["BIL"])
    first = mk.m0 + WARMUP + 1
    n = mk.n - 1 - WARMUP
    h1 = month_no(FIRST_HALF_END) - first + 1                         # months in the first half
    if h1 < 1 or n - h1 < 1:
        stop("the period does not cover both halves")

    paths = {k: simulate(mk, w, cash_ret, RATE) for k, w in PORTFOLIOS.items()}
    out = {"months": n, "first_trade": month_name(first)}
    for k, p in paths.items():
        assert len(p) == n + 1
        out[k] = {
            "cagr": annual(p[0], p[-1], n),
            "cagr_h1": annual(p[0], p[h1], h1),
            "cagr_h2": annual(p[h1], p[-1], n - h1),
            "worst_drop": worst_drop(p),
            "end_value": float(p[-1]),
        }

    ret = {k: p[1:] / p[:-1] - 1.0 for k, p in paths.items()}
    for k in ("M1", "M2"):
        out[k]["mean_excess_yr"], out[k]["nw_t"], out[k]["p"] = newey_west(ret[k] - ret["C"])

    out["variants"] = {}
    for k in HOLDS:
        for look in LOOKBACKS:
            p = simulate(mk, momentum(look, k), cash_ret, RATE)
            out["variants"][f"top{k} / {look}"] = annual(p[0], p[-1], n) - out["C"]["cagr"]

    c20 = {}
    for k in ("M1", "M2", "C", "Cgate"):
        p = simulate(mk, PORTFOLIOS[k], cash_ret, RATE_P5)
        c20[k] = annual(p[0], p[-1], n)
    out["cagr_20bp"] = c20

    # Marks. IM-7: M2 must pass P1 and P5 against C and against gated C. P3 is one shared count.
    rivals = {"M1": ("C",), "M2": ("C", "Cgate")}
    p2 = dict(zip(("M1", "M2"), holm(out["M1"]["p"], out["M2"]["p"])))
    p3 = sum(x > 0 for x in out["variants"].values()) >= 14
    out["marks"] = {}
    for k in ("M1", "M2"):
        me, spy = out[k], out["SPY90"]
        out["marks"][k] = {
            "P1": all(me[c] > out[r][c] for r in rivals[k] for c in ("cagr", "cagr_h1", "cagr_h2")),
            "P2": bool(p2[k] and me["mean_excess_yr"] > 0),
            "P3": bool(p3),
            "P4": bool(me["worst_drop"] >= out["C"]["worst_drop"] - 0.05),
            "P5": all(c20[k] > c20[r] for r in rivals[k]),
            "W1": bool(me["cagr"] > spy["cagr"] and me["worst_drop"] >= spy["worst_drop"]),
        }
    out["bil_repaired"] = repaired
    return out


def main() -> None:
    self_audit()
    ap = argparse.ArgumentParser()
    ap.add_argument("--data", required=True)
    ap.add_argument("--out", required=True)
    a = ap.parse_args()
    out = run(load(a.data))
    out["data_sha256"] = hashlib.sha256(pathlib.Path(a.data).read_bytes()).hexdigest()
    pathlib.Path(a.out).write_text(json.dumps(out, indent=2, allow_nan=False) + "\n", encoding="utf-8")
    print(f"done: {out['months']} months, first trade {out['first_trade']}, written to {a.out}")


if __name__ == "__main__":
    main()
