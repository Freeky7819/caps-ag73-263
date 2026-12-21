from pathlib import Path
src=Path('server2.cpp').read_text()
i=src.index('   risks++;')
src=src[:i]+'''   if(close(b))return;
'''+src[i:]
src=src.replace(' void verify(',''' U excluded=0;
 bool close(const V& b){
  int overlap[243]={};
  for(int x:A)for(int y:b)overlap[L[x][y]]++;
  int z=int(max_element(overlap,overlap+243)-overlap);
  if(overlap[z]<25)return false;
  V h=A;int mult[243]={};bool marked[243]={};
  for(int x:A){
   int y=L[x][z];h.push_back(243+y);
   for(int a:A)marked[L[a][y]]=true;
  }
  for(int a:A)for(int y:b)mult[L[a][y]]++;
  int outside=0;
  for(int i=0;i<243;i++)if(!marked[i])h.push_back(486+i);else if(mult[i]<=2)outside++;
  if(43+overlap[z]+15-outside<84)return false;
  if(h.size()!=112||!cap(h))return false;
  excluded++;return true;
 }
 void verify(''').replace('init();Sweep','init(729);Sweep').replace('<<risks<<" sec "', '<<risks<<" excluded_orientations "<<excluded<<" sec "')
Path('sweep.cpp').write_text(src)
p=Path('run_server.py')
p.write_text(p.read_text().replace('server2','sweep'))

