from lokal import *
from scipy.sparse import coo_matrix, csr_matrix, vstack, hstack
from dlp import vals
from itertools import combinations
def form(z,exception=1,num=None):
 t0=perf_counter()
 G=np.fromfile('z%d.dat'%z,dtype='uint8').reshape(-1,9).astype('i')
 if not exception:G=G[G[:,:3].sum(1)<=40]
 I,J=np.indices((3,3)).reshape(2,9)
 Dirs=np.array([I,J,(J+I)%3,(J-I)%3])
 R=G@(Dirs[:,:,None]==np.arange(3)).reshape(12,9).T if False else (G@(Dirs[:,None,:]==np.arange(3)[None,:,None]).reshape(12,9).T.astype('i')).reshape(-1,4,3)
 ps=[p for p in profiles(102,40+2*exception) if (not z or Z(p)) and p[1]<=40]
 def addrs(p):return (p[...,0]-34)*20+(p[...,1]-30)
 lookup=np.full(200,-1)
 lookup[addrs(np.array(ps))]=np.arange(len(ps))
 tags=lookup[addrs(np.sort(R,axis=-1)[:,:,::-1])]
 assert tags.min()>=0 and np.all(np.sort(R,axis=-1)[:,:,::-1]==np.array(ps)[tags])
 n=len(G)
 B=[];names=[];bounds=[]
 def add(name,W,sgn=False,each=True):
  if each:
   ss=np.arange(n).repeat(4);tt=tags.reshape(-1)
   A=coo_matrix((W.reshape(-1),(ss,tt)),shape=(n,len(ps))).tocsr()
   names.extend((name,p) for p in ps)
  else:
   A=csr_matrix(W.reshape(-1,1))
   names.append((name,None))
  A.eliminate_zeros();B.append(A)
  bounds.extend(([0,1] if sgn else [-1,1]) for _ in range(A.shape[1]))
 def total(name,F,rhs,sgn=False):
  f=np.array([F(p) for p in ps])[tags]
  add(name,121*f.sum(1,keepdims=True)-120*f-rhs,sgn)
  add(name+'g',91*f.sum(1)-rhs,sgn,False)
 total('S2',lambda p:sum((x-34)**2 for x in p),21318)
 total('D',D,-3060)
 if exception:total('E',lambda p:int(p[0]>40),1,True)
 if not z:total('Z',Z,121)
 if num:
  for j in [1,2]:total('res%d'%j,lambda p:int(Z(p) and p[0]%3==j),num[j])
 for i in range(3):
  F=(R==np.array(ps)[tags][:,:,i,None])
  F&=(i==0)|(np.array(ps)[tags][:,:,i,None]!=np.array(ps)[tags][:,:,i-1,None])
  for j in [2,3]:
   v=np.array([vals(x,5)[j-2] for x in range(43)])
   W=((3*G[:,None,:]-np.take_along_axis(R,np.tile(Dirs[None,:,:],(n,1,1)),axis=2))**j).reshape(n,4,9)
   y=(W.reshape(-1,9)@(np.tile((Dirs[:,None,:]==np.arange(3)[None,:,None]),(1,1,1)).reshape(12,9).T.astype('i'))).reshape(-1,4,4,3)
   w=y[:,np.arange(4),np.arange(4),:]
   add('r%d_%d'%(i,j),((121*w-v[R])*F).sum(2))
 S=hstack(B,format='csr').astype('d')
 scale=np.maximum(1,abs(S).max(0).toarray()[0])
 S=S.multiply(1/scale).tocsr()
 k=[i for i,(l,p) in enumerate(names) if p is None or p in [P,Q,(35,34,33),(34,34,34),(39,39,24),(40,38,24),(36,33,33),(36,36,30),(42,40,20),(39,38,25),(36,34,32),(35,35,32),(36,35,31),(40,37,25),(38,38,26)]]
 S=S[:,k];bounds=np.array(bounds)[k];names=[names[i] for i in k];scale=scale[k]
 print('form',z,n,len(ps),S.shape,S.nnz,perf_counter()-t0)
 # Indices for the covariance matrix, one per unique nonredundant level
 ids={};idx=np.full((len(ps),43),-1)
 for i,p in enumerate(ps):
  for j in set(p) if p in [P,Q,(35,34,33),(34,34,34),(39,39,24),(40,38,24),(36,33,33),(36,36,30),(42,40,20),(39,38,25),(36,34,32),(35,35,32),(36,35,31),(40,37,25),(38,38,26)] else []:
   if p.count(j)==1 and (j!=p[1] or len(set(p))<3):
    idx[i,j]=len(ids);ids[len(ids)]=(p,j)
 return S,np.array(bounds),names,scale,(idx[tags[:,:,None],R],R,G,Dirs),ids,ps,tags
def cov(X,data,sel=None):
 H,R,G,Dirs=data
 if sel is not None:H,R,G=H[sel],R[sel],G[sel]
 # X weights of the individual levels 
 W=X[H]
 s=(W*R).sum(2)
 A=(102*(W*W*R).sum((1,2))-(s*s).sum(1))/121
 # contribution between distinct levels
 Z=W[:,np.arange(4)[:,None],Dirs]
 return A+102*((Z.sum(1)**2-(Z**2).sum(1))*G).sum(1)-s.sum(1)**2+(s*s).sum(1)
def gram(data,idx,y,b):
 H,R,G,Dirs=data
 H,R,G=H[idx],R[idx],G[idx]
 A=np.zeros((b+1,b+1))
 for f in range(4):
  for i in range(3):
   a=H[:,f,i];r=R[:,f,i]
   for j in range(3):
    v=H[:,f,j];s=R[:,f,j]
    np.add.at(A,(a,v),y*((102 if i==j else 0)-s)*r/121)
   for g in range(4):
    if g==f:continue
    for j in range(3):
     v=H[:,g,j]
     x=G[:,(Dirs[f]==i)&(Dirs[g]==j)].ravel()
     np.add.at(A,(a,v),y*(102*x-r*R[:,g,j]))
 return A[:b,:b]
def solve(z,ex=1,pr=0):
 t0=perf_counter()
 S,bounds,names,scale,data,ids,ps,tags=form(z,ex)
 n,k=S.shape;b=len(ids)
 keep=np.random.default_rng(42).integers(n,size=600)
 keep=np.unique(np.r_[keep,np.flatnonzero(data[1][:,0,0]<=37)[:500]])
 W=[];Y=[];sol=[];b1=len(ps)
 for it in range(40):
  for j in range(120):
   A=hstack((S[keep],csr_matrix(np.array([w[keep] for w in W]).T if W else (len(keep),0)),csr_matrix(-np.ones((len(keep),1)))),format='csr')
   res=linprog(np.r_[np.zeros(k+len(W)),-1],-A,np.zeros(len(keep)),bounds=np.vstack([bounds,np.tile([[0,1]],(len(W),1)),[[-10,1]]]).astype(float),method='highs-ds')
   if not res.success:print(res.message);return
   if -res.fun<1e-8: break
   cur=S@res.x[:k]
   for f,w in zip(res.x[k:-1],W):cur+=f*w
   if pr>1 or j%5==0:print(it,j,len(keep),round(-res.fun,6),round(cur.min(),6),round(perf_counter()-t0,2))
   if cur.min()>1e-7:
    print('SUCCESS',it,j,cur.min(),-res.fun,perf_counter()-t0)
    return res,sol,scale,names,ids,S
   # multiple directions per iteration
   stop=len(cur)//220*220
   badj=np.arange(0,stop,220)+cur[:stop].reshape(-1,220).argmin(1)
   badj=np.r_[cur.argmin(),badj[np.argpartition(cur[badj],min(260,len(badj)-1))[:260]]]
   badj=badj[cur[badj]<-res.fun]
   keep=np.unique(np.r_[keep[(A@res.x<1e-5) if j%5==4 else np.ones(len(keep),bool)],badj])
  y=-res.ineqlin.marginals
  old=keep.copy();act=y>1e-9;keep=keep[act];y=y[act]
  gram0=gram(data,keep,y,b)
  d,U=np.linalg.eigh(gram0)
  counts=np.bincount(tags[keep].ravel(),weights=y.repeat(4),minlength=len(ps))*91
  print('cut',it,len(keep),d[:5],perf_counter()-t0)
  if pr:print([(p,round(v,2)) for p,v in zip(ps,counts) if v>=0.05])
  H=tags[keep]; 
  Y=np.zeros((b1,b1))
  for i in range(4):
   for j in range(4):
    np.add.at(Y,(H[:,i],H[:,j]),y*(1 if i!=j else 1/121))
  G0=Y-4/121*np.outer(counts/364,counts)
  d0,U0=np.linalg.eigh(G0)
  print('pair',d0[:2])
  for i,di in enumerate(d0[:2]):
   if di>=-1e-6:break
   X=U0[:,i]-counts@U0[:,i]/364
   u=X[tags]
   w=-u.sum(1)**2+(120/121)*(u*u).sum(1)
   assert abs(w[keep]@y+di)<1e-5
   s=np.abs(w).max()
   W.append(w/s);sol.append(X/np.sqrt(s))
  if min(d)>=-1e-6 and min(d0)>=-1e-6:
   print('feasible');return
  for i,di in enumerate(d[:3]):
   if di>-1e-6:break
   X=np.r_[U[:,i],0.]
   w=-cov(X,data)
   assert abs(w[keep]@y+di)<1e-5
   s=np.abs(w).max()
   W.append(w/s);sol.append(X/np.sqrt(s))
  keep=old[-2000:]
if __name__=='__main__':
 import sys
 z,e=map(int,sys.argv[1:3])
 ans=solve(z,e)
 if ans:
  import pickle
  pickle.dump(ans[:-1],open('many%d%d.pkl'%(z,e),'wb'))


