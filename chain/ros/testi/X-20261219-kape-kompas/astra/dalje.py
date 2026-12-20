"""Skupni pregled za do 22 izbrisov. Členi za strošek treh izbrisov so v strosek.py."""
import sys
from pathlib import Path
from concurrent.futures import ProcessPoolExecutor
from collections import Counter
DIR=Path(__file__).resolve().parent
sys.path.insert(0,str(DIR))
from pairs import (cases,setup,POS,PERP,M,WIDTH,BASE,U,low,unpack,
                   direct_pairs,NEG,edge_masks,possible)
from geometry import check
from forms import certify
from razsiritev import triple,expensive
from strosek import need
from dva import costs
from functools import lru_cache

@lru_cache(None)
def cut():
    return [min(18,need(i,i,28)) for i in range(29)]

def special(rows,e,t):
    # Zasebni robovi na podseznamu kratkih vrstic.
    small=[r for r in rows if len(r)<=6]
    large=[r for r in rows if len(r)>6]
    deg=Counter(v for r in small for edge in r for v in (edge&-edge,edge^(edge&-edge)))
    private=sum(x for x,d in deg.items() if d==1)
    check(all(any(not edge&~private for edge in r) for r in small))
    rest=[tuple(edge for edge in r if not edge&private) for r in small]
    # Če izgine največ h dolgih, je vsaj t-h kratkih, torej je za
    # podgraf brez zasebnih krajišč na voljo največ e-(t-h) izbrisov.
    h={14:2,16:2,21:6,22:7}[e]
    check(not possible(large,e,h+1))
    return possible(rest,e-t+h,t-h)

def part(ns):
    cs=cases()
    counts=Counter()
    bad=[]
    table=cut()
    for n in ns:
        a,b=setup(n)
        vals=[4*POS[x]+(PERP[y]+(1<<WIDTH) if y in M else 0)
              for x,y in zip(a,b)]
        for idx,c in enumerate(cs):
            h=sum(map(vals.__getitem__,c))
            k=h>>WIDTH
            m=BASE+(h&((1<<WIDTH)-1))-k*U
            if k==56:
                # Pri identičnih kapah ima vsaka od 112 poceni vsot
                # en lasten rob. Preostale imajo vsaj 20 predstavitev.
                check(set(a[i] for i in c)==M)
                check(low(m,19)==low(m,1) and not low(m,0))
                check(low(m,1).bit_count()==56)
                counts['enaki']+=1
                continue
            w=low(m,11)
            count=2*w.bit_count()+int(2*k<=11)
            u=min(28,2*low(m,8).bit_count()+int(2*k<=8))
            target=table[u]
            if target<18:
                v=min(28,2*low(m,6).bit_count()+int(2*k<=6))
                r=min(28,2*low(m,9).bit_count()+int(2*k<=9))
                target=min(18,need(v,u,r))
            if count<min(16,target):
                counts['malo']+=1
                continue
            ys=list(unpack(w))
            if target>=18 and direct_pairs(a,c,ys):
                counts['pari']+=1
                continue
            ys+=[NEG[i] for i in ys]
            if 2*k<=11:
                ys.append(0)
            rows=[r for v,r in edge_masks(a,c,ys)]
            split=n==10446004296 and k in (36,40) and len(rows)>=140
            counts['posebni' if split else 'robovi']+=1
            test=special if split else possible
            tests=[(14,16),(16,target),(21,23)]
            if count>=24:
                r=2*low(m,9).bit_count()+int(2*k<=9)
                if r>=8:
                    s=2*low(m,8).bit_count()+int(2*k<=8)
                    z=2*low(m,7).bit_count()+int(2*k<=7)
                    if 360*r+240*s+400*z>=7500:tests.append((22,24))
            for e,t in tests:
                if test(rows,e,t):
                    bad.append((n,idx,e,t))
    return counts,bad

def verify(workers):
    costs()
    ns=list(map(int,(DIR/'oblike.txt').read_text('ascii').split()))
    h=triple()
    check(h==5)
    mass=certify(ns)
    print("Pokritih form",mass,flush=True)
    # Zahtevnejše kvadrike najprej, vsaka še vedno natanko enkrat.
    ns.reverse()
    ns.sort(key=lambda x:x!=10446004296)
    batches=[[n] for n in ns[:1]]+[ns[j:j+32] for j in range(1,len(ns),32)]
    stats=Counter()
    errors=Counter()
    with ProcessPoolExecutor(workers) as pool:
        from concurrent.futures import as_completed
        futures={pool.submit(part,b):b[0] for b in batches}
        for i,job in enumerate(as_completed(futures)):
            dist,bad=job.result()
            if futures[job]==10446004296:print("Skupna kvadrika",dist,flush=True)
            for n,j,e,t in bad:
                if errors[e]<12:print("Odprto",n,j,e,t,flush=True)
                errors[e]+=1
            stats+=dist
            if i%50==49:print("Pregledanih",sum(stats.values()),flush=True)
    check(sum(stats.values())==len(ns)*len(cases()))
    print("Vseh parov",sum(stats.values()),stats)
    print("Odprte veje",errors)
    check(not errors)
    for e in range(11,22):
        if e in (15,16):
            gap=11+e
        else:
            extra=max(expensive(e,a,h) for a in range((e+1)//2,e+1))
            gap=(15 if e<=14 else 22)+extra
        print("Izbrisi",e,"največ",gap,"manjkajočih vsot, velikost kape največ",224-e+gap)
        check(224-e+gap<(236 if e<=16 else 268))

    print("Po 11+11 ali 12+10 izbrisih manjka največ",40+23,"vsot.")

if __name__=='__main__':verify(int(sys.argv[1]) if len(sys.argv)>1 else 1)
