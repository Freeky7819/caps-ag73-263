"""Pretvorba najdenih utezi. Preverjanje je povsem loceno."""
from pathlib import Path
import pickle
import numpy as np
from rank import ranks
from lokal import profiles,Z
def write(z,num,j):
 src=Path('sol11.pkl') if z else Path('norm%s.pkl'%str(num))
 if not src.exists(): print('manjka',src);return
 if z:
  res,X,scale,names,ids=pickle.load(src.open('rb'))
  ps=[p for p in profiles(102,42) if Z(p) and p[1]<=40]
  x=res.x[:len(names)]
  vv=[v*np.sqrt(max(0,a)) for v,a in zip(X,res.x[len(x):-1])]
 else:x,scale,names,ids,ps,vv=pickle.load(src.open('rb'))
 factor=10**7
 c={}
 for (l,p),a,s in zip(names,x,scale):
  if s==1:continue # nicelni stolpec, pri D1
  if l.startswith('E'):a=max(0,a)
  c[l,p]=round(float(a)*121*factor**2/float(s))
 ix={v:k for k,v in ids.items()}
 vv=[np.rint(v*factor).astype(np.int64) for v in vv]
 h=[v for v in vv if len(v)==len(ids)+1 and any(v)]
 w=[v for v in vv if len(v)==len(ps) and any(v)]
 assert len(ids)+1!=len(ps)
 fun=['S2','D','E','Z','res1','res2']
 with open('cert%02d.txt'%j,'w',encoding='ascii') as f:
  print(z,*num,len(ps),len(h),len(w),file=f)
  print(*(c.get((l+'g',None),0) for l in fun),file=f)
  for t,p in enumerate(ps):
   print(*p,*(c.get((l,p),0) for l in fun),file=f)
   for i in range(3):
    i0=p.index(p[i])
    print(*(c.get(('r%d_%d'%(i0,m),p),0) for m in (2,3)),*(v[ix.get((p,p[i]),-1)] for v in h),file=f)
   print(*(v[t] for v in w),file=f)
 print('cert',j,z,num,len(ps),len(h),len(w))
if __name__=='__main__':
 write(1,(0,0,0),0)
 for j,num in enumerate(ranks(5),1):write(0,num,j)
