from precno2 import read
from meje import prof
import itertools
gain={(a,b,c):g for a,b,c,g in prof(102)}
def cost(A,B,c):
 a=sum(A);b=sum(B)
 for Y in (B,B[::-1]):
  bound=[min(((39 if max(A[i],Y[j])>=16 else 45)-A[i]-Y[j]) for i in range(3) for j in range(3) if (i+j+k)%3==0) for k in range(3)]
  if sum(bound)<c:continue
  t=[sum(A[i]*Y[(-i-k)%3] for i in range(3)) for k in range(3)]
  for x in range(min(c,bound[0])+1):
   for y in range(max(0,c-x-bound[2]),min(c-x,bound[1])+1):
    z=c-x-y;Z=(x,y,z)
    q=[tuple(sorted([A[i]+Y[(i+j)%3]+Z[(i-j)%3] for i in range(3)],reverse=True)) for j in range(3)]
    if any((u-v)%3 for u,v,w in q):continue
    loss=sum(max(-gain[r],0) for r in q)
    e=x*x+y*y+z*z-x*y-y*z-x*z
    yield loss,e,a*b*c-3*(t[0]*x+t[1]*y+t[2]*z)
def estimate(a,b):
 As=read(a);Bs=read(b) if b>=40 else [{(x,y,b-x-y):1 for x in range(13,21) for y in range((b-x+1)//2,x+1) if b>=x+y}]
 c=102-a-b
 vals={x:[r for y in set().union(*Bs) for r in cost(x,y,c)] for x in set().union(*As)}
 for w in [0,1,2,4,8,16]:
  m={x:min([l-w*z for l,e,z in v],default=10**8) for x,v in vals.items()}
  t=min(sum(k*m[x] for x,k in d.items()) for d in As)+w*a*b*c
  print(a,b,c,'w',w,'loss>=',t,'values',m if w==0 else '')
if __name__=='__main__':
 for a,b in [(45,45),(44,44),(43,43),(42,42),(45,42),(45,39),(44,41),(43,40)]:estimate(a,b)
