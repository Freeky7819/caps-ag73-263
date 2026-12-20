from a import *
from scipy.optimize import linprog
import numpy as np
from math import comb
from time import perf_counter
def moments(n,N):
 d,e,f=[(3**(n-i)-1)//2 for i in range(3)]
 return (comb(N,2)*e,comb(N,3)*f)
def m(p):
 return tuple(sum(comb(x,k) for x in p) for k in (2,3))
def plus(*lst):return tuple(map(sum,zip(*lst)))
def minus(A,B):return tuple(a-b for a,b in zip(A,B))
def profiles(N,r):
 return [(i,j,N-i-j) for i in range((N+2)//3,r+1) for j in range((N-i+1)//2,i+1) if i+j<=N]
def D(p,l=5):
 m0=sum(p)//3
 return sum((x-m0)**2*(x-m0+l) for x in p)
def Z(p):
 return int((p[0]-p[1])%3==0)
def getbad(p,q,M):
 if p not in [P,Q] or q not in [P,Q]:return False
 a,b=M[0][:2];c,d=M[1][:2]
 if p==Q and q==P:p,q,b,c=q,p,c,b
 s=('P' if p==P else 'Q')+('P' if q==P else 'Q')
 return (s,canon(s,a,b,c,d)) in bad
def matrices(p,L=20,r=42):
 for A,B,C in product(*(profiles(i,L) for i in p)):
  if A[2]+B[0]+C[0]<sum(p)-2*r:continue
  for b,c in product(set(permutations(B)),set(permutations(C))):
   M=(A,b,c)
   os=tuple([sort(map(sum,zip(*M)))]+others(M))
   if max(os)[0]>r or sum(i>40 for q in (p,*os) for i in q)>1:continue
   yield M,os
def isbad(p,M,os):
 if p not in [P,Q]:return False
 for h,q in enumerate(os):
  if q not in [P,Q]:continue
  T=[[M[i][(j+h*i)%3] for i in range(3)] for j in range(3)]
  if getbad(p,q,list(zip(*sorted(T,key=sum,reverse=True)))):return True
 return False
def gen(p):
 dat={}
 for M,os in matrices(p):
  if isbad(p,M,os):continue
  k=tuple(sorted(map(sort,M[:2])))+(sort(M[2]),) if p[0]==p[1] else tuple(map(sort,M))
  dat[k,sort(os)]=M
 return dat
def Aeq(p,dat):
 yield 121,[1 for k in dat]
 for i,v in enumerate(p):
  for j,w in enumerate(moments(5,v)):
   if i==1 and p[0]==p[1]:continue
   yield w*(1+(i==0 and p[0]==p[1])),[m(k[i])[j]+(i==0 and p[0]==p[1])*m(k[1])[j] for k,os in dat]
 yield 21318-sum((x-34)**2 for x in p),[sum((x-34)**2 for q in os for x in q) for k,os in dat]
def solve(p):
 start=perf_counter()
 dat=gen(p)
 print('gen',p,len(dat),perf_counter()-start)
 rhs,A=zip(*Aeq(p,dat))
 c=[sum(map(D,os)) for k,os in dat]
 e=[int(os[0][0]>40) for k,os in dat]
 z=[sum(map(Z,os)) for k,os in dat]
 for zz in ([121,364] if p==P else [121]):
  res=linprog(c,[e],[1],A_eq=(*A,z),b_eq=(*rhs,zz-Z(p)))
  print(zz,res.fun,'target',-3060-D(p))
  if res.success:
   print(res.eqlin.marginals,res.ineqlin.marginals)
   for v,k in zip(res.x,dat):
    if v>1e-6:print(round(v,3),*k)
if __name__=='__main__':
 solve(P)
 solve(Q)
