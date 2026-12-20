import numpy as np
from itertools import permutations
from collections import Counter
def read(n):
 return [Counter((v//100,v%100,n-v//100-v%100) for v in map(int,s.split())) for s in open('rezultati/s%d.txt'%n)]

def score(n,a,b,c):
 e=a*a+b*b+c*c-a*b-b*c-a*c
 z=(3*a-n)*(3*b-n)*(n-3*c)//2
 h=np.where((a-b)%3==0,c,np.where((a-c)%3==0,b,a))
 if n==102:return z-15*e
 if n==104:return z-15*e+9*(3*h-n)+32
 if n==103:return 16*z-255*e+144*(3*h-n)-17
def total(n):
 E=n*(729-n)//2;Z=(n**3-729*n)//2
 if n==102:return Z-15*E
 return Z-15*E-9*n+32*364 if n==104 else 16*Z-255*E-144*n-17*364
def dp(n,top,p,gt):
 P={}
 for a in range((n+2)//3,top+1):
  for b in range((n-a+1)//2,a+1):
   g=int(score(n,a,b,n-a-b))
   if g<=0 or g>gt:continue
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

from scipy.optimize import linprog
from scipy.sparse import hstack,vstack,csr_matrix,coo_matrix
from itertools import product
from time import perf_counter
def types(h):
 if h>=40:
  ss=read(h);return sorted(set().union(*ss)),ss
 return [(x,y,h-x-y) for x in range(21) for y in range(x+1) if 0<=h-x-y<=y],[]
def ET(x):
 a,b,c=x.T;n=a+b+c
 return (a*a+b*b+c*c-a*b-b*c-a*c,(3*a-n)*(3*b-n)*(n-3*c)//2)
def run(n,a,b,doB=False,cen=False,m=40,which=0):
 gt=int(score(n,a,b,n-a-b))
 if gt<=0:return
 tm=perf_counter();X,AS=types(a);Y,BS=types(b);c=n-a-b
 Z=[(i,j,c-i-j) for i in range(21) for j in range(21) if 0<=c-i-j<=20]
 w=np.array([list(u)+list(v)+[j] for j,y in enumerate(Y) for u in (y,y[::-1]) for v in Z])
 B=w[:,:3];C=w[:,3:6];J=w[:,6];idx=np.arange(3)
 B3=B[:,(idx[:,None]+idx[None,:])%3];C3=C[:,(idx[None,:]-idx[:,None])%3]
 eb,tb=ET(B);ec,tc=ET(C);out=[]
 for i,x in enumerate(X):
  xx=np.array(x)
  H=B3+C3+xx
  mask=(H<=m).all(axis=(1,2))
  if cen:mask &= ((H[:,:,0]-H[:,:,1])%3==0).all(axis=1)
  rich=(H==40)
  d=(np.broadcast_to(xx,H.shape)>=16);e=B3>=16
  both=rich.sum(2)>=2
  if which==0:bad=(rich & (d|e)).any(2)&both
  if which==1:bad=(rich & d & e).any(2)&both
  if which==2:bad=(rich & d & e).any(2)
  if which==3:bad=(rich & d & e & ((xx>=17)|(B3>=17))).any(2)
  if which==4:bad=(rich & (d|e)).any(2) & (rich & (d|e)).sum(2).astype(bool) & ((rich & (d|e)).sum(2)>=2)
  if which==5:bad=(rich & ((xx>=17)|(B3>=17))).any(2)&both
  if which==6:bad=(rich & ((xx>=18)|(B3>=18))).any(2)&both
  if which==7:bad=(rich & ((xx>=19)|(B3>=19))).any(2)
  if which==8:bad=(rich & ((xx>=18)|(B3>=18))).any(2)
  mask &= ~bad.any(axis=1)
  R=H[mask];G=score(n,*R.transpose(2,0,1))
  r=G.max(axis=1)<=gt
  if not np.any(r):continue
  s=np.where(mask)[0][r];G=G[r]
  out.append(np.column_stack([np.full(len(s),i),J[s],eb[s],tb[s],ec[s],tc[s],ET(R[r].reshape(-1,3))[0].reshape(-1,3).sum(1),G.sum(1),((R[r,:,0]-R[r,:,1])%3!=0).sum(1),np.maximum(0,G).sum(1)]))
 if not out:
  print(n,a,b,'empty',flush=True);return
 data=np.unique(np.vstack(out),axis=0)
 M=len(data);cost=data[:,-1];A=data[:,2:-1].T
 E=(n*(729-n)-(3*(a*a+b*b+c*c)-n*n))//2
 rhs=[b*(243-b)//2,b*(b*b-243)//2,c*(243-c)//2,c*(c*c-243)//2,E,total(n)-gt,0 if cen else 243]
 rows=[csr_matrix(A)]
 lists=[(AS,X)]+([(BS,Y)] if doB and BS else [])
 for idx,(SS,XY) in enumerate(lists):
  rows.append(coo_matrix((np.ones(M),(data[:,idx],np.arange(M))),shape=(len(XY),M)))
  rhs+=[0]*len(XY)
 eq=vstack(rows,format='csr')
 start=7
 for SS,XY in lists:
  h=np.zeros((len(rhs),len(SS)))
  h[start:start+len(XY)]=np.array([[s[x] for s in SS] for x in XY])
  eq=hstack([eq,csr_matrix(-h)],format='csr');cost=np.r_[cost,np.zeros(len(SS))];start+=len(XY)
 z=linprog(cost,A_eq=eq,b_eq=rhs,method='highs-ds')
 bound=10**9
 if False:
  print('nonzero',[(k,round(float(z.x[M+k]),2)) for k in range(len(AS)) if z.x[M+k]>0.00001],flush=True)
 print(which,n,a,b,cen,'B=',doB,'size',M,'status',z.status,'min',round(z.fun) if z.success else '-', 'bound',bound,'pass',z.status==2 or (z.success and z.fun>bound+0.5),'time',round(perf_counter()-tm,3),flush=True)



if __name__=='__main__':
 for k in range(9):
  for cen in (True,False):run(102,40,40,True,cen,40,k)
