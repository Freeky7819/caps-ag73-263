#pragma once
#include "base.h"
using Pair=array<int,2>;
struct Orient{
 int rank[243][243]={};vector<Pair> at[6],pairs;
 vector<Map> g,h;vector<vector<int>> st;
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
 }
 static vector<Map> group(const V& a){
  Obj o(a,243);auto r=move(Iso(o,o,true).ans);
  for(auto& f:r){int z=f[0];for(int i=0;i<243;i++)f[i]=(unsigned char)D[f[i]][z];}
  return r;
 }
 Orient(const V& a,const V& b):g(group(a)),h(group(b)){
  int k=0;
  for(int x=1;x<243;x++)for(int y=1;y<243;y++)if(x!=y&&x!=neg(y)&&!rank[x][y]){
   k++;pairs.push_back({x,y});for(auto& f:g)rank[f[x]][f[y]]=k;
  }
  V size(k+1);
  for(auto& row:rank)for(int w:row)size[w]++;
  stable_sort(pairs.begin(),pairs.end(),[&](Pair x,Pair y){return size[rank[x[0]][x[1]]]<size[rank[y[0]][y[1]]];});
  int idx=0;st.resize(k+1);
  for(auto p:pairs){idx++;int x=p[0],y=p[1];int t=0;
   for(auto& f:g){rank[f[x]][f[y]]=idx;if(f[x]==x&&f[y]==y)st[idx].push_back(t);t++;}
  }
  set<Pair> seen;
  for(auto& f:h){
   int x=f[1],y=f[3];if(!seen.insert({x,y}).second)continue;
   int i=0;for(int z=max(x,y);z;z/=3)i++;at[i].push_back({x,y});
  }
  cout<<"aut "<<g.size()<<" "<<h.size()<<" pairs "<<k<<" orbit ";for(auto& v:at)cout<<v.size()<<" ";cout<<endl;
 }
 template<class F> void go(int depth,int m,int k,Map& f,F& cb)const{
  if(depth==5){cb(f);return;}
  bool used[243]={};for(int i=0;i<m;i++)used[f[i]]=true;
  for(int z=1;z<243;z++)if(!used[z]){
   bool ok=true;
   for(int i:st[k]){
    auto& t=g[i];
    if(t[z]>=z)continue;
    if(depth>2&&t[f[9]]!=f[9])continue;
    if(depth>3&&t[f[27]]!=f[27])continue;
    ok=false;break;
   }
   if(!ok)continue;
   for(auto p:at[depth+1]){
    int x=p[0],y=p[1];
    int i=x<m?f[x]:x<2*m?S[f[x-m]][z]:D[f[x-2*m]][z];
    int j=y<m?f[y]:y<2*m?S[f[y-m]][z]:D[f[y-2*m]][z];
    if(rank[i][j]<k){ok=false;break;}
   }
   if(!ok)continue;
   for(int i=0;i<m;i++){f[i+m]=(unsigned char)S[f[i]][z];f[i+2*m]=(unsigned char)D[f[i]][z];}
   go(depth+1,3*m,k,f,cb);
  }
 }
 template<class F> void run(int k,F& cb)const{
  Map f={};for(int i=0;i<9;i++)f[i]=(unsigned char)S[i%3==0?0:i%3==1?pairs[k-1][0]:neg(pairs[k-1][0])][i/3==0?0:i/3==1?pairs[k-1][1]:neg(pairs[k-1][1])];
  for(auto p:at[2])if(rank[f[p[0]]][f[p[1]]]<k)return;
  go(2,9,k,f,cb);
 }
};

