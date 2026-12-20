"""Dodatne lokalne kontrole. Niso nadomestilo za izčrpna preverjanja."""
import sys
from pathlib import Path
import json
from itertools import product, permutations, combinations

DIR=Path(__file__).resolve().parent
sys.path.insert(0,str(DIR))
from geometry import check

def reject(f):
    try:
        f()
    except ValueError:
        return
    raise RuntimeError('pokvarjen vhod je bil sprejet')

def negative():
    import meja as m
    m.regime(False,True)
    cert=json.loads((DIR/'ponovitev.json').read_text('ascii'))
    jobs=m.jobs(cert,273)
    reject(lambda:m.jobs(cert[:-1],273))
    reject(lambda:m.jobs(cert+[cert[0]],273))
    t,prev,chunk=next(j for j in jobs if any(k=='base' and isinstance(w,list)
                                              and any(w) for u,k,w in j[-1]))
    mode,kind,w=next(row for row in chunk if row[1]=='base' and isinstance(row[2],list)
                     and any(row[2]))
    check(m.solve((t,prev,[(mode,kind,w)]))[0][3]>0)
    reject(lambda:m.solve((t,prev,[(mode,kind,[0]*len(w))])))
    print("Zavrnjeni okrnjeni in podvojeni seznam ter ničelne uteži za",t)

def shear():
    import prag43 as p
    count=0
    for t in ((43,35,27),(43,34,28),(44,31,30),(44,33,28)):
        for i,j,k in product(range(3),repeat=3):
            X=[(n//3+v,n//3-1,n-2*(n//3)+1-v) for n,v in zip(t,(i,j,k))]
            d,I,C,Q,L=p.fixed(t,X)
            for a,b,c in product((1,2),range(3),range(3)):
                Y=[[row[a*(l-b-c*r)%3] for l in range(3)] for r,row in enumerate(X)]
                z,*rest=p.fixed(t,Y)
                check(z==a*d%3 and rest==[I,C,Q,L])
                count+=1
    print('Primerjave po afinih spremembah stolpcev',count)


def continuation():
    shear()
    from unittest.mock import patch
    import zid,prag43,spomin,naboj
    read=zid.read
    data=read('k270')
    data[1][0]=[0]*6
    with patch.object(zid,'read',lambda s:data if s=='k270' else read(s)):
        reject(lambda:zid.verify(1))
    with patch.object(zid,'read',lambda s:read(s)[1:] if s=='dvig' else read(s)):
        try:
            list(zid.lift())
        except KeyError as e:
            check(e.args[0]==((45,39,20),'full',''))
        else:
            raise RuntimeError('manjkajoča notranja cena ni bila odkrita')
    t,k,w=next(a for a in read('prag43') if a[0]==[44,31,30])
    reject(lambda:prag43.branches(tuple(t),k,w[:-1]))
    reject(lambda:spomin.close((1<<18)-1,[0]*243,list(range(41)),[],18))
    check(naboj.charge(37,40,26,36,40,36,30,22,2))
    print("Zavrnjeni ničelna končna cena, manjkajoč dvig, okrnjena veja in list brez starša.")
    print("Matrika iz NADALJEVANJE.md s profilom (112,103,54) je označena.")

def fourier():
    import pairs as p
    from geometry import ADD,NEG,P
    ns=list(map(int,(DIR/'oblike.txt').read_text('ascii').split()))
    cs=p.cases()
    for i in range(32):
        n=ns[i*(len(ns)-1)//31]
        a,b=p.setup(n)
        c=cs[i*(len(cs)-1)//31]
        Y={a[j] for j in c}
        Y.update(NEG[v] for v in tuple(Y))
        direct=[0]*729
        for x,y in product(p.A,Y):
            direct[ADD[x][y]]+=1
        h=sum(4*p.POS[a[j]]+(p.PERP[b[j]]+(1<<p.WIDTH) if b[j] in p.M else 0)
              for j in c)
        k=h>>p.WIDTH
        w=p.BASE+(h&((1<<p.WIDTH)-1))-k*p.U
        check(direct[0]==2*k)
        check(all((w>>(7*j))&127==direct[v]==direct[NEG[v]] for j,v in enumerate(P)))
        for d in (10,11):
            check(set(p.unpack(p.low(w,d)))=={v for v in P if direct[v]<=d})
    print("Vseh 729 večkratnosti se na 32 kontrolnih legah ujema z neposrednim štetjem.")

def small_graphs():
    from pairs import possible
    from stars import split
    # Male umetne množice v F₃². Vsako možnost izbrisov preverimo neposredno.
    from stars import A
    checks=0
    for X in [(0,1,3,4),(1,3,5,7)]:
        for Y in combinations(range(9),4):
            rows=[[] for _ in range(9)]
            for i,x in enumerate(X):
                for j,y in enumerate(Y):
                    rows[A[x][y]].append((1<<i)|(16<<j))
            for e in range(4):
                best=max(sum(all(mask&edge for edge in row) for row in rows)
                         for mask in range(256) if mask.bit_count()<=e)
                check(possible(rows,e,best))
                # Premik števila brezplačnih lukenj do cilja v split.
                gain=max(sum(all(mask&edge for edge in row) for row in rows)-mask.bit_count()
                         for mask in range(256) if mask.bit_count()<=e)
                check(split([r for r in rows if r and len(r)<=e],
                            14-gain+sum(not r for r in rows),e))
                checks+=1
    print("Mali grafi brez lažnih izključitev",checks)

def coverings():
    from presek import cover
    E=[(1<<i)|(1<<j) for i,j in combinations(range(6),2)]
    sets=sorted(range(64),key=int.bit_count)
    for mask in range(1<<len(E)):
        edges=[e for i,e in enumerate(E) if mask>>i&1]
        cut=next(v.bit_count() for v in sets if all(v&e for e in edges))
        check(cover(edges,cut) and not cover(edges,cut-1))
    print("Pokritja vseh",1<<len(E),"grafov na šestih ogliščih se ujemajo.")

if __name__=='__main__':
    negative()
    continuation()
    fourier()
    small_graphs()
    coverings()
