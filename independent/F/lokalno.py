import numpy as np
from itertools import permutations
from collections import Counter
def read(n):
 return [Counter((v//100,v%100,n-v//100-v%100) for v in map(int,s.split())) for s in open('rezultati/s%d.txt'%n)]
def cost(n,a,b,R):
 c=n-a-b;e=a*a+b*b+c*c-a*b-b*c-a*c
 return (3*a-n)*(3*b-n)*(n-3*c)//2-R*e
def calc(n,h,R,D,upper,adj=0):
 A=read(h);vals=set().union(*A)
 scores={}
 for a,b,c in vals:
  # three rows with fixed sums, each column is a profile
  ii,jj=np.indices((46,46));i=ii.ravel();j=jj.ravel()
  def row(r):
   bound=upper if r>=D else 45
   k=n+3*r-h-i-j
   mask=(k>=0)&(k<=bound)&(i<=bound)&(j<=bound)
   return np.array([i[mask],j[mask],k[mask]])
  x=row(a);y=row(b)
  X=x[:,None,:];Y=y[:,:,None];Z=n-X-Y
  ok=(Z<=(upper if c>=D else 45)).all(axis=0)
  e=X*X+Y*Y+Z*Z-X*Y-Y*Z-X*Z
  v=cost(n,X,Y,R)+adj*((3*40-n)**2-e)
  val=np.minimum(v,0).sum(axis=0)
  scores[a,b,c]=int(val[ok].max(initial=-99999999))
 res=[sum(scores[x]*k for x,k in d.items()) for d in A]
 return max(res),min(res),scores
if __name__=='__main__':
 for n in (104,103,102):
  R=120-n;adj=1/16 if n==104 else 0
  req=(n**3-729*n-R*n*(729-n))//2+adj*(R**2*364-n*(729-n)//2)
  print(n,req)
  for h in range(45,39,-1):
   for limit in ((40,39) if h>=41 else (40,)):
    x,y,v=calc(n,h,R,16,limit,adj)
    print(h,limit,x,y,sorted(v.items())[:5])
