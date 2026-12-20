from itertools import product, permutations
from collections import Counter
import math
P=(40,40,22)
Q=(40,39,23)
bad={(r[:2],tuple(map(int,r[3:].split()))) for r in open("mreze.txt")}
def sort(a):
 return tuple(sorted(a,reverse=True))
def make(p,q,a,b,c,d):
 return ((a,b,p[0]-a-b),(c,d,p[1]-c-d),(q[0]-a-c,q[1]-b-d,p[2]-q[0]-q[1]+a+b+c+d))
def others(M):
 return [sort(sum(M[k][(i+h*k)%3] for k in range(3)) for i in range(3)) for h in (1,2)]
def canon(s,a,b,c,d):
 w=[(a,b,c,d)]
 if s[0]=='P':w+=[(c,d,a,b)]
 if s[1]=='P':w+=[(b,a,d,c) for a,b,c,d in w]
 if s[0]==s[1]:w+=[(a,c,b,d) for a,b,c,d in w]
 return max(w)
if __name__=="__main__":
 for s,p,q in [('PP',P,P),('PQ',P,Q),('QQ',Q,Q)]:
  C=Counter()
  stats=Counter()
  for v in product(range(21),repeat=4):
   if v!=canon(s,*v):continue
   M=make(p,q,*v)
   if min(map(min,M))<0 or max(map(max,M))>20:continue
   o=others(M)
   w=sort(j for i in o for j in i)
   if w[0]>42 or w[1]>40:continue
   B=(s,v) in bad
   C[w[0]>40,B]+=1
   st=sort(sort(t) for t in (*M[:2],*list(zip(*M))[:2]))
   stats.update([(B,i) for i in st if w[0]<=40])
   if not B and w[0]<=40 and max(v)<=18:print(s,v,M[2][2],o)
  print(s,C)
  for t in sorted(set(i for b,i in stats)):
   print(t,stats[1,t],stats[0,t])
