from a import *
def D(p,m=34,l=5):
 return sum((x-m)**2*(x-m+l) for x in p)
for s,v in sorted(bad):
 M=make(P if s[0]=='P' else Q,P if s[1]=='P' else Q,*v)
 h=others(M)
 print(s,*v,*M[2],*h,sum(map(D,h)))
