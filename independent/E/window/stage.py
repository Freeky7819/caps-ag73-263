from pathlib import Path
src=Path('recheck.cpp').read_text()
src=src.replace('bool check(int b){','''bool getHill(){
  Solve s;s.T=T;s.U1=U1;s.V1=V1;s.W=W;s.Z=Z;
  V a,b;for(int z:points({})){if(z<243)a.push_back(z);if(z/81%3==0)b.push_back(z%81+z/243*81);}
  for(int i:extend(a,243))(i<81?s.T:i<162?s.U1:s.V1).set(i%81);
  for(int i:extend(b,243))(i<81?s.T:i<162?s.W:s.Z).set(i%81);
  auto r=s.pools();int n=112-int(s.points({}).size());
  if(size(r)<n||!s.search(r,n,120)||s.nodes>120)return false;
  V v=s.points(s.answer);if(v.size()!=112||!cap(v))return false;
  known=true;hillpart=s.answer;
  Four outside;for(int j=0;j<4;j++)outside[j]=initial[j]-hillpart[j];
  if(size(outside)<15)return true;
  return !s.search(outside,15,200);
 }
 bool check(int b){''')
src=src.replace('int n=98-int(points({}).size());','int n=98-int(points({}).size());if(getHill())return false;')
src=src.replace('if(known)return true;', 'if(known)return true;')
src=src.replace('int x=p[i].first();','Mask cand=p[i];if(known&&(cand-hillpart[i]))cand=cand-hillpart[i];int x=cand.first();')
src=src.replace('num_threads(10)','num_threads(7)')
Path('stage.cpp').write_text(src)
