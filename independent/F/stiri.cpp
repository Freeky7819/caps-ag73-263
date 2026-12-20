#include "geom.hpp"
int main(){
 Timer t;init(81); Classes a(81);a.insert({0,1,3,9,27});
 ofstream out("rezultati/stiri.txt");
 for(int i=5;i<=20;i++){
  cout<<"k="<<i<<" classes="<<a.list.size()<<" t="<<t.get()<<endl;
  Classes b(81);double cnt=0;int j=0;
  for(auto &c:a.list){
    if(i>=15){
      auto g=autlin(c.v,81);cnt+=24261120.0/g.size();
      cout<<i<<"."<<j++<<" aut="<<g.size()<<" add="<<freepts(c.v,81).size()<<" : "<<c.v<<endl;
      out<<c.v<<'\n';
    }
    for(int x:freepts(c.v,81)){V v=c.v;v.push_back(x);b.insert(v);}
  }
  if(cnt)cout<<"translations factored "<<(long long)round(cnt)<<endl;
  a=move(b);
 }
 assert(a.list.empty());cout<<"elapsed="<<t.get()<<endl;
}
