def prof(n):
 for a in range((n+2)//3,46):
  for b in range((n-a+1)//2,a+1):
   c=n-a-b
   e=a*a+b*b+c*c-a*b-b*c-a*c
   g=(3*a-n)*(3*b-n)*(n-3*c)//2-(117-n)*e
   yield a,b,c,g
def dp(n,cent=False,top=(45,45),p=15,bonus=0):
 P={}
 for a,b,c,g in prof(n):
  if (a,b) in blocked or (cent and (a-b)%3):continue
  if (a-b)%3:g+=bonus
  if g<=0:continue
  assert a>=40
  k=1+(b>=40)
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


blocked={(45,45),(45,44),(44,44),(43,43)}
for i in [None,(42,42),(45,42),(44,41),(43,40),(45,39)]:
 if i:blocked.add(i)
 print('blocked',sorted(blocked),dp(102,True),dp(102,False,bonus=45))
