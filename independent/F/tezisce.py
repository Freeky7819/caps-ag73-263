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
for n in (103,104):
 print(n)
 for m in range(40,46):
  H,Q=zip(*((h,w) for h,w in cols(n) if h[0]<=m))
  A=np.array(Q).T
  for i in [0,1]:
   B=[364,n*(729-n)//2,(n**3-729*n)//2,729*i-n]
   z=linprog(-A[2],A_eq=A[[0,1,3]],b_eq=[B[0],B[1],B[3]])
   y=linprog(A[-1],A_eq=A[:4],b_eq=B)
   print(m,i,'gap',round(-z.fun-B[2]),'min K',round(y.fun,2) if y.success else '-',[(H[j],round(float(t),2)) for j,t in enumerate((y if y.success else z).x) if t>0.0001])
