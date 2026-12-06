# Vote arithmetic, 2026-12-06. Inputs: valuation 2026-12-04 + CEO correction; final 4 Dec closes (Webull via CEO).
# MoS score rule (fixed before computing): S = min(100, 50 * buy_below / price); 50 = requirement exactly met.
px = {"MRVL": 151.91, "AMD": 451.14}
central = {"MRVL": [61.0, 60.0], "AMD": [115.0]}
req = {"MRVL": [0.40], "AMD": [0.35, 0.30]}
bull = {"MRVL": 110.0, "AMD": 169.0}
for t in px:
    p = px[t]
    for c in central[t]:
        print(f"{t} central {c}: P/central {p/c:.2f}x  MoS {(c-p)/c*100:.1f}%")
    c = central[t][0]
    for r in req[t]:
        bb = c * (1 - r)
        print(f"{t} req {r:.0%}: buy-below {bb:.2f}  MoS score {min(100, 50*bb/p):.2f}")
    # carried buy-below for MRVL is $36 (rounded down)
    print(f"{t} bull {bull[t]} below price by {(p-bull[t])/p*100:.1f}%")
print("MRVL carried buy-below 36 -> score", round(50*36/151.91, 2))
print("AMD bull vs $400 stop:", round((400-169)/400*100, 1), "% below stop")
print("MRVL $70 trigger MoS vs 61 / 60:", round((61-70)/61*100, 1), round((60-70)/60*100, 1))
print("MRVL if deal terminates, 35% on 61 (fee paid) / 65 (no fee):", 61*0.65, 65*0.65)
