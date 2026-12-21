#include "base.h"
int main(){init();Types cur;cur.add({0,1,3,9,27});
 for(int k=5;k<=20;k++){
  cur.save("f"+to_string(k));Types nxt;long long total=0;int closed=0;
  for(auto& o:cur.obs){
   V e=extend(o.a,81);closed+=e.empty();
   if(k>=13){Iso f(o,o,true);total+=24261120LL*81/f.ans.size();}
   for(int x:e){V v=o.a;v.push_back(x);sort(v.begin(),v.end());nxt.add(v);}
  }
  cout<<k<<" types "<<cur.obs.size()<<" complete "<<closed<<" labelled(>=13) "<<total<<" sec "<<seconds()<<endl;
  cur=move(nxt);
 }
}
