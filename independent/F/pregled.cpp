#include "geom.hpp"
int main(int argc,char **argv){
 init(243);auto a=readcaps(argv[1]);map<array<int,4>,int> z;
 for(auto &v:a){
  assert(iscap(v,243));auto s=signature0(v,243);
  int r=0;for(int u:s)r=max(r,u/100+u%100);
  z[{int(freepts(v,243).size()),s.back()/100,s.back()%100,r}]++;
 }
 for(auto &e:z)cout<<e.first[0]<<" "<<e.first[1]<<" "<<e.first[2]<<" "<<e.first[3]<<" "<<e.second<<endl;
}
