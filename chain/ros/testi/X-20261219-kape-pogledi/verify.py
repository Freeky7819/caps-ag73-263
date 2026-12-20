"""Integer proof checker. Usage: python -I -S -B verify.py"""
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from views import *
from operator import mul
from fractions import Fraction

check=m.check
S=10**8
base=here/"rezultati"
cprice=[int(p in CR) for p in U]
wprice=[int(p[0]>=41) for p in U]

def load(name):
    return json.loads((base/(name+".json")).read_text(encoding="ascii"))

def ip(x,y):
    check(len(x)==len(y))
    return sum(map(mul,x,y))

def ints(row):
    check(all(type(x) is int for x in row))

def controls():
    H=generate()
    check(H==hist() and code(H)==load("hist"))
    check([len(H[n]) for n in (41,42)]==[44,4])
    for n,hs in H.items():
        for h in hs:
            check(sum(h.values())==121 and all(sum(p)==n and k>0 for p,k in h.items()))
            check([sum(k*m.vh(p)[j] for p,k in h.items()) for j in (0,1)]
                  ==[n*(243-n)//2,n*(243-n*n)])
    from face import DELTA
    for X,h in [(DELTA,H[42][-1])]:
        check(len(set(X))==42)
        from stars import A
        check(all(N[A[x][y]] not in X for x,y in combinations(X,2)))
        cnt=Counter()
        for u in V:
            if u<N[u]:
                vals=[dot(vec(u),vec(x)) for x in X]
                cnt[sorted3(vals.count(i) for i in R)]+=1
        check(cnt==h)
    # Coordinates (row, within-row). The punctured binary cube is a cap.
    C=list(product((0,1),repeat=6))[1:]
    def directions(d):
        return [v for v in product(R,repeat=d) if v<tuple(-x%3 for x in v)]
    def cut(t):
        values=[dot(t,x) for x in C]
        return sorted3(values.count(j) for j in R)
    real=Counter(map(cut,directions(6)))
    recon=Counter()
    for u in directions(5):
        X=[[0]*3 for _ in R]
        for x in C:
            X[x[0]][dot(u,x[1:])]+=1
        recon.update(cross(X))
    check(sum(real.values())==364 and sum(recon.values())==363)
    lost=cut((1,0,0,0,0,0))
    check(real-recon==Counter([lost]) and not recon-real)
    recon[lost]+=1
    check(recon==real)
    print("controls: 44 + 4 histograms, 364 = 363 + 1, missing",lost)

def cases():
    check(CR==[(42,41,21),(42,40,22),(41,41,22),(41,40,23)] and len(U)==51)
    for j,t in enumerate(CR):
        for mode in m.fullmode(t[0]):
            yield sig(t),mode,set(U)-set(CR[:j])

class Table:
    def __init__(self,a,mode,allowed):
        self.a=a
        t=U[a]
        self.H=[panel(n,mode if i==0 else "",-1) for i,n in enumerate(t) if n>=41]
        self.keys=[sorted(set().union(*hs)) for hs in self.H]
        self.rows=[]
        for X,p in diagrams(t,mode,U):
            if not set(p)<=allowed:
                continue
            e,l=make(t,mode,X,p)
            labels=tuple(sorted3(x) for x in X if sum(x)>=41)
            self.rows.append((e,l,labels,tuple(map(sig,p))))
        self.ne,self.nl=map(len,self.rows[0][:2])

    def restrict(self,ids):
        check(len(ids)==len(self.H))
        self.hs=[g if k==-1 else [g[k]] for k,g in zip(ids,self.H)]
        valid=[set().union(*g) for g in self.hs]
        self.sub=[row for row in self.rows if all(p in good for p,good in zip(row[2],valid))]
        check(self.sub)

    def minimum(self,w,price,scale=S):
        # Fold the worst histogram offset into a lookup for each row.
        ints(w)
        check(len(w)==self.ne+self.nl+sum(map(len,self.keys)))
        we,wl=w[:self.ne],w[-self.nl:]
        check(min(wl)>=0)
        pos=self.ne
        fees=[]
        for keys,H in zip(self.keys,self.hs):
            d=dict(zip(keys,w[pos:pos+len(keys)]))
            pos+=len(keys)
            shift=min(sum(d[p]*k for p,k in h.items()) for h in H)
            fees.append({p:121*x-shift for p,x in d.items()})
        def score(row):
            e,l,labels,(i,j,k)=row
            cost=price[self.a]+121*(price[i]+price[j]+price[k])
            return (scale*cost-sum(map(mul,e,we))-sum(map(mul,l,wl))
                    -sum(f[p] for f,p in zip(fees,labels)))
        return min(map(score,self.sub))

    def local(self,certificate):
        # The final two auxiliary entries select the two fixed histograms.
        den,seq=certificate
        check(type(den) is int and den>0)
        n=len(self.sub)
        check(seq[-2:]==[[n,den],[n+1,den]])
        weights=dict(seq[:-2])
        check(len(weights)+2==len(seq) and sum(weights.values())==den)
        E=[0]*self.ne
        L=[0]*self.nl
        f=[Counter() for _ in self.hs]
        counts=[0]*len(U)
        counts[self.a]=den
        for i,k in weights.items():
            ints([i,k])
            check(0<=i<n and k>0)
            e,l,labels,g=self.sub[i]
            for j,u in enumerate(e):
                E[j]+=u*k
            for j,u in enumerate(l):
                L[j]+=u*k
            for j,p in enumerate(labels):
                f[j][p]+=121*k
            for q in g:
                counts[q]+=121*k
        check(not any(E) and min(L)>=0)
        for h,H in zip(f,self.hs):
            check(len(H)==1 and h=={p:k*den for p,k in H[0].items()})
        check(sum(counts)==364*den and counts[0]>=2*den)
        return len(weights),Fraction(counts[0],den)

def paired(tab):
    d=load("pair")
    w=d["price"]
    ints(w)
    check(len(w)==len(U) and {i:k for i,k in enumerate(w) if k}=={0:2,24:3,36:1,37:4,38:1})
    bounds=[]
    for i,j in enumerate((13,15)):
        tab.restrict([0,j])
        size,na=tab.local(d["local"][i])
        lo=tab.minimum(d["dual"][i],[(-1)**i*a for a in w])
        bounds.append(lo)
        print("delta + H",j,"local support",size,"A",na,"signed minimum",lo,"/",S)
    check(bounds[0]>139*S and bounds[1]>-140*S and sum(bounds)>0)
    print("same integer score would require >=140 and <=139")

def single():
    data=iter(load("single"))
    bounds={}
    for a,mode,allowed in cases():
        a1,mode1,certs=next(data)
        check((a,mode)==(a1,mode1))
        tab=Table(a,mode,allowed)
        exp=list(product(*(range(len(H)) for H in tab.H))) if not a else [(-1,)*len(tab.H)]
        check([tuple(h) for h,w in certs]==exp)
        out={}
        howmany=0
        for ids,ws in certs:
            tab.restrict(ids)
            howmany+=len(tab.sub)*len(ws)
            if len(ws)==1:
                lo=tab.minimum(ws[0],[0]*len(U))
                check(lo>0,(a,mode,ids,lo))
                if not a and ids==[0,9]:
                    check(tab.minimum([0]*len(ws[0]),[0]*len(U))==0)
                    print("control: zero separator rejected")
            else:
                check(len(ws)==2)
                zz=[tab.minimum(w,q) for w,q in zip(ws,(cprice,wprice))]
                out[tuple(ids)]=tuple(-(-v//S) for v in zz)
        val=[min(vec) for vec in zip(*out.values())] if out else None
        print("single",U[a],mode,"matrices",len(tab.rows),"scores",howmany,
              "left",len(out),"/",len(exp),"bounds",val,flush=True)
        bounds[a,mode]=out
        if not a and mode=="delta":
            print("delta surviving H",list(out))
            paired(tab)
    check(next(data,None) is None)
    allb=[v for case in bounds.values() for v in case.values()]
    check(allb and min(q[0] for q in allb)>=41 and min(q[1] for q in allb)>=42)
    return bounds

if __name__=="__main__":
    controls()
    results=single()
    print("OK")
