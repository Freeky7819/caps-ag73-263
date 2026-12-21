#pragma once
#include "search.h"
struct Arm{Mask a,b;int n;};
struct Cross{
 Types ts;vector<vector<Arm>> arms;vector<V> first;
 void mark(const V& a,bool reduce=true){
  vector<Map> g;
  if(reduce){Obj o(a,243);g=move(Iso(o,o,true).ans);}
  for(int d:dirs(243)){
   int p=1;while(H[d][p]==0)p*=3;
   for(int l=0;l<3;l++){
    V t[3],u;
    for(int x:a){int y=x%p+(x/(3*p))*p;
     int j=(H[d][x]+3-l)%3;t[j].push_back(y);if(!j)u.push_back(x);}
    if(t[0].empty())continue;
    bool ok=true;for(auto& f:g)if(act(f,u)<u){ok=false;break;}if(!ok)continue;
    for(auto& v:t)sort(v.begin(),v.end());
    Map f;int i=ts.add(t[0],&f);if(i==arms.size()){arms.push_back({});first.push_back(t[0]);}
    arms[i].push_back({mask(act(f,t[1])),mask(act(f,t[2])),int(a.size())});
   }
  }
 }
 void make(){
  Types a(243),b(243),c(243);a.load("g42");
  for(auto& o:a.obs){
   mark(o.a);
   V e=extend(o.a,243);if(!e.size())continue;
   assert(e.size()==3);V v=o.a;v.insert(v.end(),e.begin(),e.end());sort(v.begin(),v.end());assert(cap(v));c.add(v);
   for(int i=1;i<7;i++){
    v=o.a;for(int j=0;j<3;j++)if(i>>j&1)v.push_back(e[j]);sort(v.begin(),v.end());b.add(v);
   }
  }
  for(auto& o:b.obs)mark(o.a);
  for(auto& o:c.obs)mark(o.a);
  cout<<"maxima "<<a.obs.size()<<" "<<b.obs.size()<<" "<<c.obs.size()<<" time "<<seconds()<<endl;
 }
};
Mask trans(const Map& f,Mask a){
 Mask m;while(a){int x=a.first();a.reset(x);m.set(f[x]);}return m;
}
Mask holes(Mask a,Mask b){
 Mask m;while(a){int x=a.first();a.reset(x);m=m|thru(x,b);}return full-m;
}

