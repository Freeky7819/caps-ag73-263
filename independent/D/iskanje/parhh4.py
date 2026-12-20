from parhh2 import *
def aug3(h,d,e,m):
 J,A,b=model(h)
 C,E,b,I,R=aug2(h,d)
 R[0]=10*(d-e)
 I=I[:1];R=R[:1]
 # strongest upper bound when at least one j=m in the outside class
 ok=[]
 for l,(i,u) in enumerate(C):
  a,j=J[i];z=16+4*a+3*j-h
  if not a and j>m:continue
  if u==2 and 2*z>2*d-e:continue
  ok.append(l)
 if m:
  I.append([-int(J[i]==(0,m)) for i,u in C]);R.append(-1)
 I.append([int(J[i][0]==0 and J[i][1]>h+8-m) for i,u in C]);R.append(1)
 return [C[l] for l in ok],np.array(E)[:,ok],b,np.array(I)[:,ok],R
if __name__=='__main__':
 for d in [5]:
  worst=[]
  for h in range(14,43):
   for e in range(d+1):
    C,E,b,I,R=aug2(h,d);R[0]=10*(d-e)
    r=linprog([-u for i,u in C],I,R,E,b)
    if not r.success or -r.fun+e<40+d-1e-5:continue
    for m in range(9,21):
     C,E,b,I,R=aug3(h,d,e,m)
     r=linprog([-u for i,u in C],I,R,E,b)
     if r.success:worst.append((round(-r.fun,3)+int(2*h<=d)+e,h,e,m))
  print(d,sorted(worst)[-8:])

