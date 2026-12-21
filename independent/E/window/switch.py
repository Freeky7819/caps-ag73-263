from pathlib import Path
src=Path('cache.cpp').read_text()
src=src.replace('double st=seconds();', '''if(id==4||id==5||id==9){swap(a,d);swap(b,c);}
  else if(id>=6&&id<=12){swap(a,b);swap(c,d);}
  double st=seconds();''')
src=src.replace('q[i]=p[i]-E[b][i]->p[x];','q[i]=p[i]-((b^i)==2?thru(x,b%2?V1:U1):E[b][i]->p[x]);')
src=src.replace('u.make(U1);v.make(V1);','')
Path('switch.cpp').write_text(src)
