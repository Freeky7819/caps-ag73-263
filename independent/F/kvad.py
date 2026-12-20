import numpy as np
from scipy.optimize import linprog
from meje import prof
def cols(n):
 q=n%3
 for a,b,c,g in prof(n):
  h=[a,b,c]
  t,=[h[i] for i in range(3) if (h[i-1]-h[i-2])%3==0]
  e=a*a+b*b+c*c-a*b-b*c-a*c
  yield h,(1,e,g+(117-n)*e,3*t-n,t*(t-1)//2,1*(b>=41),1*(a>=41)+1*(b>=41))

from itertools import product
def dist(sig):
 f=[1,0,0]
 for x in sig:
  f=[v+2*f[(i-x)%3] for i,v in enumerate(f)]
 for _ in range(6-len(sig)):f=[3*v for v in f]
 return tuple(v//2 for v in f)
for n in (103,104):
 H,Q=zip(*((h,w) for h,w in cols(n) if h[0]<=40))
 A=np.array(Q).T
 B=[364,n*(729-n)//2,(n**3-729*n)//2,-n]
 Z=linprog(-A[2],A_eq=A[[0,1,3]],b_eq=[B[0],B[1],B[3]])
 print(n,Z.eqlin.marginals)
 print('cheap',[(h,round(float(z),2)) for h,z in zip(H,Z.lower.marginals) if z<200])
 for q in sorted(set(dist(s) for i in range(7) for s in product([1,2],repeat=i))):
  x=np.array([(n-(w[3]+n)//3)%3 for w in Q])
  E=np.vstack((A[[0,1,3]],(x==1),(x==2)))
  r=[B[0],B[1],B[3],q[1],q[2]]
  z=linprog(-A[2],A_eq=E,b_eq=r)
  if z.success:print(q,round(-z.fun-B[2]),'sec',round((A[4]@z.x-40*n*(n-1)//2)/81,2))

