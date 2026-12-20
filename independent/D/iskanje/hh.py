from scipy.optimize import linprog
from math import comb
import numpy as np
for h in range(16,54,3):
 J=[(a,j) for a in range(2) for j in range((11 if a else 20)+1) if j<=h and (11 if a else 20)-j<=56-h and 16+4*a+3*j>=h]
 A=[[comb(j,k) for a,j in J] for k in range(4)]+[[a*comb(j,k) for a,j in J] for k in range(3)]
 b=[364,121*h,40*comb(h,2),13*comb(h,3),56,11*h,2*comb(h,2)]
 r=linprog([-int(16+4*a+3*j==h) for a,j in J],A_eq=A,b_eq=b)
 print(h,-r.fun if r.success else None, [(p,round(v,1)) for p,v in zip(J,r.x) if v>1e-6] if r.success else '')
