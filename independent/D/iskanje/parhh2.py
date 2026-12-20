from parhh import *
def aug2(h,d):
 J,_,_=model(h)
 C,E,b,I,R=aug(h,d)
 for v in range(10,21):
  if v>h:continue
  # double count incidences and their pairs among j>=v
  # m*v*(m*v/h - 1) <= 8m(m-1)
  if v*v>8*h:
   I.append([int(J[i][0]==0 and J[i][1]>=v) for i,u in C]);R.append(h*(v-8)//(v*v-8*h))
 for a0 in range(11,20):
  c=[max(0,J[i][1]-a0) if J[i][0]==0 else 0 for i,u in C]
  I.append(c)
  vals=[0]
  for m in range(1,309):
   from math import isqrt
   t=min(20*m,(h+isqrt(h*h+32*h*m*(m-1)))//2)
   if t<=m*a0:break
   if not t:break
   vals.append(t-m*a0)
  R.append(max(vals))
 return C,E,b,I,R
if __name__=='__main__':
 for d in range(2,6):
  worst=[]
  for h in range(57):
   C,E,b,I,R=aug2(h,d)
   r=linprog([-u for i,u in C],I,R,E,b)
   if r.success:worst.append((round(-r.fun,3)+int(2*h<=d)+d,h))
  print(d,sorted(worst)[-8:])

