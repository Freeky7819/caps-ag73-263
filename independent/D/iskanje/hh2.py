from scipy.optimize import linprog
from math import comb
import numpy as np
def model(h):
 J=[(a,j) for a in range(3) for j in range((11 if a else 20)+1) if j<=h and (20 if a<2 else 11)-j<=56-h and 16+4*a+3*j>=h+int(a==2)]
 A=[[comb(j,k) for a,j in J] for k in range(4)]+[[a*comb(j,k) for a,j in J] for k in range(3)]+[[int(a==2) for a,j in J]]
 b=[364,121*h,40*comb(h,2),13*comb(h,3),112,22*h,4*comb(h,2),h]
 return J,A,b
if __name__=='__main__':
 for h in range(16,57):
  J,A,b=model(h)
  r=linprog([-int(16+4*a+3*j==h) for a,j in J],A_eq=A,b_eq=b)
  print(h,-r.fun if r.success else None, [(p,round(v,1)) for p,v in zip(J,r.x) if v>1e-6] if r.success and h%3==2 else '')
