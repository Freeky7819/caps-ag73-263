#include "base.h"
int main(int argc,char** argv){
 init();for(int k=45;k>=40;k--){
 Types t(243);t.load("g"+to_string(k));int i=0;
 for(auto& o:t.obs){
  V e=extend(o.a,243);V v=o.a;v.insert(v.end(),e.begin(),e.end());sort(v.begin(),v.end());
  cout<<k<<" id "<<i++<<" ext "<<e.size()<<" together "<<cap(v)<<" aut "<<Iso(o,o,true).ans.size();
  map<V,int> p;
  for(int d:dirs(243)){V a(3);for(int x:o.a)a[H[d][x]]++;sort(a.rbegin(),a.rend());p[a]++;}
  for(auto& w:p)cout<<" ["<<w.first<<"]"<<w.second;
  cout<<endl;
 }
 }
}
