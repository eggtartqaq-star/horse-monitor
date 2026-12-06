import sys, hashlib, csv
from datetime import date
for path in sys.argv[1:]:
    raw = open(path,'rb').read()
    print(path.split('/')[-1], 'sha256', hashlib.sha256(raw).hexdigest()[:16])
    rows = list(csv.DictReader(open(path)))
    d = [date.fromisoformat(r['date']) for r in rows]
    c = [float(r['close']) for r in rows]; o=[float(r['open']) for r in rows]
    print(' span', d[0], '->', d[-1], 'n', len(rows), 'last close', c[-1])
    r1 = [(c[i]/c[i-1]-1, d[i]) for i in range(1,len(c))]
    print(' worst 1d', min(r1))
    g = [(o[i]/c[i-1]-1, d[i]) for i in range(1,len(c))]
    print(' worst gap open', min(g))
    r5 = [(c[i]/c[i-5]-1, d[i-5], d[i]) for i in range(5,len(c))]
    print(' worst 5-session', min(r5))
    # weekly: last close of each ISO week
    wk = {}
    for di, ci in zip(d, c):
        wk[di.isocalendar()[:2]] = (di, ci)
    ws = sorted(wk.values())
    rw = [(ws[i][1]/ws[i-1][1]-1, ws[i-1][0], ws[i][0]) for i in range(1,len(ws))]
    rw.sort()
    print(' worst weekly close-to-close (3):', [(round(x[0]*100,2), str(x[1]), str(x[2])) for x in rw[:3]])
    print(' n weeks', len(ws), 'last week', ws[-1])
