#include "cross.h"
int main(){
 init();prep();Types t;t.load("f20");V a=t.obs[0].a;
 Mask A=mask(a);set<Mask> seen;vector<Mask> orbit;
 auto add=[&](V v){
  int x=0;for(int y:v)x=S[x][y];for(int& y:v)y=S[x][y];
  Mask h=mask(v);if(seen.insert(h).second)orbit.push_back(h);
 };
 add(a);
 for(int i=0;i<orbit.size();i++)for(int x:{1,3,9,27})for(int y:{1,3,9,27})if(x!=y||x==1){
  V v=orbit[i].vec();for(int& z:v)z=S[z][(z/y%3)*x];add(v);
 }
 cout<<"linear orbit "<<orbit.size()<<" time "<<seconds()<<endl;
 Types c(243);int n=0,m=0;
 for(auto h:orbit){
  V v=a;for(int x:h.vec())v.push_back(x+81);
  c.add(v);n++;
  for(int z=0;z<81;z++){
   Mask q=thru(z,h);Mask f=q&thru(0,A);if(f.n()>1)continue;
   for(int y:(f?f:q).vec()){
    Mask j=q;j.reset(y);v=a;for(int x:j.vec())v.push_back(x+81);v.push_back(162);
    assert(cap(v));c.add(v);m++;
   }
  }
 }
 c.save("extra40");cout<<"types "<<c.obs.size()<<" raw "<<n<<" "<<m<<" sec "<<seconds()<<endl;
}
