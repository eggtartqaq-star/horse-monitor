# Webull 2-year weekly betas (erratum 2026-12-13: the 2-year weekly window governs), raw and Blume-adjusted
# (0.67 x raw + 0.33). Inputs: webull/*_bars.json, read-only pull of 2026-12-16 (520 daily bars, latest 2026-12-15).
import json, os, statistics as st, datetime as dt
D = os.path.join(os.path.dirname(os.path.abspath(__file__)), "webull")
def bars(sym):
    b = json.load(open(os.path.join(D, f"{sym}_bars.json")))["result"][0]["result"]
    return sorted((x["time"][:10], float(x["close"])) for x in b)
def weekly(b):  # last close of each ISO week
    w = {}
    for d, c in b:
        y, k, _ = dt.date.fromisoformat(d).isocalendar(); w[(y, k)] = (d, c)
    return [w[k] for k in sorted(w)]
def rets(w): return {w[i][0]: w[i][1] / w[i-1][1] - 1 for i in range(1, len(w))}
spy = bars("SPY"); print("SPY bars", len(spy), spy[0][0], "->", spy[-1][0])
m = rets(weekly(spy))
out = {}
for s in ["GOOGL", "NVDA", "QQQ"]:
    b = bars(s); r = rets(weekly(b)); ks = sorted(set(r) & set(m))
    x = [m[k] for k in ks]; y = [r[k] for k in ks]
    mx, my = st.mean(x), st.mean(y)
    cov = sum((a-mx)*(c-my) for a, c in zip(x, y)) / (len(x)-1)
    beta = cov / st.variance(x)
    out[s] = dict(first=b[0][0], last=b[-1][0], last_close=b[-1][1], weeks=len(ks), beta_raw=round(beta, 3),
                  beta_blume=round(0.67*beta + 0.33, 3), corr=round(st.correlation(x, y), 3),
                  ann_vol_weekly=round(st.stdev(y) * 52**0.5, 3))
    print(s, out[s])
json.dump(out, open(os.path.join(os.path.dirname(D), "betas.json"), "w"), indent=1)
