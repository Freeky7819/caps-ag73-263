from lokal import *
from par import *
import pickle,os
def getgen(p):
 f='cache'+str(p[1])
 if not os.path.exists(f):
  dat=gen(p)
  for k,M in list(dat.items()):
   if any(x and x[:2] in bad for h,g in combinations(range(4),2) if (x:=key(M,h,g))):del dat[k]
  pickle.dump(dat,open(f,'wb'))
 return pickle.load(open(f,'rb'))
def score(M,p,q,w):
 return sum((sub(M,3,h)[2][2]-p[2]*r[2]/102)*w[P!=r] for h in range(3) if (r:=tuple(map(sum,zip(*sub(M,3,h))))) in (P,Q))
def lp(p,w):
 dat=getgen(p)
 print('gen',p,len(dat))
 rhs,A=zip(*Aeq(p,dat))
 c=[sum(map(D,os)) for k,os in dat]
 e=[int(os[0][0]>40) for k,os in dat]
 z=[sum(map(Z,os)) for k,os in dat]
 for zz in ([121,364] if p==P else [121]):
  for ww in w:
   obj=[-score(M,p,os,ww) for (k,os),M in dat.items()]
   res=linprog(obj,[e],[1],A_eq=(*A,z,c),b_eq=(*rhs,zz-Z(p),-3060-D(p)))
   print(zz,ww,res.fun,'target',p[2]*(102-p[2])/102*ww[P!=p])
   if res.success:
    print(res.eqlin.marginals,res.ineqlin.marginals)
    for v,k,sc in zip(res.x,dat,obj):
     if v>1e-6:print(round(v,3),*k,round(-sc,3))
if __name__=='__main__':
 lp(P,[(1,0),(1,0.5)])
 lp(Q,[(0,1),(1,0.5)])
