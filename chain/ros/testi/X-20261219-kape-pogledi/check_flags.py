"""Integer proof for the marked projections and the simultaneous filter."""
import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
from verify import *
from incidence import *
from tagged import bank,tag,D,DOT
from stars import A as ADD,S as MISSING

def geometry():
    special=[]
    for i in range(len(D)):
        f=sorted3(sum(DOT[x][i]==k for x in P) for k in R)
        check(f in [(15,15,15),(18,18,9)])
        if min(f)==9:
            special.append(i)
    check(len(special)==55 and len(MISSING)==22)
    for x in V:
        check(sum(DOT[x][i]==0 for i in special)==19+36*(x==0)-9*(x in MISSING))
    # A nonzero sum of the 42 points in all four cases.
    for h in hist()[42]:
        check(sum(n for (a,b,c),n in h.items() if (a-b)%3==0)==40)
    print("geometry: 55 special normals, 243 vectors and four nonzero sums")

def unpack(n,entries):
    w=[0]*n
    for i,s in entries:
        ints((i,s))
        check(0<=i<n and s and not w[i])
        w[i]=s
    return w

def extra_l(X,mode):
    a=extend(X)
    if mode=="full":
        return a
    return [v for k,v in enumerate(a)
            if (k<54 and k%6<4) or (k>=54 and (k-54)%3==0)]

def allowed(X,scope):
    H=hist()[42][:3]
    J=hist()[41]
    for Y in variants(X):
        x,y=map(sorted3,Y[:2])
        if not any(x in h for h in H) or not any(y in J[j] for j in scope):
            return False
    return True

class Marked(Table):
    def __init__(self,mode,scope=None):
        self.mode=mode
        self.H=[panel(42,mode,-1),panel(41,"",-1)]
        self.keypair=[sorted(set().union(*hs)) for hs in self.H]
        self.data=[]
        for X,p in diagrams(U[0],mode,U):
            if scope is not None and not allowed(X,scope):
                continue
            e,l=make(U[0],mode,X,p)
            x,y,z=X
            tags=[tag(y,(b*(x[1]-x[2])+c*(z[1]-z[2]))%3)
                  for b,c in [(1,0),(0,1),(1,1),(1,2)]]
            labels=[sorted3(x),sorted3(y)]+tags
            self.data.append((e,l,extra_l(X,mode),labels,tuple(map(sig,p))))
        self.a=0
        self.ne=len(self.data[0][0])
        print("mode",mode,"after filtering",len(self.data))

    def test(self,j,step,extra,ws):
        check(type(step) is int and 0<=step<=4 and type(extra) is bool)
        check(type(j) is int and 0<=j<43)
        self.hs=[self.H[0],[self.H[1][j]]]
        self.keys=self.keypair.copy()
        if step:
            keys,counts,zero=bank(j)
            models=[dict(zip(keys,c)) for c in counts]
            allmodels=models+[dict(zip(keys,zero))]
            self.hs.extend([models]+[allmodels]*(step-1))
            self.keys.extend([keys]*step)
        self.sub=[(e,l+u if extra else l,q[:2+step],g)
                  for e,l,u,q,g in self.data if q[1] in self.H[1][j]]
        self.nl=len(self.sub[0][1])
        n=self.ne+self.nl+sum(map(len,self.keys))
        check(len(ws) in (1,2))
        if len(ws)==1:
            val=self.minimum(unpack(n,ws[0]),[0]*len(U))
            check(val>0,(j,val))
            print("exclude",self.mode,j,"rows",len(self.sub),"margin",val,flush=True)
            return
        lo=[self.minimum(unpack(n,w),cost) for w,cost in zip(ws,(cprice,wprice))]
        bound=tuple(-(-x//S) for x in lo)
        print("lower",self.mode,j,"rows",len(self.sub),"scaled",*lo,"ceil",*bound,flush=True)
        return bound

def exclude_delta(bounds):
    left=bounds[0,"delta"]
    tab=Marked("delta")
    for j,k,extra,w in load("delta"):
        check((0,j) in left)
        tab.test(j,k,extra,[w])
        del left[0,j]
    check(not left)
    print("all A with delta excluded")

def stage_a(bounds):
    geometry()
    exclude_delta(bounds)
    support={j for i,j in bounds[0,"full"]}
    tab=Marked("full",set(range(43)))
    keep={}
    for j,w in load("coexist"):
        support.remove(j)
        value=tab.test(j,4,True,w)
        if value is not None:
            keep[j]=value
    check(not support and keep)
    print("A bound",list(map(min,zip(*keep.values()))))
    return keep

if __name__=="__main__":
    controls()
    bounds=single()
    stage_a(bounds)
    print("OK")
