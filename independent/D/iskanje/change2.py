from pathlib import Path
src=Path('pair.py').read_text()
src=src.replace('[(35,34,33)', '[(35,34,33)').replace('(36,36,30)]','(36,36,30),(42,40,20),(39,38,25),(36,34,32),(35,35,32),(36,35,31),(40,37,25),(38,38,26)]')
src=src.replace('pair%d%d','many%d%d').replace('  for j in range(200):','  for j in range(120):')
src=src.replace('   badj=np.argpartition(cur, -1+min(len(cur),180))[:180]','''   # multiple directions per iteration
   stop=len(cur)//220*220
   badj=np.arange(0,stop,220)+cur[:stop].reshape(-1,220).argmin(1)
   badj=np.r_[cur.argmin(),badj[np.argpartition(cur[badj],min(260,len(badj)-1))[:260]]]
   badj=badj[cur[badj]<-res.fun]''')
src=src.replace('d0[:3]','d0[:2]').replace('d[:2]','d[:3]').replace('for it in range(60):','for it in range(40):')
src=src.replace('  act=y>1e-9;keep=keep[act];y=y[act]', '  old=keep.copy();act=y>1e-9;keep=keep[act];y=y[act]').replace(' return S,np.array(bounds)',' return S,np.array(bounds)')
src=src.replace('   W.append(w/s);sol.append(X/np.sqrt(s))\nif __name__', '   W.append(w/s);sol.append(X/np.sqrt(s))\n  keep=old[-2000:]\nif __name__')
Path('many.py').write_text(src)
