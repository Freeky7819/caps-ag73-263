from hh2 import *
def aug(h,d):
 J,A,b=model(h)
 v=[16+4*a+3*j-h for a,j in J]
 mask=[min(2,int(0<=q<=d)*2) if a<2 else 0 for (a,j),q in zip(J,v)]
 C=[(i,u) for i in range(len(J)) for u in range(mask[i]+1)]
 E=[[row[i] for i,u in C] for row in A]
 I=[[int(u==2)*max(0,2*v[i]-d) for i,u in C]]
 R=[10*d]
 return C,E,b,I,R
if __name__=='__main__':
 for d in range(9):
  worst=[]
  for h in range(57):
   C,E,b,I,R=aug(h,d)
   r=linprog([-u for i,u in C],I,R,E,b)
   if r.success:worst.append((round(-r.fun,3)+int(2*h<=d)+d,h))
  print(d,sorted(worst)[-6:])
