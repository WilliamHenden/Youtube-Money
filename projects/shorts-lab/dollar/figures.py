"""The sums behind "one dollar a day" (free; rewrites series.json). Data: sp500-monthly.csv, from github.com/datasets/s-and-p-500 (Robert Shiller). The last price is the 31 December 2026 close."""
import csv,calendar,json,os
H=os.path.dirname(os.path.abspath(__file__))+"/"
R=[r for r in csv.DictReader(open(H+'sp500-monthly.csv')) if '1976-12'<=r['Date'][:7]]
rows=[];div=None
for r in R:
    div=float(r['Dividend']) if r['Dividend'] else 82.0
    rows.append((r['Date'][:7],float(r['SP500']),div,float(r['Consumer Price Index'])))
END=7265.61
def run(start='1977-01',last='2026-12',rein=True,fee=0,end=END):
    sh=0;cash=0;paid=0;out={};real=0;lastcpi=rows[-1][3]
    for m,p,dv,c in rows:
        if m<start or m>last: continue
        y,mo=map(int,m.split('-'));n=calendar.monthrange(y,mo)[1]
        g=sh*dv/12; 
        if rein: sh+=g/p
        else: cash+=g
        sh*=(1-fee)**(1/12); sh+=n/p; paid+=n; real+=n*lastcpi/c
        pe=end if m=='2026-12' else p
        out[m]=(paid,sh*pe+cash)
    return out,real,cash
o,real,_=run(); print('50y paid',o['2026-12'],'paid in todays money',round(real))
for y in range(1977,2027):
    if y in(1977,1981,1986,1987,1991,1996,1999,2002,2006,2007,2008,2009,2011,2012,2013,2016,2019,2020,2021,2022,2023,2024,2025,2026): print(y,[round(x) for x in o['%d-12'%y]])
n,_,c=run(rein=False); print('divs not reinvested',n['2026-12'],'of which cash',round(c))
print('no divs at all',n['2026-12'][1]-c)
f,_,_=run(fee=.002); print('fee .2%',f['2026-12'])
for s in(100000,250000,450000,500000): print(s,next(m for m in o if o[m][1]>=s))
# check against published yearly total returns (Dec avg to Dec avg differs a little)
import math
def tr(a,b):
    sh=1;p0=None
    for m,p,dv,cc in rows:
        if m==a:p0=p
        elif p0 and m<=b: sh*=1+dv/12/p
        if m==b:return sh*p/p0
print('annualised 1976-12..2019-12',tr('1976-12','2019-12')**(1/43)-1,' ..2025-12',tr('1976-12','2025-12')**(1/49)-1)
pk={m:o[m][1] for m in o if '2007-06'<=m<='2010-12'};print(max(pk.items(),key=lambda x:x[1]),min(pk.items(),key=lambda x:x[1]))
pk={m:o[m][1] for m in o if '2000-01'<=m<='2003-12'};print(max(pk.items(),key=lambda x:x[1]),min(pk.items(),key=lambda x:x[1]))
pk={m:round(o[m][1]) for m in o if '1987-06'<=m<='1988-03'};print(pk)
json.dump({m:[round(v[0]),round(v[1])] for m,v in o.items()},open(H+'series.json','w'))
