#include "cross.h"
int main(){init();prep();Cross c;c.make();
 U total=0;
 for(int k=0;k<c.arms.size();k++){
  auto& v=c.arms[k];auto& o=c.ts.obs[k];auto g=Iso(o,o,true).ans;
  U n=v.size()*(v.size()+1)/2*g.size();total+=n;
  cout<<"group "<<k<<" size "<<o.a.size()<<" arms "<<v.size()<<" aut "<<g.size()<<" pairs "<<n<<" T "<<o.a<<endl;
 }
 cout<<"total "<<total<<" sec "<<seconds()<<endl;
}
