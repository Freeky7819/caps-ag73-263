from scipy.optimize import linprog
import numpy as np
for n in (102,103,104):
 for p in (15,14,13,12):
  for m in range(40,46):
   profiles=[];cols=[]
   for a in range((n+2)//3,m+1):
    for b in range((n-a+1)//2,a+1):
     c=n-a-b
     e=a*a+b*b+c*c-a*b-b*c-a*c
     t=(3*a-n)*(3*b-n)*(3*c-n)//2
     v=[x for x in (a,b,c) if x>=40]
     cols.append([1,e,-t,len(v),sum(v),sum(v)-p*len(v)**2])
     profiles.append((a,b,c))
   A=np.array(cols,dtype=float).T; right=[364,(729*n-n*n)//2,(n**3-729*n)//2]
   # sum(q)^2/n - p*K^2 <= sum(q - p*k^2). minimize K, sum(q-40).
   z=linprog(A[3],A_eq=A[:3],b_eq=right,method='highs')
   if not z.success: continue
   k=z.fun
   low=k
   if 1600/n>p and k>(40-p)/(1600/n-p):
    print(n,p,m,'excluded K>=',round(k,3));continue
   print(n,p,m,'K>=',round(k,3),' '.join(str((profiles[i],round(x,3))) for i,x in enumerate(z.x) if x>0.0001))
