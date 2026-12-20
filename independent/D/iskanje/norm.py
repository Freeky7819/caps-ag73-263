from rankmat import *
from scipy.sparse import eye,block_diag,csc_matrix
import clarabel as cl
import pickle
def pack(i,j):return np.maximum(i,j)*(np.maximum(i,j)+1)//2+np.minimum(i,j)
def covmat(data,which):
 H,R,G,Dirs=data
 n=len(G);b=len(which)
 trans=np.full(H.max()+2,-1);trans[which]=np.arange(b);H=trans[H]
 jj=[];ii=[];vv=[]
 for f in range(4):
  for i in range(3):
   a=H[:,f,i];r=R[:,f,i]
   for g in range(f,4):
    for j in range(i if f==g else 0,3):
     v=H[:,g,j]
     k=np.flatnonzero((a>=0)&(v>=0))
     if len(k)==0:continue
     x=G[k,np.flatnonzero((Dirs[f]==i)&(Dirs[g]==j))[0]] if f!=g else (r[k] if i==j else 0)
     s=(102*x-r[k]*R[k,g,j]).astype(float)
     if g==f:s/=121
     if g!=f or i!=j:s*=np.where(a[k]==v[k],2.,2**0.5)
     ii.append(k);jj.append(pack(a[k],v[k]));vv.append(s)
 A=coo_matrix((np.concatenate(vv),(np.concatenate(ii),np.concatenate(jj))),shape=(n,b*(b+1)//2)).tocsr()
 return A
def pairmat(tags,which):
 n=len(tags);b=len(which)+1
 trans=np.zeros(tags.max()+1,dtype='i');trans[which]=np.arange(1,b);T=trans[tags]
 jj=[];ii=[];vv=[]
 for f in range(4):
  for g in range(f,4):
   a=T[:,f];v=T[:,g]
   ii.append(np.arange(n,dtype='i'));jj.append(pack(a,v));vv.append(np.where(a==v,2.,2**0.5) if f!=g else np.full(n,1/121))
 return coo_matrix((np.concatenate(vv),(np.concatenate(ii),np.concatenate(jj))),shape=(n,b*(b+1)//2)).tocsr()
def unpack(x,b):
 i,j=np.triu_indices(b)
 A=np.zeros((b,b));A[i,j]=A[j,i]=x[pack(i,j)]/np.where(i==j,1.,2**.5)
 d,V=np.linalg.eigh(A)
 return (V*np.sqrt(np.maximum(d,0))).T
def trial(z,e,prs,pp,add=120,num=None):
 t0=perf_counter()
 S,bo,names,scale,data,ids,ps,tags=form(z,e,num)
 n,k=S.shape
 which=[j for j,(p,h) in ids.items() if p in prs];w2=[i for i,p in enumerate(ps) if p in pp]
 b=len(which);b2=len(w2)+1
 C=covmat(data,which)/1000;U=pairmat(tags,w2)/10
 print('dims',b,b2,C.nnz,U.nnz,perf_counter()-t0)
 l=C.shape[1];m=U.shape[1]
 A=hstack([-S,C,U,csr_matrix(np.ones((n,1)))],format='csr')
 del C,U
 B=eye(A.shape[1],format='csr')
 reg=vstack([B[:k],-B[:k],csr_matrix(B[k+pack(np.arange(b),np.arange(b))].sum(0)),csr_matrix(B[k+l+pack(np.arange(b2),np.arange(b2))].sum(0)), -B[k:-1]],format='csr')
 rhs=np.r_[bo[:,1],-bo[:,0],10,10,np.zeros(l+m)]
 settings=cl.DefaultSettings();settings.verbose=False;settings.max_threads=1
 settings.direct_solve_method='qdldl'
 goal=np.r_[np.zeros(k+l+m),-1.]
 keep=np.unique(np.r_[np.random.default_rng(42).integers(n,size=600),np.flatnonzero(data[1][:,0,0]<=37)[:500]])
 for it in range(40):
  AA=vstack([A[keep],reg],format='csc')
  bb=np.r_[np.zeros(len(keep)),rhs]
  K=[cl.NonnegativeConeT(len(keep)+2*k+2),cl.PSDTriangleConeT(b),cl.PSDTriangleConeT(b2)]
  res=cl.DefaultSolver(eye(len(goal),format='csc')*1e-6,goal,AA,bb,K,settings).solve()
  x=np.array(res.x)
  cur=A@x-x[-1]
  print(it,res.status,len(keep),x[-1],-cur.max(),round(perf_counter()-t0,2))
  if cur.max()< -1e-8:
   vv=[]
   for X in unpack(x[k:k+l]/1000,b):
    v=np.zeros(len(ids)+1);v[which]=X;vv.append(v)
   for X in unpack(x[k+l:-1]/10,b2):
    v=np.full(len(ps),X[0]);v[w2]=X[1:];vv.append(v)
   pickle.dump((x[:k],scale,names,ids,ps,vv),open('norm%s.pkl'%str(num),'wb'));break
  if x[-1]<1e-8: 
   counts=np.bincount(tags[keep].ravel(),weights=np.array(res.z[:len(keep)]).repeat(4),minlength=len(ps))*91
   print([(p,round(float(v),3)) for p,v in zip(ps,counts) if v>.01]);break
  stop=len(cur)//170*170
  badj=np.arange(0,stop,170)+cur[:stop].reshape(-1,170).argmax(1)
  badj=np.r_[cur.argmax(),badj[np.argpartition(-cur[badj],add)[:add]]]
  badj=badj[cur[badj]>-x[-1]+1e-8]
  keep=np.unique(np.r_[keep[np.argsort(-np.array(res.z[:len(keep)]))[:1650]],badj])
if __name__=='__main__':
 sel=[P,Q,(35,34,33),(39,39,24),(36,36,30),(40,38,24),(36,34,32),(35,35,32),(36,33,33),(39,38,25),(40,37,25)]
 from rank import ranks
 import sys
 for j in map(int,sys.argv[1:]):
  t=list(ranks(5))[j]
  print("num",t)
  trial(0,1,sel,sel[:8],num=t)

