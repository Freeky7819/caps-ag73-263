import numpy as np
from itertools import permutations
from collections import Counter
def read(n):
 return [Counter((v//100,v%100,n-v//100-v%100) for v in map(int,s.split())) for s in open('rezultati/s%d.txt'%n)]

def score(n,a,b,c):
 e=a*a+b*b+c*c-a*b-b*c-a*c
 z=(3*a-n)*(3*b-n)*(n-3*c)//2
 h=np.where((a-b)%3==0,c,np.where((a-c)%3==0,b,a))
 if n==104:return z-15*e+9*(3*h-n)+32
 if n==103:return 16*z-255*e+144*(3*h-n)-17
def total(n):
 E=n*(729-n)//2;Z=(n**3-729*n)//2
 return Z-15*E-9*n+32*364 if n==104 else 16*Z-255*E-144*n-17*364
def dp(n,top,p):
 P={}
 for a in range((n+2)//3,top+1):
  for b in range((n-a+1)//2,a+1):
   g=int(score(n,a,b,n-a-b))
   if g<=0:continue
   assert a>=41
   k=1+(b>=41)
   r=(k,a+b*(k-1))
   P[r]=max(P.get(r,(0,0,0)),(g,a,b))
 Q={(0,0,0):(0,[])}
 for (k,h),(g,a,b) in sorted(P.items(),key=lambda z:z[1],reverse=True):
  for (m,s,z),(v,w) in list(Q.items()):
   i=0
   while True:
    i+=1;m1=m+i*k;s1=s+i*h;z1=z+i*k*(k-1)
    j,r=divmod(s1,n)
    if n*j*(j-1)+2*j*r>p*(m1*(m1-1)-z1):break
    u=(m1,s1,z1)
    if v+i*g>Q.get(u,(0,[]))[0]:Q[u]=(v+i*g,w+[(i,a,b)])
 return max(Q.values())
def calc(n,h,R,D,upper,adj=0):
 A=read(h);vals=set().union(*A)
 scores={}
 for a,b,c in vals:
  # three rows with fixed sums, each column is a profile
  ii,jj=np.indices((46,46));i=ii.ravel();j=jj.ravel()
  def row(r):
   bound=upper if r>=D else h
   k=n+3*r-h-i-j
   mask=(k>=0)&(k<=bound)&(i<=bound)&(j<=bound)
   return np.array([i[mask],j[mask],k[mask]])
  x=row(a);y=row(b)
  X=x[:,None,:];Y=y[:,:,None];Z=n-X-Y
  ok=(Z<=(upper if c>=D else h)).all(axis=0)
  e=X*X+Y*Y+Z*Z-X*Y-Y*Z-X*Z
  v=score(n,X,Y,Z)
  val=np.minimum(v,0).sum(axis=0)
  scores[a,b,c]=int(val[ok].max(initial=-99999999))
 res=[sum(scores[x]*k for x,k in d.items()) for d in A]
 return max(res),min(res),scores

if __name__=='__main__':
 for n in (103,104):
  print(n,total(n))
  for h in range(41,46):
   G,w=dp(n,h,15)
   for hi in (40,39):
    loss,_,z=calc(n,h,0,16,hi)
    print(n,h,hi,G,w,int(loss),'gap',G+loss-total(n))
