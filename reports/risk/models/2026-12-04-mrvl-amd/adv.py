import sys, csv
rows = list(csv.DictReader(open(sys.argv[1])))
for n in (20, 60):
    r = rows[-n:]
    adv_sh = sum(float(x['volume']) for x in r)/n
    adv_usd = sum(float(x['volume'])*float(x['close']) for x in r)/n
    print(n, r[0]['date'], '->', r[-1]['date'], f"ADV shares {adv_sh:,.0f}  ADV$ {adv_usd:,.0f}  5% ADV$ {0.05*adv_usd:,.0f}  1sh@451.14 share of ADV$ {451.14/adv_usd:.2e}")
lo = min(rows[-60:], key=lambda x: float(x['volume'])*float(x['close']))
print('min $vol day in 60:', lo['date'], f"{float(lo['volume'])*float(lo['close']):,.0f}")
