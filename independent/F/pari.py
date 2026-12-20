def make(n):
 r=117-n
 req=(n**3-729*n-r*n*(729-n))//2
 P={}
 for a in range(40,46):
  for b in range((n-a+1)//2,a+1):
   c=n-a-b
   e=a*a+b*b+c*c-a*b-b*c-a*c
   g=(3*a-n)*(3*b-n)*(n-3*c)//2-r*e
   if g>0:
    k=1+(b>=40)
    p=(k,a+b*(k-1))
    P[p]=max(P.get(p,(0,0,0)),(g,a,b))
 return req,P
def check(n,d,top=45):
 req,P=make(n)
 Q={(0,0,0):(0,[])};rec=0
 for (k,h),(g,a,b) in sorted(P.items(),reverse=True):
  if a>top:continue
  for (m,s,z),(v,w) in list(Q.items()):
   i=0
   while True:
    i+=1;m1=m+i*k;s1=s+i*h;z1=z+i*k*(k-1)
    if s1*s1>n*(s1+d*(m1*(m1-1)-z1)):break
    u=(m1,s1,z1)
    if v+i*g>Q.get(u,(0,[]))[0]:Q[u]=(v+i*g,w+[(i,a,b)])
 v,w=max(Q.values())
 print('n',n,'d',d,'top',top,'req',req,'best',v,w,'states',len(Q))
 return Q
if __name__=='__main__':
 for n in (102,103,104):
  print(n,make(n))
  for d in (15,14):
   for a in range(40,46):check(n,d,a)
