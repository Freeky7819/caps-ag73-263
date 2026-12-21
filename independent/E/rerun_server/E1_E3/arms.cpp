#include "cross.h"
int main(){
 init();prep();Types c(243);c.load("g40");c.load("extra40");
 cout<<"input "<<c.obs.size()<<" time "<<seconds()<<endl;
 Cross data;int idx=0;
 for(auto& o:c.obs){
  auto& a=o.a;
  for(int d:dirs(243)){
   int p=1;while(H[d][p]==0)p*=3;V t[3];
   for(int x:a)t[H[d][x]].push_back(x%p+(x/(3*p))*p);
   for(auto& v:t)sort(v.begin(),v.end());
   for(int i=0;i<3;i++)if(t[i].size()>=16&&t[i].size()<=19){
    Map f;int k=data.ts.add(t[i],&f);if(k==data.arms.size())data.arms.push_back({});
    data.arms[k].push_back({mask(act(f,t[(i+1)%3])),mask(act(f,t[(i+2)%3])),idx});
   }
  }idx++;
 }
 cout<<"collected "<<data.arms.size()<<" sec "<<seconds()<<endl;
 ofstream out("arms");int all=0;
 for(int k=0;k<data.arms.size();k++){
  Obj& o=data.ts.obs[k];auto g=Iso(o,o,true).ans;auto& arms=data.arms[k];
  set<array<Mask,2>> unique;
  for(auto& a:arms){
   array<Mask,2> best={full,full};
   for(auto& f:g)for(int sw=0;sw<=1;sw++){
    Mask q=trans(f,sw?a.b:a.a),r=trans(f,sw?a.a:a.b);
    if(q.n()<r.n())continue;
    for(int z=0;z<81;z++){
     Mask h=thru(z,q);
     if(best[0]<h)continue;
     best=min(best,array<Mask,2>{h,thru(neg(z),r)});
    }
   }
   if(!unique.insert(best).second)continue;
   all++;out<<k<<" "<<o.a.size()<<" "<<o.a<<a.a.n()<<" "<<a.a.vec()<<a.b.vec()<<"\n";
  }
  cout<<"id "<<k<<" t "<<o.a.size()<<" aut "<<g.size()<<" raw "<<arms.size()<<" arms "<<unique.size()<<" sec "<<seconds()<<endl;
 }
 cout<<"total "<<all<<" sec "<<seconds()<<endl;
}
