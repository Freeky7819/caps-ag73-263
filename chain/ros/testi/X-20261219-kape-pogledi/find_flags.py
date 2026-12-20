from explore import *
from incidence import *
from tipi41 import ABC
from face import DELTA
from scipy.sparse import hstack,vstack,csr_matrix,block_diag

def column(Y,s):
    j=2*(Y[1]-Y[2])%3
    return (Y[j],Y[(j+s)%3],Y[(j-s)%3],0) if s else (Y[j],max(Y[(j+1)%3],Y[(j-1)%3]),min(Y[(j+1)%3],Y[(j-1)%3]),1)
def projections(Y):
    Q=np.array([vec(i) for i in V if i<N[i]])
    vals=np.array([vec(i) for i in Y])@Q.T%3
    return np.array([np.sum(vals==i,axis=0) for i in R]).T
from tipi41 import records
def groups():
    f=records()
    C=np.frombuffer(f,dtype=np.uint8).reshape((-1,41))
    V1=np.array([vec(i) for i in V])
    D=np.array([vec(i) for i in V if i<N[i]])
    table=V1@D.T%3
    F=(1*(table==0)+64*(table==1)).astype(np.int16)
    lut=np.zeros(2700,dtype=int)
    for a in range(21):
        for b in range(21):
            p=sorted3((a,b,41-a-b))
            if p in T:lut[a+64*b]=T.index(p)
    H=np.array([[h.get(p,0) for p in T] for h in hist()[41]])
    key={x.tobytes():i for i,x in enumerate(H)}
    g={}
    for i in range(0,len(C),200):
        nums=F[C[i:i+200]].sum(axis=1)
        R1=lut[nums]
        for j,r in enumerate(R1):
            k=key[np.bincount(r,minlength=len(T)).tobytes()]
            g.setdefault(k,[]).append(C[i+j])
    return g

from solve import dual
def pack(w):
    return [[i,int(s)] for i,s in enumerate(w) if s]
@lru_cache(None)
def allgroup():
    cs=groups()
    for x in [bytes.fromhex(t) for t in ABC]+[bytes(i for i in DELTA if i!=d) for d in DELTA]:
        v=list(x)
        h=Counter(sorted3(r) for r in projections(v))
        cs.setdefault(hist()[41].index(h),[]).append(v)
    from orbits import deletions
    for Y in deletions():
        h=Counter(sorted3(r) for r in projections(Y))
        cs.setdefault(hist()[41].index(h),[]).append(Y)
    return cs
@lru_cache(None)
def yhists(j):
    labels=sorted(set(column(r,s) for p in hist()[41][j] for r in __import__("itertools").permutations(p) for s in R))
    D=np.array([vec(i) for i in V if i<N[i]])
    ps=np.array([vec(i) for i in V if i])@D.T%3
    lab={p:i for i,p in enumerate(labels)}
    vmap={tuple(r):[lab[column(r,s)] for s in R] for p in hist()[41][j] for r in __import__("itertools").permutations(p)}
    union=set()
    for Y in set(tuple(sorted(x)) for x in allgroup()[j]):
        M=projections(Y)
        assert Counter(sorted3(r) for r in M)==hist()[41][j]
        rows=np.array([vmap[tuple(r)] for r in M])
        values=rows[np.arange(121),ps]
        union.update(bytes(np.bincount(y,minlength=len(labels)).astype("u1")) for y in values)
        zero=np.bincount(rows[:,0],minlength=len(labels))
    H=np.array([list(r) for r in sorted(union)])
    print("bank",j,len(allgroup()[j]),len(H),len(labels),flush=True)
    return labels,H,zero
def addbank(v,tags,hs):
    E,L,G,_=v
    n,m=hs.shape
    B=np.zeros((len(E)+n,m),int)
    B[range(len(tags)),tags]=121
    B[-n:]=-hs
    pad=lambda a:np.pad(a,((0,n),(0,0)))
    return np.column_stack([pad(E),B]),pad(L),pad(G),_
@lru_cache(None)
def extensions(mode):
    xs=raw(0,mode)[4]
    return np.array([extend(x) if mode=='full' else [u for k,u in enumerate(extend(x)) if k<54 and k%6<4 or k>=54 and (k-54)%3==0] for x in xs])
def model(mode,i,j,step=4,extra=True):
    E,L,G,sel=view(0,mode,set(U),[i,j])
    X=raw(0,mode)[4][sel]
    z=extensions(mode)[sel]
    v=E,np.column_stack([L,np.pad(z,((0,len(E)-len(X)),(0,0)))]) if extra else L,G,sel
    if not step:return v
    labels,H,zero=yhists(j)
    lookup={p:t for t,p in enumerate(labels)}
    for k,(b,d) in enumerate([(1,0),(0,1),(1,1),(1,2)][:step]):
        tags=[lookup[column(y,(b*(x[1]-x[2])+d*(z[1]-z[2]))%3)] for x,y,z in X]
        v=addbank(v,tags,H if not k else np.vstack([H,zero]))
    return v
def delta():
    result=[]
    for j in [2,13,15,11,12]:
        for step,extra in ([(0,True)] if j in [11,12] else [(1,False),(1,True),(4,True)]):
            v=model("delta",0,j,step,extra)
            r=calc(v)
            print('delta',j,step,extra,r.status,r.fun,flush=True)
            try:
                lo,u=dual(v,[])
                if lo>1:
                    result.append([j,step,extra,pack(u)])
                    print("out",j,lo,flush=True)
                    break
            except ValueError as ex:print(ex)
    (here/"rezultati/delta.json").write_text(json.dumps(result,separators=(',',':'))+"\n")

def all_full():
    outputs=[]
    for j in [14,3,5,4,8,2,13,0,15,6,7,10,1]+list(range(16,43)):
        v=model("full",-1,j)
        try:
            lo,u=dual(v,crit)
        except ValueError:
            lo,u=dual(v,[])
            if lo<1:raise
        if lo>365:
            _,u=dual(v,[])
            print("exclude",j,flush=True)
            out=[pack(u)]
        else:
            hi,w=dual(v,wide)
            print("lower",j,lo,hi,flush=True)
            out=[pack(u),pack(w)]
        outputs.append([j,out])
        (here/"rezultati/full.json").write_text(json.dumps(outputs,separators=(',',':'))+"\n")

if __name__=="__main__":
    if "delta" in sys.argv:
        delta()
    else:
        all_full()
