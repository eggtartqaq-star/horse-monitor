"""Compare momentum_test.py (results folder) with tom_check.py (JSON). Exits 1 if any figure differs by more than 1e-6."""
import json, sys
import pandas as pd
folder, tom = sys.argv[1], json.load(open(sys.argv[2]))
t = pd.read_csv(f"{folder}/table.csv", index_col=0)
v = json.load(open(f"{folder}/verdict.json"))
g = pd.read_csv(f"{folder}/variants.csv", index_col=0).iloc[:, 0]
worst, bad = 0.0, []
def chk(name, a, b):
    global worst
    d = abs(float(a) - float(b)); worst = max(worst, d)
    if d > 1e-6: bad.append((name, a, b))
for mine, his in (("M1", "M1"), ("M2", "M2"), ("C", "C"), ("C+gate", "Cgate"), ("SPY90", "SPY90")):
    for a, b, k in (("cagr", "cagr", 1), ("cagr_to_2013-06", "cagr_h1", 1), ("cagr_from_2013-07", "cagr_h2", 1),
                    ("worst_drop", "worst_drop", 1), ("end_of_$1000", "end_value", 1000)):
        chk(f"{mine} {a}", float(t.at[mine, a]) / k, tom[his][b])
for n in ("M1", "M2"):
    for a, b in (("mean_excess_yr", "mean_excess_yr"), ("t", "nw_t"), ("p", "p")):
        chk(f"{n} {a}", v["verdict"][n][a], tom[n][b])
    his = tom["marks"][n]
    for m in ("P1", "P2", "P3", "P4", "P5"):
        if bool(his[m]) != v["verdict"][n]["marks"][m]: bad.append((n, m, his[m]))
    if bool(his["W1"]) != v["verdict"][n]["W1"]: bad.append((n, "W1", his["W1"]))
    chk(f"{n} 20bp excess", v["verdict"][n]["excess_vs_C_at_20bp"], tom["cagr_20bp"][n] - tom["cagr_20bp"]["C"])
for k in g.index: chk(k, g[k], tom["variants"][k])
if v["info"]["months"] != tom["months"] or v["info"]["BIL_repaired"] != list(tom["bil_repaired"]): bad.append(("months or BIL",))
print("largest difference:", f"{worst:.1e}", "| variants compared:", len(g), "|", "MATCH" if not bad else bad)
sys.exit(bool(bad))
