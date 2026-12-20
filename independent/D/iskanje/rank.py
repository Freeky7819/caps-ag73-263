from lil import *
def ranks(n):
 for r in range(n+1):
  for eps in ((1,-1) if r else (1,)):
   h=3**(n-1);t=eps*3**(n-1-r//2)
   yield ((h-1)//2 if r%2 else (h+2*t-1)//2,(h+t)//2 if r%2 else (h-t)//2,(h-t)//2)
def mp(p,x):
 return int(Z(p) and p[0]%3==x)
def solve1(p=P):
 dat=getgen(p)
 k,os=zip(*dat); os=np.array(os)
 rhs,A=zip(*Aeq(p,dat))
 c=[sum(map(D,q)) for q in os]
 e=os[:,0,0]>40
 z=[sum(map(Z,q)) for q in os]
 obj=[-score(M,p,j,(1,0)) for (_,j),M in dat.items()]
 oc=[[(q==P) for q in j].count(True) for _,j in dat]
 w=np.array([os[:,:,0]%3==i for i in [0,1,2]]).sum(2)
 for f in [0,1]:
  for num in ranks(6):
   res=linprog(obj,[e],[f],A_eq=(*A,*w,c,z),b_eq=(*rhs,num[0],num[1]-1,num[2],-3060-D(p),363))
   if res.success:
    print(f,num,res.fun,round(res.x@oc,1))
    if res.fun<17.3:
     for v,K,sc in zip(res.x,dat,obj):
      if v>1e-6:print(round(v,3),*K,round(-sc,3))
if __name__=='__main__':solve1()
