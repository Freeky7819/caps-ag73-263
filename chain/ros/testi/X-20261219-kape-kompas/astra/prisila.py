"""Razcep pri 268. Dodatne cene za smeri z oddaljenim 102-rezom."""
import sys
import json
from pathlib import Path
from math import comb
from functools import lru_cache
DIR=Path(__file__).resolve().parent
sys.path.insert(0,str(DIR))
from meja import profiles,critical,sort,check,vh,grids,regime
from sto_dve import rule
from razmik import limits
from utezi import branches

@lru_cache(None)
def relaxed(d,x,y):
    # Brez omejitve preseka pri velikosti 102.
    return sorted(set(rule(d,x,y))|{z for z in range(46) if x+y+z==102})

def unusual(x,y,z):
    a,b,c=sort((x,y,z))
    return c>23 and (a>41 or b>37)

def charge(a,b,c,d,e,f,g,h,i):
    l=a+b+c
    m=d+e+f
    r=g+h+i
    if l!=102 and m!=102 and r!=102:return False
    if (l>=102)+(m>=102)+(r>=102)>=2:return True
    if l==102:return unusual(a,b,c)
    if m==102:return unusual(d,e,f)
    return unusual(g,h,i)

def verify():
    regime(False,True)
    cert=json.loads((DIR/'prisila.json').read_text('ascii'))
    n=268
    P=profiles(n,112)
    C=set(critical(n,112,7,P))
    gaps=limits()
    bad=set()
    for p in P:
        a,b,c=p
        if b<103:continue
        miss=224-a-b+int(a<104)+int(b<104)
        check(c>27 and 0<=miss<=20 and (miss<=16 or gaps[miss]<c))
        bad.add(p)
    total=0
    peak=None
    taxes=[]
    for p,items in cert['grids']:
        p=tuple(p)
        check(p in C-bad and p[0]>=103 and p[1]<=102)
        check(len(items)==1+int(p[0]==103))
        for j,(price,w) in enumerate(items):
            if price is None:
                penalty=price=0
            else:
                check(type(price) is int and price>=0)
                taxes.append(price)
                w,penalty=w[:-1],w[-1]
                check(type(penalty) is int and penalty>=0)
            mode,kind=('one','extra') if j else ('hill','del')
            z,hi=grids(p,(mode,'any','any'),6,kind,w,bad,{},rule=relaxed,
                       charge=charge,penalty=penalty,limit=price)
            check(hi is not None and hi<0)
            total+=z
            peak=max(hi,peak) if peak is not None else hi
            print(p,mode,z,hi,flush=True)
        bad.add(p)
    remaining=[p for p in P if p not in bad]
    check(all(p[1]==102 for p in C-bad))
    it=iter(cert['dual'])
    counts=[]
    for F,T in branches(n,remaining):
        rows=[(1,*vh(p),*f) for p,f in zip(remaining,F)]
        rhs=(1093,n*(2187-n)//2,n*(2187-n*n),*T)
        w=next(it)
        check(len(w)==len(rhs) and all(type(y) is int for y in w))
        def dot(row):return sum(u*v for u,v in zip(row,w))
        check(all(dot(r)<=10**10*int(p in C) for p,r in zip(remaining,rows)))
        counts.append(-(-dot(rhs)//10**10))
    check(next(it,None) is None)
    lower=min(min(taxes)+1,min(counts))
    print("Matrik",total,"največja leva stran",peak)
    print("Kritični ostanek",sorted(C-bad),"spodnja meja ob izločitvah",min(counts))
    print("Če ni oddaljenega reza z vsaj 103 točkami, pri 268 vsaj",lower,
          "smeri vsebuje oddaljen 102-rez.")
    d99=min(comb(103,99),lower*comb(102,99))
    d102=min(comb(103,102),lower)
    for m in range(268,273):
        if m>268:
            d99=-((-m*d99)//(m-99))
            d102=-((-m*d102)//(m-102))
        print(m,"različnih oddaljenih 99-podkap vsaj",d99,"in 102-podkap vsaj",d102)

if __name__=='__main__':verify()
