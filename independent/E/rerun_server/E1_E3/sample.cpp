#include "cross.h"
using Four=array<Mask,4>;
struct Solve{
 Mask T,U1,V1,W,Z;
 Mask edge[4][4];
 int need;
 Four pools(){
  edge[0][1]=edge[1][0]=W;edge[2][3]=edge[3][2]=Z;
  edge[0][2]=edge[2][0]=U1;edge[1][3]=edge[3][1]=V1;
  edge[0][3]=edge[3][0]=edge[1][2]=edge[2][1]=T;
  return {holes(V1,Z),holes(U1,Z),holes(V1,W),holes(U1,W)};
 }
 V points(const Four& P){
  V v;int j=0;for(auto a:{T,U1,V1,W,P[0],P[1],Z,P[2],P[3]}){for(int x:a.vec())v.push_back(x+81*j);j++;}return v;
 }
 static int size(const Four& P){return P[0].n()+P[1].n()+P[2].n()+P[3].n();}
 bool possible(Four p,Four chosen,int k){
  if(k<=0)return true;
  int slack=size(p)-k;if(slack<0)return false;
  int deg=-1,b=-1,y=-1;Four q=p;int cut=0;
  for(int i=0;i<4;i++)for(Mask m=p[i];m;){
   int x=m.first();m.reset(x);
   int score=0;bool live=q[i].has(x);q[i].reset(x);
   for(int j=0;j<4;j++)if(i!=j){
    Mask t=thru(x,edge[i][j])&p[j];score+=t.n();
    if(live&&(t&q[j])){q[j].reset((t&q[j]).first());live=false;if(++cut>slack)return false;}
   }
   Mask h=thru(x,chosen[i]);score+=(p[i]&h).n();
   if(live&&(h&q[i])){q[i].reset((h&q[i]).first());live=false;if(++cut>slack)return false;}
   int triples=(thru(x,p[i])&p[i]).n()-1;
   if(score+triples/2>deg){deg=score+triples/2;b=i;y=x;}
   if(deg>slack)break;
  }
  if(deg==0)return true;
  p[b].reset(y);
  if(deg<=slack){
   Four r=p;
   for(int j=0;j<4;j++)r[j]=r[j]-thru(y,j==b?chosen[b]:edge[b][j]);
   Four c=chosen;c[b].set(y);
   if(possible(r,c,k-1))return true;
  }
  return slack>0&&possible(p,chosen,k);
 }
 bool hill(Four p){
  V a,b;
  for(int i:T.vec()){a.push_back(i);b.push_back(i);}
  for(int i:U1.vec())a.push_back(i+81);for(int i:V1.vec())a.push_back(i+162);
  for(int i:W.vec())b.push_back(i+81);for(int i:Z.vec())b.push_back(i+162);
  Solve s=*this;
  for(int i:extend(a,243))(i<81?s.T:i<162?s.U1:s.V1).set(i%81);
  for(int i:extend(b,243))(i<81?s.T:i<162?s.W:s.Z).set(i%81);
  Four r=s.pools();V v=s.points(r);
  if(v.size()!=112||!cap(v))return false;
  int outside=0;for(int i=0;i<4;i++)outside+=(p[i]-r[i]).n();
  return outside<=14;
 }
};
int main(){
 init(729);prep();Cross c;c.make();ofstream bad("open3");
 U all=0,allraw=0,alllive=0,allbad=0;
 for(int k=0;k<c.arms.size();k++){
  auto& v=c.arms[k];auto& o=c.ts.obs[k];auto g=Iso(o,o,true).ans;Mask t=mask(o.a);
  U raw=0,live=0,fail=0;
  #pragma omp parallel for schedule(dynamic) num_threads(8) reduction(+:raw,live,fail)
  for(int i=0;i<(int)v.size();i++)for(auto& f:g){
   Mask w=trans(f,v[i].a),z=trans(f,v[i].b);
   for(int j=i;j<v.size();j++){
    Solve s={t,v[j].a,v[j].b,w,z};Four p=s.pools();int n=98+t.n()-v[i].n-v[j].n;
    if(s.size(p)<0)continue;raw++;
    int top=0;for(auto u:p)top+=min(20,u.n());if(top<n)continue;live++; if(i==0 && j<2 && &f==&g[0])cout<<p[0].n()<<" "<<p[1].n()<<" "<<p[2].n()<<" "<<p[3].n()<<" n "<<n<<endl; continue;
    if(!s.hill(p)){
     fail++;
     #pragma omp critical
     {bad<<k<<" "<<s.points({})<<endl;}
    }
   }
  }
  U count=v.size()*(v.size()+1)/2*g.size();all+=count;allraw+=raw;alllive+=live;allbad+=fail;
  cout<<"group "<<k<<" t "<<t.n()<<" count "<<count<<" raw "<<raw<<" live "<<live<<" unresolved "<<fail<<" sec "<<seconds()<<endl;
 }
 cout<<"total "<<all<<" raw "<<allraw<<" live "<<alllive<<" unresolved "<<allbad<<" sec "<<seconds()<<endl;
}
