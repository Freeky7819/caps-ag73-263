#include "spoj.hpp"
int main(){
 Timer t;init(81);ifstream f("rezultati/jedra16.txt");
 while(f>>ws&&f.good()){
   Core c;c.load(f);int k=int(c.jobs.size());
   if(k<=2000&&c.d<19)continue;
   map<int,int> st;for(auto &h:c.L)st[h.n[0]]++;
   cout<<c.id;for(auto &z:st)cout<<" "<<z.first<<":"<<z.second;cout<<endl;
   for(int it=0;it<4;++it){
    int i=c.jobs[(k-1)*(it+4)/7].first,j=(i*17/23);
    auto &p=c.L[i],&q=c.L[j];Row row;row.start(p);Bits s[4];row.cells(q,s);
    cout<<"  "<<(int)p.n[0]<<","<<(int)p.n[1]<<" "<<(int)q.n[0]<<","<<(int)q.n[1]<<" |";
    for(auto b:s)cout<<" "<<b.count();
    cout<<" | "<<upperMatch(s[0],s[3],c.links)<<" "<<upperMatch(s[1],s[2],c.links)<<" row "<<upperMatch(s[0],s[1],row.ban[1])<<" "<<upperMatch(s[2],s[3],row.ban[0])<<endl;
   }
 }
}
