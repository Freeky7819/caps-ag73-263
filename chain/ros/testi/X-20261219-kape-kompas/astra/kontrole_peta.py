"""Dodatne lokalne kontrole. Potrdila spreminjamo samo v pomnilniku."""
from itertools import product
from pathlib import Path
import sys
import json
from random import Random
sys.path.insert(0,str(Path(__file__).resolve().parent))
import prag102 as p
import nujni103 as q
import izbris17 as y
from meja import check


def reject(fn,*args):
    try:
        fn(*args)
    except ValueError:
        return
    raise AssertionError('sprememba je prestala kontrolo')


def main():
    data=p.read()
    p.order(data)
    for k in data:
        reject(p.order,{u:r for u,r in data.items() if u!=k})
    print('Zavrnjenih izpustov cen',len(data))
    # Neodvisno preštej vrednosti diagonalnih form po številu enic in dvojk.
    for d in (5,6,7):
        found=set()
        for a in range(d+1):
            for b in range(d+1-a):
                counts=[0,0,0]
                for x in product(range(3),repeat=d):
                    j=sum(v*v for v in x[:a])-sum(v*v for v in x[a:a+b])
                    counts[j%3]+=1
                pair=counts[1]//2,counts[2]//2
                if d==6 and pair==(81,81):check((a,b)==(1,1))
                found.add(pair)
        check(found==p.forms(d))
        print('Razsežnost',d,'parov',len(found))
    jobs=json.loads(q.PATH.read_bytes())
    for name in ('extra','del','lift'):
        row=next(r for r in jobs if r[2]==name and r[1]=='hill')
        row[5]=[0]*len(row[5])
        reject(q.local,row)
    r,=[r for r in jobs if len(r)==7]
    r[6]=[1]*len(r[6])
    reject(q.local,r)
    print('Zavrnjene ničelne cene vseh treh vrst in pozitivna cena histogramov.')
    # Prvi filter primerjamo z neposrednim brisanjem vseh 45 možnih točk.
    rng=Random(103)
    ys=[bytes.fromhex(r[0]) for r in json.loads(Path(__file__).with_name('izbris17.json').read_bytes())]
    ys.extend(bytes(rng.sample(range(243),17)) for _ in range(50))
    from face import dot,vec
    for u in range(1,243):
        if len(ys)>=213:break
        for j in range(3):
            block=[y.N[v] for v in y.P if dot(vec(u),vec(v))==j]
            if len(block)>=17:ys.append(bytes(block[:17]))
    tests=kept=0
    for Z in ys:
        result=dict(y.cases(Z))
        for v in y.P:
            holes=y.full
            for b in Z:
                holes&=~(y.shift[b]^(1<<y.A[v][b]))
            check(result.get(v)==(holes if holes.bit_count()>=20 else None))
            tests+=1
            kept+=holes.bit_count()>=20
    check(0<kept<tests)
    print('Pri izbrisu neposredno preverjenih možnosti',tests,'ohranjenih',kept)


if __name__=='__main__':main()
