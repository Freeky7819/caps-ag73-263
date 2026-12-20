from pathlib import Path
src=Path('red.py').read_text()
src=src.replace('sol=[]','sol=[];b1=len(ps)').replace('for it in range(100):','for it in range(60):')
src=src.replace("if min(d)>=-1e-6:", """H=tags[keep]; 
  Y=np.zeros((b1,b1))
  for i in range(4):
   for j in range(4):
    np.add.at(Y,(H[:,i],H[:,j]),y*(1 if i!=j else 1/121))
  G0=Y-4/121*np.outer(counts/364,counts)
  d0,U0=np.linalg.eigh(G0)
  print('pair',d0[:3])
  for i,di in enumerate(d0[:3]):
   if di>=-1e-6:break
   X=U0[:,i]-counts@U0[:,i]/364
   u=X[tags]
   w=-u.sum(1)**2+(120/121)*(u*u).sum(1)
   assert abs(w[keep]@y+di)<1e-5
   s=np.abs(w).max()
   W.append(w/s);sol.append(X/np.sqrt(s))
  if min(d)>=-1e-6 and min(d0)>=-1e-6:""")
src=src.replace('red%d%d.pkl','pair%d%d.pkl').replace('pr=1','pr=0').replace('[(p,round(v,2))','[(p,round(v,2))')
src=src.replace('for i,di in enumerate(d[:3]):','for i,di in enumerate(d[:2]):')
src=src.replace('np.arange(3)[None,:,None]', 'np.arange(3)[None,:,None]')
src=src.replace('   if -res.fun<1e-8: break','   if -res.fun<1e-8: break')
Path('pair.py').write_text(src)
