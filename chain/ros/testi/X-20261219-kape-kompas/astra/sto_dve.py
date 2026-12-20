"""Če obstaja 268-kapa, ima oddaljen rez z vsaj 102 točkama. Predhodni testi v preveri.py."""
from pathlib import Path
from functools import lru_cache
import sys
import json
from math import comb
DIR=Path(__file__).resolve().parent
sys.path.insert(0,str(DIR))
from meja import check,profiles,critical,sort,grids,regime,fits6

@lru_cache(None)
def rule(d,x,y):
    check(d==6)
    out=[]
    for z in range(46):
        n=x+y+z
        if n>112:continue
        a,b,c=sort((x,y,z))
        if n>=104 and not fits6((a,b,c),'hill',False):continue
        if 102<=n<=103 and not (c<=23 or (a<=41 and b<=37)):continue
        out.append(z)
    return out

def verify():
    regime(False,True)
    cert=json.loads((DIR/'p102.json').read_text('ascii'))
    n=sum(cert[0][0])
    check(n==268)
    P=profiles(n,112)
    # Dva reza z vsaj 102 točkama lahko skrčimo na dve 101-podkapi
    # Hillovih kap. Pri c>=64 zadošča meja za 11+11 izbrisov.
    # Sicer izberemo večja ostanka, da uporabimo manj izbrisov.
    from razmik import limits
    gaps=limits()
    def excluded(p):
        a,b,c=p
        if b<102:return False
        if c>=64:return True
        e=224-a-b+int(a<104)+int(b<104)
        check(e>=0 and c>27)
        return e<=16 or (e in gaps and gaps[e]<c)
    bad={p for p in P if excluded(p)}
    C=set(critical(n,112,7,P))
    left=C-bad
    print("Kritični profili",len(C),"izločeni s pari",len(C&bad),"preostali",len(left),flush=True)
    total=0
    peak=None
    for p,w,one in cert:
        p=tuple(p)
        check(p in left and p[0]>=103 and p[1]<102)
        left.remove(p)
        check((p[0]==103)==bool(one))
        for mode,kind,vector in [('hill','del',w)]+([('one','extra',one)] if one else []):
            z,hi=grids(p,(mode,'any','any'),6,kind,vector,bad,{},rule=rule)
            check(hi is not None and hi<0)
            total+=z
            peak=max(hi,peak) if peak is not None else hi
            print(p,mode,z,hi,flush=True)
        bad.add(p)
    check(not left)
    print("Matrik",total,"največja leva stran",peak)
    print("Pri",n,"je potreben rez velikosti vsaj 102 s presekom do 83 z vsako 112-kapo.")
    for m in range(n,273):
        print(m,"različnih oddaljenih 99-podkap vsaj",(m-n+1)*comb(102,99))
    print("Če ima vsaka 102-kapa v šestih razsežnostih presek vsaj 84 s kako 112-kapo,")
    print("potem pogojno a(7) <=",n-1)

if __name__=='__main__':verify()
