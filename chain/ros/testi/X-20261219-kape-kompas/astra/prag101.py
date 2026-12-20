"""Pri 265 točkah je v neki kritični smeri vsaj 102. Glej PRAG101.md."""
import sys
import json
from pathlib import Path
from collections import Counter
from concurrent.futures import ProcessPoolExecutor
from itertools import product
from functools import lru_cache

HOME=Path(__file__).resolve().parent
sys.path.insert(0,str(HOME))
import prva266 as v
from meja import check
import dvojnispoj as ds
from views import others,mask,rows_allowed,sorted3
from dopolni import layouts
from lega import P,DOT,A,labels,facts

m=v.m
T=(101,101,63)
U=(101,100,64)
Y=ds.Y
R=(41,41,19)
C=m.critical(265,112,7,m.profiles(265,112))

def labels101(f):
    source=[(s,y) for row in (HOME/'razredi.txt').read_text('ascii').splitlines()
            for n,y,j,*s in [tuple(map(int,row.split()))] if n==102]
    check(len(source)==853 and len(P)==364)
    # Beseda ima bajt za vsako smer. Po 12 izbrisih štejemo d0 in d1
    # z odšteto zunanjo točko. Vsakemu števcu prištejemo ena.
    code={}
    for sp,c,r in ((0,40,36),(1,22,45)):
        for i,j in product(range(-1,13),repeat=2):
            k=11-i-j
            if min(i,j,k)<-1 or sum(max(0,z) for z in (i,j,k))>12:continue
            val=16*(i+1)+(j+1)
            key=sp,c-i,r-min(j,k),r-max(j,k)
            if max(key)>45:continue
            code[sp,val]=key
    keys=sorted(set(code.values()))
    costs=[{i:1<<(9*keys.index(q)) for (t,i),q in code.items() if t==s} for s in (0,1)]
    # Najprej navadne smeri, potem posebne, vsaka s svojo tabelo.
    us=sorted(zip(P,facts()),key=lambda row:row[1][0]==22)
    check(sum(v[0]==40 for _,v in us)==308)
    def word(x):
        return int.from_bytes(bytes((16,1,0)[DOT[u][x]] for u,_ in us),'little')
    words={x:word(x) for x in A}
    shift=int.from_bytes(bytes([17])*364,'little')
    a,b=(d.__getitem__ for d in costs)
    H=set()
    count=0
    for s,y in source:
        check(len(set(s))==len(s)==11 and set(s)<=set(A) and y not in A)
        w=shift-word(y)+sum(map(words.__getitem__,s))
        for x in set(A)-set(s):
            t=(w+words[x]).to_bytes(364,'little')
            h=sum(map(a,t[:308]))+sum(map(b,t[308:]))
            if count%1000==0:
                u=Counter(labels(s+[x],y))
                check(h==sum(u[k]<<(9*i) for i,k in enumerate(keys)))
            H.add(h)
            count+=1
    ids=sorted({i for h in H for i in range(len(keys)) if h>>(9*i)&511})
    check((count,len(H),len(ids))==(86153,36253,71))
    check(len(f)==len(ids))
    for h in H:
        check(sum((h>>(9*i)&511)*u for i,u in zip(ids,f))>=0)
    print('101 z izjemo, izbrisov, histogramov, oznak',count,len(H),len(ids),flush=True)
    return dict(zip((keys[i] for i in ids),f,strict=True))

def inner(w,values):
    # Pri tretjem sloju 19 zadošča celo sprostitev pri 43..45 na fits5.
    prices=dict(zip(Y,values,strict=True))
    H=ds.panel(41,'',-1)
    keys=sorted(set().union(*H))
    n=0
    peak=None
    for X in layouts(R,'',set(Y)):
        if not mask(X,''):continue
        L=others(X)
        if any(sum(q) in (41,42) and sorted3(q) not in rows_allowed(sum(q)) for g in L for q in g):continue
        q=tuple(sorted3(map(sum,g)) for g in L)
        E,B=ds.make(R,'',X,q)
        if not n:
            pos=len(E)+len(B)
            coeff=w[:pos]
            ds.weighted(coeff,E,B)
            tags=[]
            for j in (0,1):
                f=dict(zip(keys,w[pos:pos+len(keys)],strict=True))
                check(all(sum(h[k]*f[k] for k in h)>=0 for h in H))
                tags.append(f)
                pos+=len(keys)
            check(len(w)==pos)
        cost=ds.dot(E+B,coeff)+121*sum(f[sorted3(X[j])] for j,f in enumerate(tags))
        val=364*cost-prices[R]-121*sum(prices[p] for p in q)
        check(val<0,(X,val))
        peak=val if n==0 else max(peak,val)
        n+=1
    check(n>0)
    print('Notranja 101',R,n,peak,flush=True)
    return prices

def simple(t,k,w,bad,omit=False,prices=None):
    a,b,c=t
    both=t==T and k=='odd'
    check(len(w)==(31 if k=='near' else 28+int(both)))
    check(min(w[9 if k=='near' else 7:])>=0)
    def ext(t,mode,rows):
        if k=='near':
            rows[0]=sorted({m.sort(tuple(a[j]-int(j==i) for j in range(3)))
                            for a in v.one() for i in range(3)},reverse=True)
            L,H=w[7:9]
            ey,ez=w[29:]
            rows,points,g,k0=v.extend(w[9:29])(t,mode,rows)
            k0+=ey*(2*b*b+54*b)+ez*(2*c*c+54*c)
            def bonus(X):
                x,y,z=X
                sp=min(x)<=23
                val=points(X)+L*(364*sp-56)+H*(364*(22-min(x))*sp-(11*12-20))
                if sp:val-=364*(ey*m.vh(y)[0]+ez*m.vh(z)[0])
                return val
            return rows,bonus,g,k0
        check(k=='odd')
        rows[0]=[x for x in Y if not omit or x!=R]
        if both:rows[1]=Y.copy()
        rows,points,g,k0=v.extend(w[7:27])(t,mode,rows)
        def bonus(X):
            x,y,z=X
            val=points(X)+w[27]*(1-364*(max(x)>=42))
            if both:val+=w[28]*(1-364*(max(y)>=42))
            if prices:val+=prices[m.sort(x)]
            return val
        return rows,bonus,g,k0
    n,h=m.grids(t,('any',)*3,6,'base',w[:7],bad,{},rule=v.rule102,extension=ext)
    check(n>0 and h<0,(t,k,n,h))
    return n,n,n,h

def job(args):
    m.regime(False,True)
    t,k,entry=args
    bad={q for q in C if q>t}
    if k=='hill' or (t==T and k=='near'):
        w,f=(entry,[]) if k=='hill' else entry
        count=3147522 if k=='near' else 3177872 if t==T else 3278293
        kind='near' if k=='near' else 'core+'
        return [v.calculate((t,k,'any',kind,count,w,f,'none',count,True),bad,
                            npoints=265,labels101=labels101)]
    if t==U and k=='odd':
        w,wi,f,we=entry
        check(all(type(z)==int for z in w+wi+f+we))
        check(ds.generate()==ds.hist() and Counter(tuple(map(len,F)) for F in ds.faces(ds.DELTA))==m.DELTA)
        return [simple(t,k,w,bad,prices=inner(wi,f)),simple(t,k,we,bad,omit=True)]
    check(all(type(z)==int for z in entry))
    return [simple(t,k,entry,bad)]

def verify(workers):
    check([p for p in C if p[0]<=101]==[T,U])
    check(all(q in C for q in m.profiles(265,112) if q[1]>=103))
    data=json.loads(Path(__file__).with_suffix('.json').read_text('ascii'))
    jobs=[(t,k,w) for (t,k),w in zip(product((T,U),('hill','near','odd')),data,strict=True)]
    out=[]
    with ProcessPoolExecutor(workers) as pool:
        for (t,k,_),rows in zip(jobs,pool.map(job,jobs),strict=True):
            for r in rows:
                print(t,k,*r,flush=True)
                out.append(r)
    print('Matrik',sum(r[0] for r in out),'dvigov',sum(r[1] for r in out),'maksimum',max(r[-1] for r in out))
    print('Ob vhodih v PRAG101.md ima 265-kapa kritično smer s prvim slojem vsaj',1+max(T[0],U[0]))
if __name__=='__main__':verify(int(sys.argv[1]) if len(sys.argv)>1 else 1)
