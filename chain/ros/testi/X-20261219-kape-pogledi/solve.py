"""Dual candidate generation. Only verify.py determines which claims pass."""
from explore import *
from scipy.sparse import csr_matrix
from scipy.optimize import linprog

SCALE=10**8
def dual(v,obj):
    E,L,G,_=v
    Z=np.column_stack([E,L])
    target=G[:,obj].sum(axis=1)
    r=linprog([-1]+[0]*(Z.shape[1]-1),A_ub=csr_matrix(Z),b_ub=target,
              bounds=[(None,400+int(np.max(abs(target))))]+[(None,None)]*(E.shape[1]-1)+[(0,None)]*L.shape[1],
              method="highs-ds")
    if not r.success:
        raise ValueError(r.message)
    return -r.fun,np.rint(SCALE*r.x[1:]).astype(np.int64).tolist()

def generate_cert():
    result=[]
    for j,a in enumerate(crit):
        for mode in m.fullmode(U[a][0]):
            pan=raw(a,mode)[5]
            choices=product(*(range(len(H)) for H in pan.values())) if a==0 else [(-1,)*len(pan)]
            data=[]
            for h in choices:
                v=view(a,mode,set(U)-set(CR[:j]),h)
                lo,w=dual(v,crit)
                if lo>365:
                    _,q=dual(v,[])
                    data.append([h,[q]])
                    print("exclude",a,mode,*h,flush=True)
                else:
                    hi,q=dual(v,wide)
                    data.append([h,[w,q]])
                    print("bound",a,mode,*h,lo,hi,flush=True)
            result.append([a,mode,data])
    (here/"rezultati/single.json").write_text(json.dumps(result,separators=(',',':'))+"\n")

if __name__=="__main__":
    generate_cert()
