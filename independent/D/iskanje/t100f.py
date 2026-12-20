from dlp import *
import sys
def cost(p):
 return D(p,12)
def ss(p):return sum((x-88)**2 for x in p)
def mat7(r,s,kind,R,S,ratio=None,skip=[],f='q7'):
 W=np.full((115,115),10**9,dtype='i')
 for q in profiles(264,R):
  if q in skip or sum(q[:2])>R+S or (ratio and cost(q)*ss(ratio)<cost(ratio)*ss(q)): continue
  W[q[0],q[1]]=cost(q)
 W.tofile(f+'w')
 subprocess.check_call(['./lokal7.exe',str(r),str(s),str(R),str(S),kind,f,f+'w'])
 M=np.fromfile(f,dtype='uint8').reshape(-1,6,3)
 return W,M
def spec7(p,kind,A):
 v=A.astype('i')
 a,b,c=v.T
 eq=[];ine=[]
 for x,y in zip(vec(v),vals(p,6)):eq.append((x,y))
 if kind=='D':ine.append(((a>=42).astype('i'),1))
 if kind in 'HT':
  e=int(kind=='T');d=112-p+e
  sp=(c<=22+e).astype('i')
  assert np.all((c>22+e)==(b<=36+e)) if p>105 else True
  # ordinary: c>=36-d, unique if d<14-e 
  # preizkus
  eq.append((sp,56))
  u=((45-a)**2+(45-b)**2+2*(22-c)**2)*sp
  ine.append((u,45*d+22*d*d+76-26*d))
  ine.append((-u, -(45*(d-1)+22*(d-1)**2)))
  ine.extend([(sp*c,11*p+9),(-sp*c,-11*p)])
  return eq,ine
  sm=((45-a)**2+(45-b)**2+(22-c)**2)*sp
  ine.append((sm,36*d+20*d*d+e*(56-22*d)))
  ine.append((-sm,-(36*d+20*d*d-9*d+e*(56-40*d))))
  sq=((22-c)**2)*sp
  ine.append((sq,18*d+2*d*d+e*(20-4*d)))
  ine.append((-sq,-(9*d+2*d*d+e*(20-10*d))))
  ine.append((sq+sm,45*d+22*d*d+e*(76-26*d)))
  ine.append((-sq-sm,-(45*d+22*d*d+e*(76-50*d))))
 return eq,ine
def run7(r,s,k,R=0,S=0,rat=False,show=False,skip=[],targ=None,alter=None):
 t0=perf_counter()
 p=(r,s,264-r-s)
 if R==0:R=r
 if S==0:S=R
 print(p,k,R,S,rat,end=' ')
 W,M=mat7(r,s,k,R,S,p if rat else None,skip)
 n=len(M)
 if not n:print('empty');return
 obj=W[M[:,3:,0],M[:,3:,1]].sum(1)
 target=50424-cost(p) if targ is None else targ
 if alter is not None:obj=alter(M,obj)
 M[:,:3,::-1].sort(axis=-1)
 eq=[(np.ones(n),364)];ine=[]
 for i,h in enumerate(k+'U'):
  e,u=spec7(p[i],h,M[:,i])
  if i==1 and k[0]==k[1] and r==s:
   for zz,z in [(e,eq),(u,ine)]:
    for j,(xx,yy) in enumerate(zz):
     j0=len(z)-len(zz)+j
     z[j0]=(z[j0][0]+xx,z[j0][1]+yy)
  else:eq+=e;ine+=u
 A,rhs=zip(*eq,*ine);rhs=np.array(rhs)
 A=np.array(A,dtype='d')
 idx=np.random.default_rng(42).integers(n,size=600)
 for it in range(120):
  res=linprog(-rhs,A[:,idx].T,obj[idx],bounds=[(-100000.,100000.)]*len(eq)+[(-100000.,0.)]*len(ine))
  if res.x is None:print(res.message);return
  err=res.x@A-obj;mx=err.max()
  if mx<=1e-4 or (-res.fun-364*mx>target and not show):break
  new=np.argpartition(err,-min(n,60))[-60:]
  idx=np.unique(np.r_[idx,new[err[new]>1e-5]])
 print(n,it,round(-res.fun-364*mx,2),'target',target,'OK' if -res.fun-364*mx>target else '???',round(perf_counter()-t0,2))
 if show:
  print(res.x)
  for v,i in zip(-res.ineqlin.marginals,idx):
   if v>1e-7:print(round(v,3),M[i].tolist(),obj[i])
 return -res.fun-364*mx-target,res.x
if __name__=='__main__':
 for r in range(112,100,-1):
  run7(r,r,'HH',show=r in [102,106,112])
 for r in [101,102,103]:
  run7(r,r,'TT')
  run7(r,r,'TH')
 for r,s in [(112,101),(106,101),(103,101),(102,100),(102,101),(101,101),(101,100),(100,100)]:
  run7(r,s,'HD')



