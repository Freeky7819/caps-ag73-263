"""Pri 269 mora obstajati oddaljen rez z vsaj 103 točkami. Glej ZID.md."""
import sys
import json
from pathlib import Path
from itertools import groupby
from math import comb
sys.path.insert(0,str(Path(__file__).resolve().parent))
from meja import profiles,vh,check,grids,regime
from utezi import branches
from prisila import relaxed
from razmik import limits


def verify():
    regime(False,True)
    cert,tail=json.loads(Path(__file__).with_name('p103.json').read_text(encoding='ascii'))
    n=sum(cert[0][0])
    check(n==269)
    P=profiles(n,112)
    gap=limits()
    absent=set()
    for a,b,c in P:
        if b<103:continue
        miss=224-a-b+int(a==103)+int(b==103)
        check(c>27 and 0<=miss<=20 and (miss<=16 or gap[miss]<c))
        absent.add((a,b,c))
    cnt=0
    peak=None
    for p,lines in groupby(cert,lambda r:tuple(r[0])):
        check(p in P and p not in absent and p[0]>=103 and p[1]<=102)
        need={'hill','one'} if p[0]==103 else {'hill'}
        for _,mode,w in lines:
            need.remove(mode)
            kind='extra' if mode=='one' else 'del'
            count,best=grids(p,(mode,'any','any'),6,kind,w,absent,{},rule=relaxed)
            cnt+=count
            check(best is not None and best<0)
            peak=best if peak is None else max(peak,best)
        check(not need)
        absent.add(p)
    allowed=[p for p in P if p not in absent]
    for (F,T),w in zip(branches(n,allowed),tail,strict=True):
        target=[1093,n*(2187-n)//2,n*(2187-n*n),*T]
        check(len(target)==len(w) and all(type(v)==int for v in w))
        check(sum(v*r for v,r in zip(target,w))>0)
        for p,f in zip(allowed,F):
            check(sum(v*r for v,r in zip((1,*vh(p),*f),w))<0)
    print('Vej',len(cert),'matrik',cnt,'maksimum',peak,'preostane',len(allowed),'profilov')
    print('Ob P103 je a(7) <=',n-1)
    print('Pri',n,'je vsaj ena oddaljena 103-podkapa.')
    print('Pri',n+1,'je oddaljenih 103-podkap vsaj',-(-(n+1)//(n+1-103)))
    print('Če obstaja oddaljen 104-rez, je oddaljenih 103-podkap vsaj',comb(104,103))
    print('Sicer sta dva oddaljena 103-reza vzporedna ali pa so v vsaj treh smereh.')
    check(103-2*45>0)


if __name__=='__main__':verify()
