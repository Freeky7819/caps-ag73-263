from pathlib import Path
src=Path('gl.h').read_text()
src=src.replace('vector<Map> g,h;', '''vector<Map> g,h;vector<vector<int>> st;
 static V rebasis(V b){
  auto a=group(b);Map f={};int best=0;
  for(int x=1;x<243;x++)for(int y=1;y<243;y++)if(x!=y&&x!=neg(y)){
   set<Pair> o;for(auto& t:a)o.insert({t[x],t[y]});
   int w=0;for(auto p:o){int u=p[0],v=p[1];auto inside=[&](int i){return i==x||i==y||i==neg(x)||i==neg(y)||i==S[x][y]||i==D[x][y]||i==D[y][x]||i==L[x][y];};
    w+=inside(u)&&inside(v);}
   int val=int(o.size())*100-w;
   if(val>best){
    best=val;int z=x;
    for(int m=1;m<=81;m*=3){
     if(m==3)z=y;
     if(m>3){z=1;while(find(f.begin(),f.begin()+m,z)!=f.begin()+m)z++;}
     for(int i=0;i<m;i++)f[i+m]=(unsigned char)S[f[i]][z],f[i+2*m]=(unsigned char)D[f[i]][z];
    }
   }
   if((int)o.size()==a.size()&&w<=2)goto done;
  }
  done:Map inv={};for(int i=0;i<243;i++)inv[f[i]]=(unsigned char)i;
  return act(inv,b);
 }''')
src=src.replace('set<Pair> seen;', '''V size(k+1);
  for(auto& row:rank)for(int w:row)size[w]++;
  stable_sort(pairs.begin(),pairs.end(),[&](Pair x,Pair y){return size[rank[x[0]][x[1]]]<size[rank[y[0]][y[1]]];});
  int idx=0;st.resize(k+1);
  for(auto p:pairs){idx++;int x=p[0],y=p[1];int t=0;
   for(auto& f:g){rank[f[x]][f[y]]=idx;if(f[x]==x&&f[y]==y)st[idx].push_back(t);t++;}
  }
  set<Pair> seen;''')
src=src.replace('bool ok=true;', '''bool ok=true;
   for(int i:st[k]){
    auto& t=g[i];
    if(t[z]>=z)continue;
    if(depth>2&&t[f[9]]!=f[9])continue;
    if(depth>3&&t[f[27]]!=f[27])continue;
    ok=false;break;
   }
   if(!ok)continue;''')
Path('fast.h').write_text(src)
src=Path('par.cpp').read_text().replace('gl.h','fast.h').replace('Orient gl(a,b);','b=Orient::rebasis(b);Orient gl(a,b);').replace('num_threads(10)','num_threads(7)')
Path('fast.cpp').write_text(src)
