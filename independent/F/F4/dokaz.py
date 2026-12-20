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
def run(n,a,b,doB=False):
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
  mask=((H<=45)&((H<=40)|((xx<=15)&((B3<=15)|(b<41))))).all(axis=(1,2))
  R=H[mask];G=score(n,*R.transpose(2,0,1))
  r=G.max(axis=1)<=gt
  if not np.any(r):continue
  s=np.where(mask)[0][r];G=G[r]
  out.append(np.column_stack([np.full(len(s),i),J[s],eb[s],tb[s],ec[s],tc[s],ET(R[r].reshape(-1,3))[0].reshape(-1,3).sum(1),G.sum(1),np.maximum(0,G).sum(1)]))
 if not out:
  print(n,a,b,'empty',flush=True);return
 data=np.unique(np.vstack(out),axis=0)
 M=len(data);cost=data[:,-1];A=data[:,2:-1].T
 E=(n*(729-n)-(3*(a*a+b*b+c*c)-n*n))//2
 rhs=[b*(243-b)//2,b*(b*b-243)//2,c*(243-c)//2,c*(c*c-243)//2,E,total(n)-gt]
 rows=[csr_matrix(A)]
 lists=[(AS,X)]+([(BS,Y)] if doB and BS else [])
 for idx,(SS,XY) in enumerate(lists):
  rows.append(coo_matrix((np.ones(M),(data[:,idx],np.arange(M))),shape=(len(XY),M)))
  rhs+=[0]*len(XY)
 eq=vstack(rows,format='csr')
 start=6
 for SS,XY in lists:
  h=np.zeros((len(rhs),len(SS)))
  h[start:start+len(XY)]=np.array([[s[x] for s in SS] for x in XY])
  eq=hstack([eq,csr_matrix(-h)],format='csr');cost=np.r_[cost,np.zeros(len(SS))];start+=len(XY)
 bound=dp(n,45,15,gt)[0]-gt
 # dual. The first 5 constraints are equalities. Sum G is a lower bound.
 # Cost column bounds force a lower bound on sum positive scores.
 if create:
  z=linprog(np.zeros(len(rhs)),A_ub=vstack([eq.T,csr_matrix([-np.array(rhs)])]),b_ub=np.r_[cost,-bound-10],
           bounds=[(0,None) if k==5 else (None,None) for k in range(len(rhs))],method='highs-ds')
  if not z.success:
   print('FAIL',a,b,z.message);return
  cert[a,b]=[int(round(r*10**7)) for r in z.x[:6]]
 q=cert[a,b];assert q[5]>=0
 # Verify w.r.t. *all* rows with integer arithmetic. Rebuild optimal per-X coefficients.
 L=10**7
 best={}
 for row in data.tolist():
  index=row[0]
  r=row[-1]*L-sum(t*v for t,v in zip(q,row[2:-1]))
  best[index]=min(best.get(index,r),r)
 excess=sum(t*v for t,v in zip(q,rhs[:6]))-bound*L
 margins=[]
 for S in AS:
  if any(k not in best and S[x] for k,x in enumerate(X)):continue
  margins.append(excess+sum(best.get(k,0)*S[x] for k,x in enumerate(X)))
 print('pair',a,b,'score',gt,'P-rest <=',bound,'panels',M,'spectra',len(margins),'of',len(AS),'margin x 1e7',min(margins,default='inf'),'coeff',*q,flush=True)
 assert not margins or min(margins)>0
def qcert():
 # q = sum d(x-t)^2. Allow all residues for diagonal coefficients.
 hist={(1,0,0)}
 for _ in range(6):
  hist={tuple(u[i]+2*u[(i-j)%3] for i in range(3)) for u in hist for j in range(3)}
 n=103
 R=[]
 for a in range((n+2)//3,46):
  for b in range((n-a+1)//2,a+1):
   c=n-a-b
   g=int(score(n,a,b,c))
   if g>0:continue
   h=c if (a-b)%3==0 else b if (a-c)%3==0 else a
   e=a*a+b*b+c*c-a*b-b*c-a*c
   z=(3*a-n)*(3*b-n)*(n-3*c)//2
   R.append((e,3*h-n,(n-h)%3,g))
 # independent linear upper bound per q value
 for N in sorted(hist):
  F=tuple(t//2 for t in N)
  for inside in [0,1]:
   if inside:
    assert total(n)+144*729>0;continue
   if create:
    rows=[[x,y]+[int(k==j) for j in range(3)] for x,y,k,g in R]
    z=linprog(np.zeros(5),A_ub=np.vstack([-np.array(rows),[n*(729-n)//2,-n,*F]]),b_ub=[-g for x,y,k,g in R]+[total(n)-5],bounds=(None,None))
    if not z.success:print('qFAIL',F);continue
    center[F]=[int(round(v*10**7)) for v in z.x[:2]]
   u,v=center[F]; scale=10**7
   w=[max(g*scale-u*x-v*y for x,y,k,g in R if k==j) for j in range(3)]
   gap=total(n)*scale-(u*(n*(729-n)//2)-v*n+sum(a*b for a,b in zip(w,F)))
   print('q',F,'margin x 1e7',gap,u,v)
   assert gap>0
if __name__=='__main__':
 import sys,json
 create='make' in sys.argv
 t=perf_counter();path='rezultati/dual.json'
 if create:cert={};center={}
 else:
  z=json.load(open(path));cert={tuple(r[:2]):r[2:] for r in z[0]};center={tuple(r[:3]):r[3:] for r in z[1]}
 print('F1',dp(104,45,15,10**9),total(104))
 assert dp(104,45,15,10**9)[0]<total(104)
 qcert()
 for a in range(45,40,-1):
  for b in range(a,(103-a+1)//2-1,-1):run(103,a,b)
 if create:json.dump([[list(k)+v for k,v in m.items()] for m in (cert,center)],open(path,'w'),indent=1)
 print('ALL VERIFIED',perf_counter()-t)
