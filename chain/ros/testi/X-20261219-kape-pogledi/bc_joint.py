from search42 import *
from solve import SCALE
from scipy.sparse import hstack,vstack,csr_matrix,block_diag
def other(a=11):
    E,L,G,sel=view(a,"",set(U)-{U[0]})
    X=raw(a,"")[4][sel]
    z=np.array([bc_extra(U[a],x,"") for x in X])
    return E,np.column_stack([L,np.pad(z,((0,len(E)-len(X)),(0,0)))]),G,sel
def join_dual(V,W,obj):
    z=[]
    bounds=[]
    for E,L,G,_ in [V,W]:
        z.append(csr_matrix(np.column_stack([E,L])))
        bounds.extend([(None,None)]*E.shape[1]+[(0,None)]*L.shape[1])
    bounds[0]=(0,0)
    bounds[z[0].shape[1]]=(None,400)
    n=len(U)
    bounds.extend([(None,None)]*n)
    g=csr_matrix(np.vstack([-V[2],W[2]]))
    M=hstack([block_diag(z),g])
    c=np.zeros(M.shape[1])
    c[z[0].shape[1]]=-1
    target=np.r_[V[2][:,obj].sum(axis=1),np.zeros(len(W[2]))]
    r=linprog(c,A_ub=M,b_ub=target,bounds=bounds,method="highs-ds")
    if not r.success:raise ValueError(r.message)
    w=np.rint(SCALE*r.x).astype(np.int64)
    k=z[0].shape[1]
    return -r.fun,[pack(w[1:k]),pack(w[k+1:-n]),w[-n:].tolist()]
def run():
    C=other()
    memo=[]
    for mode in ("full","delta"):
        B=bc(1,mode)
        for obj in [crit,wide,[1],[11]]:
            val,coeff=join_dual(B,C,obj)
            print("joint",mode,obj[:4],val,flush=True)
            memo.append([mode,obj,coeff])
            (here/"rezultati/joint.json").write_text(json.dumps(memo,separators=(',',':'))+"\n")
if __name__=="__main__":run()
