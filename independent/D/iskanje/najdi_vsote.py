from preveri_vsote import *
import numpy as np
from scipy.optimize import linprog

def find(h,d,e,m):
    eq,ub=system(h,d,e,m)
    mat,b=zip(*(eq+ub))
    A=np.array(mat,dtype=float)
    res=linprog(b,A_ub=-A.T,b_ub=np.zeros(A.shape[1]),
        bounds=[(-1.,1.)]*len(eq)+[(0.,1.)]*len(ub))
    if not res.success or res.fun>-1e-8:return False
    y=[round(float(v)*10**12) for v in res.x]
    for i in range(len(eq),len(y)):y[i]=max(0,y[i])
    err=min((sum(s*t for s,t in zip(y,column)) for column in zip(*mat)),default=0)
    if err<0:y[0]-=err
    if sum(s*t for s,t in zip(y,b))>=0:return False
    verify(h,d,e,m,y)
    proofs[key(h,d,e,m)]=y
    return True
proofs={}
start=perf_counter()
walk(find)
json.dump(proofs,open('vsote.json','w',encoding='ascii'),indent=1)
print('Sistemi',len(proofs),'s',perf_counter()-start)
