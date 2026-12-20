from lokal import *
def sub(M,h,g):
 T=[[0]*3 for i in range(3)]
 for i in range(3):
  for j in range(3):
   a,b=[(j+l*i)%3 if l<3 else i for l in [h,g]]
   T[a][b]=M[i][j]
 return list(zip(*sorted(zip(*sorted(T,key=sum,reverse=True)),key=sum,reverse=True)))
def key(M,h,g):
 T=sub(M,h,g)
 p=tuple(map(sum,T));q=tuple(map(sum,zip(*T)))
 if p<q:p,q,T=q,p,list(zip(*T))
 if q not in [P,Q] or p not in [P,Q]:return
 s=('P' if p==P else 'Q')+('P' if q==P else 'Q')
 return s, canon(s,*T[0][:2],*T[1][:2]), T[2][2]
from itertools import combinations
def okM():
 se=set()
 for s,p,q in [('PP',P,P),('PQ',P,Q),('QQ',Q,Q)]:
  for v in product(range(7,21),repeat=4):
   if v!=canon(s,*v):continue
   M=make(p,q,*v)
   if min(map(min,M))<0 or max(map(max,M))>20:continue
   o=others(M)
   w=sort(j for i in o for j in i)
   if w[0]>42 or w[1]>40:continue
   ks=sort(j for h,g in combinations(range(4),2) if (j:=key(M,h,g)))
   if ks in se:continue
   se.add(ks)
   yield ks,sort([p,q]+o)
if __name__=='__main__':
 for ks,os in okM():
  if any(k[:2] in bad for k in ks):continue
  if len(ks)>=3 or (ks[0][2]>=4 and sum(map(D,os))<=-170):print(sum(map(D,os)),os,ks)
