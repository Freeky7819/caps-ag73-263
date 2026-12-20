#include "geom.hpp"
int main(int argc,char **argv){
 init(243);int m=0;
 Classes c(243);for(int i=1;i<argc;i++)for(auto v:readcaps(argv[i]))c.insert(v);
 for(int i=0;i<int(c.list.size());i++){
  V v=c.list[i].v;
  for(int x:freepts(v,243)){V w=v;w.push_back(x);c.insert(w);}
 }
 map<int,map<V,int>> patterns;map<int,int> counts;
 ofstream out("rezultati/katalog.txt");
 for(auto &q:c.list){
  auto v=q.v;assert(iscap(v,243));out<<v<<'\n';
  patterns[(int)v.size()][signature0(v,243)]++;
  if(freepts(v,243).empty())counts[(int)v.size()]++;
 }
 for(auto &e:patterns){
   auto p=e.first;int u=0;map<int,int> ct;map<int,int> pop;
   ofstream sig("rezultati/s"+to_string(p)+".txt");
   for(auto &k:e.second){
     u+=k.second;int t=0;for(int x:k.first)t+=(x/100>=17)+(x%100>=17);
     ++ct[t];pop[k.first.back()]++;
     sig<<k.first<<'\n';
   }
   cout<<p<<" n="<<u<<" maximal="<<counts[p]<<" spectra="<<e.second.size()<<" #>=17="<<ct.begin()->first<<".."<<ct.rbegin()->first<<" ";
   for(auto &x:pop)cout<<x.first<<"="<<x.second<<" ";cout<<endl;
   int i=0;for(auto &k:e.second){
     if(++i>2)break;map<int,int> f;for(int x:k.first)f[x]++;
     for(auto &x:f)cout<<x.first<<"^"<<x.second<<" ";cout<<endl;
   }
 }
}
