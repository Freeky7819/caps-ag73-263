from pathlib import Path
src=Path('many.py').read_text()
src=src.replace("if not z:total('Z',Z,121)","""if not z:total('Z',Z,121)
 if num:
  for j in [1,2]:total('res%d'%j,lambda p:int(Z(p) and p[0]%3==j),num[j])""").replace('def form(z,exception=1):','def form(z,exception=1,num=None):')
Path('rankmat.py').write_text(src)
src=Path('cone.py').read_text().replace('many import','rankmat import').replace('def trial(z,e,prs,pp,add=220):','def trial(z,e,prs,pp,add=220,num=None):').replace('=form(z,e)','=form(z,e,num)').replace("'cone%d%d.pkl'%(z,e)","'rank%s.pkl'%str(num)").replace(' trial(0,1,sel,sel[:8])',''' from rank import ranks
 import sys
 for j in map(int,sys.argv[1:]):
  t=list(ranks(5))[j]
  print("num",t)
  trial(0,1,sel,sel[:8],num=t)''')
Path('rankcone.py').write_text(src)
