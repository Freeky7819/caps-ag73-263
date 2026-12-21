#include "solve.h"
int main(){
 init(729);prep();ifstream in("hard3");string l;set<pair<int,bool>> done;
 while(getline(in,l)){
  istringstream a(l);int k,n;a>>k>>n;
  if(!done.insert({k,n==501}).second)continue;
  Solve s;Mask m[9];int x;while(a>>x)m[x/81].set(x%81);s.T=m[0];s.U1=m[1];s.V1=m[2];s.W=m[3];s.Z=m[6];
  for(int target:{98,112}){
   auto p=s.pools();int r=target-int(s.points({}).size());cout<<k<<" "<<n<<" test "<<target<<" ";
   bool ok=s.search(p,r,200000);
   cout<<ok<<" nodes "<<s.nodes;if(ok&&s.nodes<=200000){V v=s.points(s.answer);cout<<" cap "<<cap(v)<<" ext "<<extend(v,729).size()<<" cells ";for(auto h:s.answer)cout<<h.n()<<" ";}
   cout<<endl;
   V a,b;for(int z:s.points({})){if(z<243)a.push_back(z);if(z/81%3==0)b.push_back(z%81+z/243*81);}
   for(int i:extend(a,243))(i<81?s.T:i<162?s.U1:s.V1).set(i%81);
   for(int i:extend(b,243))(i<81?s.T:i<162?s.W:s.Z).set(i%81);
  }
  if(k==26&&n<=500)return 0;
 }
}
