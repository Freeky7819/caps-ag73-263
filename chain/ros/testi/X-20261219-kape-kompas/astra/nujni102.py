"""Od 267 točk do oddaljene 102-podkape. Vhodi v NUJNI102.md."""
import sys
import json
from pathlib import Path
from math import comb
from itertools import permutations
from concurrent.futures import ProcessPoolExecutor
from functools import lru_cache

sys.path.insert(0,str(Path(__file__).resolve().parent))
import meja as m
from meja import check
from naboj import ones
from prehod import init
from zid import extend
from razmik import limits

@lru_cache(None)
def rule(d,x,y):
    # V 103 z eno izjemo zadošča unija profilov iz vseh 18 razredov.
    check(d==6)
    return [z for z in range(46) if x+y+z<103 or
            (x+y+z<=112 and m.fits6((x,y,z),'hill',False)) or
            (x+y+z==103 and m.sort((x,y,z)) in oznake103())]

@lru_cache(None)
def oznake103():
    return set(ones()[0])

def modes(t):
    if t[0]>=104:return ['hill']
    if t[0] in (102,103):return ['hill','near']
    return ['any']

def allowed(t,k,s):
    a,b,c=t
    if s=='any':return
    check(k=='hill' and a>=104)
    check((s=='p2' and 99<=b<=102) or (s=='p3a' and b==102) or
          (s=='lean' and t==(106,102,59)))
    d=224-a-b+int(s=='lean')
    check(0<=d<=21 and (27 if d<=16 else limits()[d])<c)

def mark(x,h,sp):
    y,z=x[(h+1)%3],x[(h+2)%3]
    return int(sp),x[h],max(y,z),min(y,z)

def vectors(a,k,kind,f):
    if kind=='core':
        check(k=='hill' and not f)
        return {}
    from lega import options
    check((kind=='hist' and k=='hill' and a in (107,108)) or
          (kind=='near' and k=='near' and a in (102,103)))
    H=options(a,k=='near')
    keys=sorted(set().union(*H))
    check(len(f)==len(keys))
    tab=dict(zip(keys,f))
    check(all(sum(h[q]*tab[q] for q in h)>=0 for h in H))
    return tab

def choices(x,d,kind,H,eq,ineq):
    if kind=='near':
        sp=min(x)<=23
        for i in range(3):
            label=mark(x,i,sp)
            if label in H:yield i,H[label]
        return
    for full in ((45,45,22),(40,36,36)):
        sp=22 in full
        for p in set(permutations(full)):
            rem=[u-v for u,v in zip(p,x)]
            if min(rem)<0:continue
            i=p.index(22 if sp else 40)
            if kind=='hist':
                yield i,H[mark(x,i,sp)]
                continue
            h=rem[i]
            pairs=sum(comb(r,2) for r in rem)
            triples=sum(comb(r,3) for r in rem)
            g=364*comb(h,2)-40*comb(d,2)
            v=[364*pairs-121*comb(d,2),364*triples-40*comb(d,3),
               364*h-121*d,9*(364*sp*pairs-20*comb(d,2))+g,
               9*(364*sp*comb(h,2)-2*comb(d,2))-g,
               3*(364*comb(h,3)-13*comb(d,3))-(d-2)*g]
            cost=sum(u*r for u,r in zip(eq,v,strict=True))
            cost+=ineq[0]*g+ineq[1]*(81*(d//2)-g)
            yield i,cost

def calculate(row,bad):
    t,k,s,kind,count,w,f=row
    t=tuple(t)
    a,b,c=t
    check(type(count)==int and count>0 and all(type(r)==int for r in w+f))
    allowed(t,k,s)
    mode=(k if k=='hill' else 'any','any','any')
    if kind in ('del','base'):
        check((kind=='del' and k=='hill' and a>=103) or (kind=='base' and k=='any'))
        check(s=='any' and not f)
        n,h=m.grids(t,mode,6,kind,w,bad,{},rule=rule)
        check(n==count and h<0)
        return n,n,h
    aff=kind.endswith('+')
    if aff:kind=kind[:-1]
    H=vectors(a,k,kind,f)
    base=9 if k=='hill' else 7
    z,w=w[:base],w[base:]
    eq=[]
    if kind=='core':
        eq,w=w[:6],w[6:]
    if k=='near':
        aff=any(r%3 for r in t)
        if aff:w=w[18:]+w[:18]
    ncost=8 if kind=='core' else 6
    check(sum(t)%3==0 and len(w)==ncost+18*aff and min(w)>=0)
    af=w[ncost:]+[0,0] if aff else []
    l,r,u,v,ey,ez=w[:6]
    d=112-a+int(k=='near')
    offset=-121*b*c*l+(121*b*c+243*c)*r-(56*b*c-243*d*c)*u+56*b*c*v
    offset+=ey*(2*b*b+54*b)+ez*(2*c*c+54*c)
    hits=[0]
    def extension(t,mode,rows):
        if k=='near':rows[0]=sorted({m.sort(p[1:]) for p in H},reverse=True)
        if s=='p2':rows[1]=[y for y in rows[1] if y[0]+y[1]<=87]
        if s=='p3a':rows[1]=[y for y in rows[1] if y[0]+y[1]<=86]
        if s=='lean':rows[1]=[y for y in rows[1] if y[1]<=41]
        rows,points,glob,c0=extend(af)(t,mode,rows)
        check(glob==0)
        byrow={}
        for x in rows[0]:
            sp=min(x)<=22+int(k=='near')
            mult=364*((l-r)+(27*sp-4)*(u-v))
            opts=list(choices(x,d,kind,H,eq,w[6:8]))
            check(opts and len(opts)<=3)
            byrow[x]=sp,mult,opts
        center=points or (lambda X:0)
        energyY={h:-364*ey*m.vh(h)[0] for y in rows[1] for h in permutations(y)}
        energyZ={h:-364*ez*m.vh(h)[0] for y in rows[2] for h in permutations(y)}
        def bonus(X):
            x,y,z=X
            sp,q,opts=byrow[x]
            hits[0]+=len(opts)
            val=center(X)
            if sp:val+=energyY[y]+energyZ[z]
            i,h=opts[0]
            best=h+q*(y[0]*z[-i]+y[1]*z[(-i-1)%3]+y[2]*z[(-i-2)%3])
            if len(opts)>1:
                for i,h in opts[1:]:
                    best=max(best,h+q*(y[0]*z[-i]+y[1]*z[(-i-1)%3]+y[2]*z[(-i-2)%3]))
            return val+best
        return rows,bonus,glob,c0+offset
    n,h=m.grids(t,mode,6,'base',z,bad,{},rule=rule,extension=extension)
    check(hits[0]==count and n>0 and h<0,(t,k,hits,count,h))
    return n,count,h

def job(args):
    return calculate(*args)

def verify(workers):
    data=json.loads(Path(__file__).with_suffix('.json').read_text('ascii'))
    N=267
    bad,C=init(N)
    bad.update(p for p in C if p[1]>=103)
    check(all(p[1]<103 or p in bad for p in m.profiles(N,112)))
    todo=[]
    for p in C:
        if p in bad:continue
        for k in modes(p):
            row=data.pop(0)
            check(tuple(row[0])==p and row[1]==k)
            todo.append((row,bad.copy()))
        bad.add(p)
    check(not data)
    with ProcessPoolExecutor(workers,initializer=m.regime,initargs=(False,True)) as pool:
        out=[]
        for (row,bad),r in zip(todo,pool.map(job,todo),strict=True):
            print(tuple(row[0]),*row[1:4],*r,flush=True)
            out.append(r)
    print('Vej',len(out),'matrik',sum(t[0] for t in out),'dvigov',sum(t[1] for t in out),'maksimum',max(t[2] for t in out))
    print('Vsaka 267-kapa ima oddaljeno 102-podkapo v hiperravnini.')
    print('Ob P103 in s≤41 za oddaljeno 102 je prva kritična smer (102,102,63) z dvema oddaljenima ali (102,101,64) s prvo oddaljeno.')
    print('Če velja P102, potem a(7) <=',N-1)
if __name__=='__main__':verify(int(sys.argv[1]) if len(sys.argv)>1 else 1)
