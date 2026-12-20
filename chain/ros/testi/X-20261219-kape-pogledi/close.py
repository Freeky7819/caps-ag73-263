"""End-to-end integer verifier. python -I -S -B -X utf8 close.py"""
import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
from finish import *
from itertools import combinations_with_replacement

def residual(x,y,z):
    return (x[2]-x[1]+y[2]-y[1]+z[1]-z[2])%3

def seen_c(X):
    for lines in others(X):
        if sorted3(map(sum,lines))==U[11]:
            x,y,z=sorted(lines,key=sum,reverse=True)
            yield sorted3(x),sorted3(y),residual(x,y,z)

def possible(neighbors,live):
    H=hist()[41]
    for a,b,r in neighbors:
        if not any((not zero or r==0) and
                   ((a in H[i] and b in H[j]) or (b in H[i] and a in H[j]))
                   for i,j,zero in live):
            return False
    return True

def necessary(p):
    def f(prop):
        return int(prop(U[11]))+121*sum(int(prop(q)) for q in p)
    return [f(lambda q:q==U[1])-15,f(lambda q:q==U[11])-14,
            f(lambda q:q in (U[1],U[11]))-47,f(lambda q:q in CR)-63,
            f(lambda q:q[0]>=41)-64]

class Crows:
    def __init__(self,indices):
        self.H=hist()[41]
        self.keys=sorted(set().union(*self.H))
        adm=set().union(*(self.H[i] for i in indices))
        self.rows=[]
        for X,p in diagrams(U[11],"",U):
            if U[0] in p:
                continue
            e,l=make(U[11],"",X,p)
            x,y,z=X
            labels=[sorted3(x),sorted3(y)]
            v=residual(x,y,z)
            around=list(seen_c(X))
            good=all(a in adm and b in adm for a,b,r in around)
            L=l+bc_extra(U[11],X,"")+necessary(p)
            t=labels+[tag(x,v),tag(y,v)]
            self.rows.append((e,L,t,tuple(map(sig,p)),v,good,around))

    def view(self,i,j,zero=None,live=None):
        tab=object.__new__(Table)
        tab.a=11
        tab.keys=[self.keys,self.keys]
        tab.hs=[[self.H[i]],[self.H[j]]]
        if zero is False:
            for k in (i,j):
                keys,H,_=bank(k)
                tab.keys.append(keys)
                tab.hs.append(flagdict(keys,H))
        tab.sub=[]
        for e,l,t,g,v,good,neighbors in self.rows:
            if t[0] not in self.H[i] or t[1] not in self.H[j]:
                continue
            if zero is True and v:
                continue
            if zero is not True and not good:
                continue
            if live is not None and not possible(neighbors,live):
                continue
            tab.sub.append((e,l,t[:len(tab.keys)],g))
        check(tab.sub)
        return tab

def prune(indices):
    table=Crows(indices)
    pairs=set(combinations_with_replacement(sorted(indices),2))
    print("C pairs before",len(pairs))
    for i,j,w in load("pairsC"):
        pairs.remove((i,j))
        tab=table.view(i,j)
        val,lo=score(tab,[w])
        check(val is None)
        print("exclude pair",i,j,len(tab.sub),*lo)
    print("C pairs after",len(pairs),sorted(pairs),flush=True)
    live={(i,j,z) for i,j in pairs for z in (True,False)}
    for i,j,z,w in load("markedC"):
        check(type(z) is bool)
        live.remove((i,j,z))
        tab=table.view(i,j,z)
        val,lo=score(tab,[w])
        check(val is None)
        print("exclude marked",i,j,z,len(tab.sub),*lo)
    print("C cases after marking",sorted(live),flush=True)
    check(live=={(2,2,False),(15,15,True)})
    return {c:table.view(*c,live=live) for c in live}

def final_b(mode,live):
    tab=bc_table(1,mode)
    keep=[possible(list(seen_c(X)),live)
          for X,p in diagrams(U[1],mode,U) if U[0] not in p]
    check(len(keep)==len(tab.sub))
    tab.sub=[r for r,k in zip(tab.sub,keep) if k]
    return tab

def floor(tab,w,price):
    tab.ne,tab.nl=map(len,tab.sub[0][:2])
    n=tab.ne+tab.nl+sum(map(len,tab.keys))
    return tab.minimum(unpack(n,w),price,scale=1)

def rational(tab,proof):
    den,entries=proof
    check(type(den) is int and den>0)
    weights=dict(entries)
    check(len(weights)==len(entries))
    for k,t in entries:
        ints((k,t))
        check(k>=0 and t>0)
    n=len(tab.sub)
    rows=[(k,t) for k,t in entries if k<n]
    check(sum(t for k,t in rows)==den)
    e=[0]*len(tab.sub[0][0])
    l=[0]*len(tab.sub[0][1])
    counts=[Counter() for h in tab.hs]
    G=Counter({tab.a:den})
    for k,t in rows:
        eq,ineq,tags,g=tab.sub[k]
        for j,x in enumerate(eq):
            e[j]+=x*t
        for j,x in enumerate(ineq):
            l[j]+=x*t
        for j,p in enumerate(tags):
            counts[j][p]+=121*t
        for i in g:
            G[i]+=121*t
    check(not any(e) and min(l)>=0)
    for H,totals in zip(tab.hs,counts):
        mass=0
        for row in H:
            w=weights.get(n,0)
            n+=1
            if w:
                for p,u in row.items():
                    totals[p]-=u*w
                mass+=w
        check(mass==den and not any(totals.values()))
    check(max(weights)<n and sum(G.values())==364*den)
    check(G[1]>=15*den and G[11]>=14*den)
    print("rational witness",U[tab.a],"support",len(rows),"denominator",den,
          "B",Fraction(G[1],den),"C",Fraction(G[11],den),flush=True)

def separate(Cs):
    Bs={mode:final_b(mode,Cs.keys()) for mode in ("full","delta")}
    local=load("local")
    check(len(local)==4)
    for tab,proof in zip([Bs["full"],Bs["delta"],Cs[2,2,False],Cs[15,15,True]],local):
        rational(tab,proof)
    missing=set(product(Bs,Cs))
    for mode,c,(wb,wc,price) in load("final"):
        case=tuple(c)
        missing.remove((mode,case))
        ints(price)
        check(len(price)==len(U))
        b=floor(Bs[mode],wb,price)
        a=floor(Cs[case],wc,[-x for x in price])
        print("joint",mode,case,"rows",len(Bs[mode].sub),len(Cs[case].sub),
              "floors",b,a,"strict gap",a+b,flush=True)
        check(a+b>0)
    check(not missing)
    null=[0]*len(U)
    check(floor(Bs[mode],[],null)+floor(Cs[case],[],null)==0)
    print("control: zero joint separator has no strict gap")

def earlier():
    controls()
    bounds=single()
    keep=stage_a(bounds)
    refine_a(keep)
    bc()
    exclude_c()
    check(not bounds[12,""])
    indices=c_types()
    filtered_b(indices)
    return indices

if __name__=="__main__":
    separate(prune(earlier()))
    print("No 104-cap in the stipulated small-section regime. All certificates verified.")
