"""Prva kritična smer pri 266. Uporablja vhode iz ODBOJ.md."""
import sys
import json
from pathlib import Path
from itertools import permutations
from concurrent.futures import ProcessPoolExecutor
from functools import lru_cache

sys.path.insert(0,str(Path(__file__).resolve().parent))
import meja as m
from meja import check
from prehod import init
from zid import extend
from razmik import limits
from nujni102 import modes, rule, vectors, choices
from spoj102 import D, one
from odboj import good

@lru_cache(None)
def rule102(d,x,y):
    # Za vsoto 102 dovolimo oddaljene, vsebovane in tiste z izjemo.
    return [z for z in rule(d,x,y) if x+y+z!=102 or
            m.fits6((x,y,z),'hill',False) or m.sort((x,y,z)) in one() or m.sort((x,y,z)) in D]

@lru_cache(None)
def gaps():
    return limits()

def allowed(t,k,s):
    a,b,c=t
    if s=='any':return
    check((k=='hill' and a>=102) or (k=='near' and a==103))
    check((s=='p2' and 99<=b<=102) or (s in ('p3a','narrow') and b==102))
    d=224-a-b+int(k=='near')+int(s=='narrow')
    check(0<=d<=21 and (27 if d<=16 else gaps()[d])<c)
    if s=='p3a':
        check(all(sum(q[:2])<=86 for q in D))
        check(all(sum(q[:2])<=86 for q in one()))

def vf(a,k,kind,f):
    if a!=106 or kind!='hist':return vectors(a,k,kind,f)
    check(k=='hill')
    from legasest import tables
    H=tables()
    keys=sorted(set().union(*H))
    tab=dict(zip(keys,f,strict=True))
    check(all(sum(h[q]*tab[q] for q in h)>=0 for h in H))
    return tab

def calculate(row,bad,*,npoints=266,labels101=None,precut=None,echo=None,addon=None,gridtest=None,gridprice=None):
    t,k,s,kind,count,w,f,view,kept,tight=row
    check(type(tight)==bool and type(kept)==int and 0<kept<=count)
    filterline=precut or (rule102 if tight else rule)
    check(view=='none' or (view in ('central','side','mirror','axis2') and k=='hill') or
          (view=='echo' and echo is not None and npoints in (264,265) and k in ('hill','near')))
    t=tuple(t)
    a,b,c=t
    check(type(count)==int and count>0 and all(type(r)==int for r in w+f))
    allowed(t,k,s)
    mode=(k if k=='hill' else 'any','any','any')
    if kind in ('del','base','base+'):
        check(view=='none' and kept==count)
        check((kind=='del' and k=='hill' and a>=103) or (kind in ('base','base+') and k=='any'))
        check(s=='any' and not f)
        if kind=='base+':
            check(len(w)==27)
            n,h=m.grids(t,mode,6,'base',w[:7],bad,{},rule=filterline,extension=extend(w[7:]))
        else:n,h=m.grids(t,mode,6,kind,w,bad,{},rule=filterline)
        check(n==count and h<0)
        return n,n,n,h
    aff=kind.endswith('+')
    if aff:kind=kind[:-1]
    if a==101 and k=='near':
        check(kind=='near' and npoints in (264,265) and labels101 is not None)
        H=labels101(f)
    else:H=vf(a,k,kind,f)
    base=9 if k=='hill' else 7
    z,w=w[:base],w[base:]
    eq=[]
    if kind=='core':
        eq,w=w[:6],w[6:]
    if k=='near':
        aff=any(r%3 for r in t)
        if aff:w=w[20:]+w[:20]
    ncost=8 if kind=='core' else 6
    check(sum(t)==npoints and npoints in (264,265,266) and (not aff or any(n%3 for n in t)) and len(w)==ncost+20*aff and min(w)>=0)
    af=w[ncost:] if aff else []
    if npoints%3==0 and af:check(af[-2:]==[0,0])
    l,r,u,v,ey,ez=w[:6]
    d=112-a+int(k=='near')
    offset=-121*b*c*l+(121*b*c+243*c)*r-(56*b*c-243*d*c)*u+56*b*c*v
    offset+=ey*(2*b*b+54*b)+ez*(2*c*c+54*c)
    hits=[0,0]
    def extension(t,mode,rows):
        if k=='near':rows[0]=sorted({m.sort(p[1:]) for p in H},reverse=True)
        if s=='p2':rows[1]=[y for y in rows[1] if y[0]+y[1]<=87]
        if s=='p3a':rows[1]=[y for y in rows[1] if y[0]+y[1]<=86]
        if s=='narrow':rows[1]=D.copy()
        rows,points,glob,c0=extend(af)(t,mode,rows)
        byrow={}
        for x in rows[0]:
            sp=min(x)<=22+int(k=='near')
            mult=364*((l-r)+(27*sp-4)*(u-v))
            opts=list(choices(x,d,kind,H,eq,w[6:8]))
            check(opts and len(opts)<=3)
            if addon is not None:
                check(kind=='core' and k=='hill')
                opts=[(i,u+addon(x,i)) for i,u in opts]
            byrow[x]=sp,mult,opts
        center=points or (lambda X:0)
        energyY={h:-364*ey*m.vh(h)[0] for y in rows[1] for h in permutations(y)}
        energyZ={h:-364*ez*m.vh(h)[0] for y in rows[2] for h in permutations(y)}
        def bonus(X):
            x,y,z=X
            sp,q,opts=byrow[x]
            hits[0]+=len(opts)
            if gridtest is not None and not gridtest(X):return None
            if view=='echo':
                if sp and not echo(X,int(k=='near')):return None
            elif view!='none':
                opts=[(i,u) for i,u in opts if good(X,i,sp,view)]
                if not opts:return None
            hits[1]+=len(opts)
            val=center(X)
            if gridprice is not None:val+=gridprice(X)
            if sp:val+=energyY[y]+energyZ[z]
            i,h=opts[0]
            best=h+q*(y[0]*z[-i]+y[1]*z[(-i-1)%3]+y[2]*z[(-i-2)%3])
            if len(opts)>1:
                for i,h in opts[1:]:
                    best=max(best,h+q*(y[0]*z[-i]+y[1]*z[(-i-1)%3]+y[2]*z[(-i-2)%3]))
            return val+best
        return rows,bonus,glob,c0+offset
    n,h=m.grids(t,mode,6,'base',z,bad,{},rule=filterline,extension=extension,prune_empty=view!='none')
    check(hits==[count,kept] and n>0 and h<0,(t,k,hits,count,h))
    return n,count,kept,h

def job(args):
    return calculate(*args)

def execute(todo,workers):
    with ProcessPoolExecutor(workers,initializer=m.regime,initargs=(False,True)) as pool:
        out=[]
        for (row,_),r in zip(todo,pool.map(job,todo),strict=True):
            print(tuple(row[0]),*row[1:4],row[7],*r,flush=True)
            out.append(r)
    print('Vej',len(out),'matrik po filtru',sum(t[0] for t in out),'dvigov prej',sum(t[1] for t in out),'potem',sum(t[2] for t in out),'maksimum',max(t[3] for t in out))

def verify(workers):
    data=json.loads(Path(__file__).with_suffix('.json').read_text('ascii'))
    N=266
    bad,C=init(N)
    P=m.profiles(N,112)
    bad.update(p for p in P if p[1]>=103)
    todo=[]
    for p in C:
        if p in bad:continue
        for k in modes(p):
            row=data.pop(0)
            check(tuple(row[0])==p and row[1]==k)
            todo.append((row,bad.copy()))
        bad.add(p)
    check(not data)
    check([q for q in C if q[0]==102]==[(102,102,62),(102,101,63),(102,100,64)])
    execute(todo,workers)
    print('Ob vhodih v ODBOJ.md je prva kritična pri 266 eden od treh profilov z a=102, v njem so vse 102 oddaljene.')
    print('Ob dodatnem P102 bi sledilo a(7) <=',N-1)
if __name__=='__main__':verify(int(sys.argv[1]) if len(sys.argv)>1 else 1)
