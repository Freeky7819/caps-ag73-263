#define main unused_main_of_pet
#include "wide.hpp"
#undef main
using Mat=array<unsigned char,81>;
void gen(const V& u,const vector<V> &group,vector<Mat> &maps){
 if(u.size()==81){
   Mat a;copy(u.begin(),u.end(),a.begin());maps.push_back(a);return;
 }
 for(int y=1;y<81;y++){
   if(find(u.begin(),u.end(),y)!=u.end())continue;
   vector<V> fix;bool least=true;
   for(auto &g:group){if(g[y]<y){least=false;break;}if(g[y]==y)fix.push_back(g);}
   if(least)gen(spanadd(u,y),fix,maps);
 }
}
int main(){
 Timer t;init(243);
 for(int i=0;i<81;i++)for(int j=0;j<81;j++)bit[i][j].add(th[i][j]);
 auto all=readcaps("rezultati/stiri.txt");
 ofstream out("rezultati/visoki.txt");Classes total(243);
 for(auto &a:all)if(a.size()>=19){
   vector<Mat> maps;auto g=autlin(a,81);gen({0},g,maps);
   assert(maps.size()*g.size()==24261120);
   cout<<"a="<<a.size()<<" maps="<<maps.size()<<endl;
   Bits allowed[81];for(int x=0;x<81;x++){allowed[x]=full;for(int y:a)allowed[x].del(th[x][y]);}
   for(int h=(int)a.size();h>=15;--h){
     int r=40-h-(int)a.size();U attempts=0,hits=0;
     for(auto &src:all)if((int)src.size()==h){
       Search s;s.a=a;int p=(int)a.size();
       for(const auto &M:maps){
         ++attempts;Bits f=full;
         for(int x:src)f=f&allowed[M[x]];
         if(f.count()<r)continue;
         for(int i=0;i<h;i++)s.c[i]=M[src[i]];
         s.pick(h,0,r,f);
       }
       hits+=s.found[h];for(auto &v:s.sols.list)if(total.insert(v.v))out<<v.v<<endl;
     }
     cout<<"b="<<h<<" tests="<<attempts<<" hits="<<hits<<" classes="<<total.list.size()<<" t="<<t.get()<<endl;
   }
 }
 cout<<"end "<<t.get()<<endl;
}
