from pathlib import Path
src=Path('lokal7.cpp').read_text()
src=src.replace('if(!compat(','if(false&&!compat(')
Path('m7.cpp').write_text(src)
src=Path('t100f.py').read_text().replace('lokal7','m7').replace('  if q in skip or sum(q[:2])>R+S or (ratio and cost(q)*ss(ratio)<cost(ratio)*ss(q)): continue','  if q[2]<=63 and cost(q)*169224<ss(q)*50424:continue')
src=src.replace('spec7(p,kind,A)','spec7(p,kind,A,tag)').replace('sp=(c<=22+e).astype(\'i\')','sp=tag')
src=src[:src.index('  sm=')]+src[src.index('\n return eq,ine'):]
src=src.replace(' obj=W[M[:,3:,0],M[:,3:,1]].sum(1)',''' M[:,:3,::-1].sort(axis=-1)
 tag=np.zeros((len(M),3),dtype='i')
 for i,j in enumerate(k):
  if j!='T':continue
  a,b,c=M[:,i].astype('i').T
  special=(c<=23)&(b>=p[i]-68)&(c>=p[i]-91)
  ordinary=(a<=41)&(b<=37)&(c>=p[i]-77)&(np.maximum(0,a-40)+np.maximum(0,b-36)+np.maximum(0,c-36)<=1)
  assert (special|ordinary).all()
  both=special&ordinary
  tag[:,i]=special
  M=np.concatenate([M,M[both]])
  tag=np.concatenate([tag,tag[both]])
  tag[len(both):,i]=0
 n=len(M)
 obj=W[M[:,3:,0],M[:,3:,1]].sum(1)''').replace('spec7(p[i],h,M[:,i])','spec7(p[i],h,M[:,i],tag[:,i])')
src=src[:src.index("if __name__")]+'''
if __name__=='__main__':
 for r,s in [(100,100),(101,99)]:
  for k in (['DD','TD','TT'] if r==s else ['DD','TD','DT','TT']):
   gap,v=run7(r,s,k,112,112)
   print(k,'gap',gap)
   np.savetxt('dual%d%s.txt'%(r,k),np.rint(v*10**7),fmt='%.0f')
'''
Path('preizkus7.py').write_text(src)
