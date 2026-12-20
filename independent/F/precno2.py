from collections import Counter
import itertools
from meje import prof
def read(n):
 return [Counter((v//100,v%100,n-v//100-v%100) for v in map(int,s.split())) for s in open('rezultati/s%d.txt'%n)]
def panel(A,B,c):
 a=sum(A);b=sum(B)
 for Y in (B,B[::-1]):
  bound=[min(((39 if max(A[i],Y[j])>=16 else 45)-A[i]-Y[j]) for i in range(3) for j in range(3) if (i+j+k)%3==0) for k in range(3)]
  if sum(bound)<c:continue
  t=[sum(A[i]*Y[(-i-k)%3] for i in range(3)) for k in range(3)]
  for x in range(min(c,bound[0])+1):
   for y in range(max(0,c-x-bound[2]),min(c-x,bound[1])+1):
    z=c-x-y
    e=x*x+y*y+z*z-x*y-y*z-x*z
    yield a*b*c-3*(t[0]*x+t[1]*y+t[2]*z),e
def estimate(a,b):
 As=read(a);Bs=read(b) if b>=40 else [{(x,y,b-x-y):1 for x in range(13,21) for y in range((b-x+1)//2,x+1) if b>=x+y}]
 c=102-a-b
 q=a*b*c
 vals={(x,y):list(panel(x,y,c)) for x in set().union(*As) for y in set().union(*Bs)}
 best=10**12
 for w in range(21):
  for v in range(-5,11):
   m={x:max([z-w*e-v*((3*sum(t*t for t in y)-b*b)//2) for (x1,y),r in vals.items() if x1==x for z,e in r],default=-10**8) for x in set().union(*As)}
   t=max(sum(k*m[x] for x,k in d.items()) for d in As)+w*(243-c)*c//2+v*(243-b)*b//2
   if t<best:best=t;arg=w,v
 print(a,b,c,'required',q,'ub',best,arg,'ok',q>best,flush=True)

estimate(45,39)
