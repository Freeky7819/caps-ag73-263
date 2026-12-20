"""Final proof. No numerical packages and no optimizer needed."""
import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
from check_flags import *
from marks42 import orient,rooted,xbank,bc_extra

def score(tab,ws,price=None):
    tab.ne,tab.nl=map(len,tab.sub[0][:2])
    n=tab.ne+tab.nl+sum(map(len,tab.keys))
    if price is None:
        check(len(ws) in (1,2))
        goals=[[0]*len(U)] if len(ws)==1 else [cprice,wprice]
    else:
        check(len(ws)==1)
        goals=[price]
    values=[tab.minimum(unpack(n,w),q) for w,q in zip(ws,goals)]
    if not any(goals[0]):
        check(values[0]>0,("nonpositive separation",values))
        return None,values
    return tuple(-(-v//S) for v in values),values

def flagdict(K,H):
    return [dict(zip(K,row)) for row in H]

def remaining_a():
    rows=[]
    for X,p in diagrams(U[0],"full",U):
        e,l=make(U[0],"full",X,p)
        x,y,z=X
        u,w=(x[1]-x[2])%3,(z[1]-z[2])%3
        tags=[tag(y,a) for a in (u,w,(u+w)%3,(u-w)%3)]
        labels=[sorted3(x),sorted3(y),*tags,orient(x,w)]
        need=[(sorted3(a),sorted3(b)) for a,b,c in variants(X)]
        rows.append((e,l+extend(X),labels,tuple(map(sig,p)),need))
    return rows

def refine_a(keep):
    data=remaining_a()
    H,J=hist()[42][:3],hist()[41]
    rootkeys=[sorted(set().union(*G)) for G in (H,J)]
    live={(i,j) for i in R for j in keep}
    tab=object.__new__(Table)
    tab.a=0
    for stage in ("restrict","split","narrow"):
        permitted={(p,q) for i,j in live for p in H[i] for q in J[j]}
        rows=[r[:4] for r in data if all(t in permitted for t in r[4])]
        todo=live.copy()
        after=set()
        for record in load(stage):
            if stage=="restrict":
                j,ws=record
                i=-1
                cases={(k,j) for k in R}
            else:
                i,j,ws=record
                cases={(i,j)}
            check(cases<=todo)
            todo-=cases
            ky,Y,z=bank(j)
            kx,X=xbank("A","full",i)
            first=H if i<0 else [H[i]]
            hy=flagdict(ky,Y)
            v=hy+[dict(zip(ky,z))]
            tab.hs=[first,[J[j]],hy,v,v,v,flagdict(kx,X)]
            tab.keys=rootkeys+[ky]*4+[kx]
            tab.sub=[r for r in rows if any(r[2][0] in h for h in first) and r[2][1] in J[j]]
            val,margin=score(tab,ws)
            if val is not None:
                after.update(cases)
            print(stage,i,j,"rows",len(tab.sub),"bound",val,"scaled",*margin,flush=True)
        check(not todo)
        live=after
        print("remaining A",sorted(live))
    check(not live)

def bc_table(a,mode):
    tab=object.__new__(Table)
    tab.a=a
    t=U[a]
    H=[panel(n,mode if j==0 else "",-1) for j,n in enumerate(t) if n>=41]
    tab.keys=[sorted(set().union(*G)) for G in H]
    if a==1:
        K,G=xbank("B",mode)
        H.append(flagdict(K,G))
        tab.keys.append(K)
    tab.hs=H
    permitted=set(U)-set(CR[:CR.index(t)])
    tab.sub=[]
    for X,p in diagrams(t,mode,U):
        if not set(p)<=permitted:
            continue
        e,l=make(t,mode,X,p)
        x,y,z=X
        labels=[sorted3(r) for r in X if sum(r)>=41]
        if a==1:
            labels.append(rooted(x,(y[2]-y[1]+z[2]-z[1])%3))
        tab.sub.append((e,l+bc_extra(t,X,mode),labels,tuple(map(sig,p))))
    return tab

def bc():
    out={}
    for a,mode,ws in load("bc"):
        check((a,mode) in {(1,"full"),(1,"delta"),(11,"")} and (a,mode) not in out)
        table=bc_table(a,mode)
        v,margin=score(table,ws)
        check(v is not None)
        out[a,mode]=v
        print("bc",U[a],mode,"bound",v,"scaled",*margin,flush=True)
    check(len(out)==3)
    return out

def exclude_c():
    tab=bc_table(11,"")
    rows=tab.sub
    hs=tab.hs
    unseen=set(range(44))
    for j,k,w in load("C"):
        check(k==0 and j in unseen)
        unseen.remove(j)
        h=hs[0][j]
        tab.hs=[[h],hs[1]]
        tab.sub=[r for r in rows if r[2][0] in h]
        val,margin=score(tab,[w])
        check(val is None)
        print("exclude C without A,B",j,len(tab.sub),*margin)
    check(not unseen)
    print("C cannot be first")

def c_types():
    # Allow B. Either of the two tied 41 layers can be put first.
    tab=object.__new__(Table)
    tab.a=11
    H=hist()[41]
    keys=sorted(set().union(*H))
    tab.keys=[keys,keys]
    rows=[]
    for X,p in diagrams(U[11],"",U):
        if U[0] in p:
            continue
        e,l=make(U[11],"",X,p)
        rows.append((e,l+bc_extra(U[11],X,""),list(map(sorted3,X[:2])),tuple(map(sig,p))))
    seen=set()
    left=set()
    for j,k,w in load("Ca"):
        check(j not in seen and k in (0,1))
        seen.add(j)
        tab.hs=[[H[j]],H]
        tab.sub=[r for r in rows if r[2][0] in H[j]]
        v,margin=score(tab,[w],cprice if k else None)
        if v is not None:
            left.add(j)
        print("C type",j,len(tab.sub),v,*margin)
    check(seen==set(range(44)))
    print("C possible indices",sorted(left))
    return left

def filtered_b(indices):
    prices=[cprice,wprice]+[[int(i in ids) for i in range(len(U))]
                             for ids in ((1,),(11,),(1,11),(12,))]
    adm=set().union(*(hist()[41][j] for j in indices))
    result=[]
    records=iter(load("active_b"))
    for mode in ("full","delta"):
        tab=bc_table(1,mode)
        mask=[]
        for X,p in diagrams(U[1],mode,U):
            if U[0] in p:
                continue
            mask.append(all(sorted3(y) in adm for lines,q in zip(others(X),p)
                            if q==U[11] for y in lines if sum(y)==41))
        check(len(mask)==len(tab.sub))
        tab.sub=[r for r,yes in zip(tab.sub,mask) if yes]
        answers=[]
        for goal in prices:
            name,indices,w=next(records)
            check(name==mode and [i for i,t in enumerate(goal) if t]==indices)
            v,lo=score(tab,[w],goal)
            answers.append(v[0])
            print("B",mode,len(tab.sub),indices,"scaled",lo[0],"bound",v[0])
        result.append(answers)
    check(next(records,None) is None)
    a=list(map(min,zip(*result)))
    check(all(v>=n for v,n in zip(a,(63,64,15,14,47,0))))
    print("critical, wide, B, C, B+C, D",a)
    return a

if __name__=="__main__":
    controls()
    bounds=single()
    keep=stage_a(bounds)
    refine_a(keep)
    ans=bc()
    exclude_c()
    check(not bounds[12,""])
    B=[ans[1,m] for m in ("full","delta")]
    print("A absent, B required",list(map(min,zip(*B))))

    filtered_b(c_types())
    print("ALL CHECKS PASSED")
