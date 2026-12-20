from solve import *
from scipy.sparse import hstack,vstack,block_diag
import sympy as sp

def one(j):
    return view(0,"delta",set(U),[0,j])

def separator(vs,choices):
    # Maximize the sum of two certified minima with l1 price budget one.
    a,b=vs
    n=len(choices)
    bl=[]
    bounds=[]
    for E,L,G,_ in vs:
        bl.append(csr_matrix(np.column_stack((E,L))))
        bounds.extend([(None,None)]*E.shape[1]+[(0,None)]*L.shape[1])
    Z=block_diag(bl)
    gs=csr_matrix(np.vstack([-a[2][:,choices],b[2][:,choices]]))
    M=hstack([Z,gs,-gs])
    A=vstack([M,csr_matrix([np.r_[np.zeros(Z.shape[1]),np.ones(2*n)]])])
    c=np.zeros(A.shape[1])
    c[0]=c[bl[0].shape[1]]=-1
    r=linprog(c,A_ub=A,b_ub=np.r_[np.zeros(Z.shape[0]),1],
          bounds=bounds+[(0,None)]*(2*n),method="highs-ds")
    if not r.success:
        raise ValueError(r.message)
    w=np.zeros(len(U))
    w[choices]=r.x[-2*n:-n]-r.x[-n:]
    return -r.fun,w

def sparse(vs):
    val,w=separator(vs,list(range(len(U))))
    while val>1e-6:
        sel=np.flatnonzero(abs(w)>1e-7)
        print(val,[(int(i),round(float(w[i]),5)) for i in sel],flush=True)
        for i in sorted(sel,key=lambda i:abs(w[i])):
            if len(sel)==1:
                return w
            score,w1=separator(vs,[int(j) for j in sel if i!=j])
            if score>1e-6:
                val,w=score,w1
                break
        else:
            return w

def witness(v):
    E,L,G,sel=v
    r=calc(v)
    support=np.flatnonzero(r.x>1e-8)
    M=np.column_stack([E,L[:,r.ineqlin.residual<1e-7]])[support].T
    A=sp.Matrix(M.tolist())
    R=list(A.T.rref()[1])
    assert len(R)==len(support) and R[0]==0
    x=A[R,:].inv()[:,0]
    den=int(sp.ilcm(*(t.q for t in x)))
    seq=[[int(i),int(t*den)] for i,t in zip(support,x) if t]
    return [den,seq]

def produce(vs,w):
    weights=[]
    for i,(E,L,G,s) in enumerate(vs):
        v=(E,L,(G@w[:,None])*(1-2*i),s)
        val,u=dual(v,[0])
        print("bound",i,val)
        weights.append(u)
    js={"price":w.tolist(),"dual":weights,"local":[witness(v) for v in vs]}
    (here/"rezultati/pair.json").write_text(json.dumps(js,separators=(',',':'))+"\n")

if __name__=="__main__":
    vs=[one(13),one(15)]
    # The support was chosen by sparse(vs), followed by rounding to
    # small integers. Fix these prices so reruns are basis-independent.
    p=np.zeros(len(U),dtype=int)
    p[[0,24,36,37,38]]=[2,3,1,4,1]
    produce(vs,p)
