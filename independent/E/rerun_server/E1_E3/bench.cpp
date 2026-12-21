#include "cross.h"
using Four=array<Mask,4>;
struct PairArm{Mask a,b;};
struct Group{V t;vector<Map> g;vector<PairArm> arm[21];};
struct SetMasks{Mask p[81];void make(Mask m){for(int i=0;i<81;i++)p[i]=thru(i,m);}};
Mask hole2(const SetMasks& t,Mask q){
 Mask h;while(q){int x=q.first();q.reset(x);h=h|t.p[x];}return full-h;
}
struct Query{
 Mask T,U1,V1,W,Z;SetMasks* E[4][4];
 int id,budget;U nodes,raw,fit,cut,complete,unresolved,accepted;
 int goal[4];ofstream *out;
 Four witness,pool;
 bool have,stop,cached;
 Mask au,av;
 int missed;
 bool within(Four p,Four c,int* need){
  int extra=missed;
  for(int j=0;j<4;j++)extra+=(c[j]-witness[j]).n()+min(need[j],(p[j]-witness[j]).n());
  return extra<=18;
 }
 bool inspect(Four c){
  if(have){
   int outside=0;for(int i=0;i<4;i++)outside+=(c[i]-witness[i]).n();
   if(outside+missed<=18)return false;
  }
  V v;int j=0;for(auto a:{T,U1,V1,W,c[0],c[1],Z,c[2],c[3]}){for(int x:a.vec())v.push_back(x+81*j);j++;}
  assert(v.size()==102&&cap(v));complete++;
  V e=extend(v,729);
  if(e.size()==10){
   V h=v;h.insert(h.end(),e.begin(),e.end());
   if(cap(h)){
    have=cached=true;missed=0;au=U1;av=V1;witness=c;
    for(int y:e){int j=y/81;if(j==1)au.set(y%81);if(j==2)av.set(y%81);if(j%3&&j>=3)witness[(j/3-1)*2+j%3-1].set(y%81);}
    int outside=0;for(int i=0;i<4;i++)outside+=min(goal[i],(pool[i]-witness[i]).n());
    if(outside<=18){stop=true;return true;}
    return false;
   }
  }
  int big=0;
  static const V ds=dirs(729);
  for(int d:ds){int n[3]={};for(int x:v)n[H[d][x]]++;for(int i:n)if(i>=41&&(i>42||++big>1))return false;}
  accepted++;
  #pragma omp critical
  {*out<<"accept "<<id<<" "<<v<<endl;}
  return true;
 }
 bool rec(Four p,Four c,int* need,int left){
  if(++nodes>budget)return true;
  if(have&&within(p,c,need))return false;if(left==0)return inspect(c);
  int best=9999,b=-1;
  for(int i=3;i>=0;i--)if(need[i]){
   int n=p[i].n(),d=n-need[i];if(d<0)return false;
   int score=d*min(need[i],4)+n;
   if(score<best)best=score,b=i;
  }
  int m=need[b]--;int r=p[b].n();
  while(r-->=m){
   int x=p[b].first();p[b].reset(x);Four q=p;bool ok=true;
   for(int i=0;i<4;i++)if(i!=b&&need[i]){
    q[i]=p[i]-E[b][i]->p[x];if(q[i].n()<need[i]){ok=false;break;}
   }
   if(!ok)continue;
   if(m>1){q[b]=p[b]-thru(x,c[b]);if(q[b].n()<m-1)continue;}
   c[b].set(x);
   if(rec(q,c,need,left-1))return true;
   c[b].reset(x);
  }
  need[b]++;return false;
 }
 void run(const vector<PairArm>& arms,Mask w,Mask z,SetMasks& t){
  SetMasks u,v,wm,zm;wm.make(w);zm.make(z);W=w;Z=z;
  E[0][1]=E[1][0]=&wm;E[2][3]=E[3][2]=&zm;
  E[0][2]=E[2][0]=&u;E[1][3]=E[3][1]=&v;
  E[0][3]=E[3][0]=E[1][2]=E[2][1]=&t;
  for(auto a:arms){
   raw++;Four p;U1=a.a;V1=a.b;
   p[3]=hole2(wm,U1);if(p[3].n()<goal[3])continue;
   p[1]=hole2(zm,U1);if(p[1].n()<goal[1])continue;
   p[2]=hole2(wm,V1);if(p[2].n()<goal[2])continue;
   p[0]=hole2(zm,V1);if(p[0].n()<goal[0])continue;
   fit++;
   for(Mask h=p[3];h;){int x=h.first();h.reset(x);if((p[0]-t.p[x]).n()<goal[0]||(p[1]-thru(x,V1)).n()<goal[1]||(p[2]-zm.p[x]).n()<goal[2])p[3].reset(x);}
   if(p[3].n()<goal[3])continue;
   cut++;int n=0,k[4];for(int i=0;i<4;i++)n+=k[i]=goal[i];
   nodes=0;have=cached;stop=false;pool=p;
   if(cached){
    missed=(U1-au).n()+(V1-av).n();if(missed>18)have=false;
    else if(within(p,{},k))continue;
   }
   u.make(U1);v.make(V1);
   if(rec(p,{},k,n)&&nodes>budget){
    unresolved++;
    #pragma omp critical
    {*out<<"timeout "<<id<<" "<<T.vec()<<U1.vec()<<V1.vec()<<W.vec()<<Z.vec()<<"\n";}
   }
  }
 }
};
int main(int argc,char** argv){
 init(729);prep();vector<Group> groups(1000);ifstream f("arms");int i,n,x;
 while(f>>i>>n){Group& g=groups[i];V t;for(int j=0;j<n;j++){f>>x;t.push_back(x);}
  if(g.t.empty()){g.t=t;Obj o(t);g.g=move(Iso(o,o,true).ans);}
  int s;f>>s;Mask a,b;for(int j=0;j<40-n;j++){f>>x;(j<s?a:b).set(x);}
  g.arm[s].push_back({a,b});g.arm[40-n-s].push_back({b,a});
 }
 cout<<"read sec "<<seconds()<<endl;
 ifstream in("grids");string type;int a,b,c,d,id=0;ofstream out(argv[4]);
 while(in>>type>>a>>b>>c>>d){id++;if(id<atoi(argv[1])||id>atoi(argv[2]))continue;
  double st=seconds();int r=type[0]=='P'?40:39,s=type[1]=='P'?40:39;
  vector<array<int,3>> jobs;
  for(int j=0;j<groups.size();j++){
   auto& g=groups[j];if(g.t.size()!=a||g.arm[b].empty())continue;
   for(int k=0;k<g.arm[c].size();k++)for(int l=0;l<g.g.size();l++)jobs.push_back({j,k,l});
  }
  U raw=0,fit=0,cut=0,complete=0,unresolved=0,accepted=0;
  #pragma omp parallel for num_threads(1) schedule(dynamic,8) reduction(+:raw,fit,cut,complete,unresolved,accepted)
  for(int h=0;h<(int)jobs.size();h++){
   if(h%2500) continue; cout<<h<<" "<<seconds()<<endl;auto z=jobs[h];auto& g=groups[z[0]];auto arm=g.arm[c][z[1]];auto& m=g.g[z[2]];
   Query q={};q.id=id;q.budget=atoi(argv[3]);q.out=&out;q.T=mask(g.t);SetMasks t;t.make(q.T);
   q.goal[0]=d;q.goal[1]=r-c-d;q.goal[2]=s-b-d;q.goal[3]=102-80-r-s+a+b+c+d;
   q.run(g.arm[b],trans(m,arm.a),trans(m,arm.b),t);
   cout<<"counts "<<q.raw<<" "<<q.cut<<" "<<q.nodes<<" inspected "<<q.complete<<" timeout "<<q.unresolved<<endl;raw+=q.raw;fit+=q.fit;cut+=q.cut;complete+=q.complete;unresolved+=q.unresolved;accepted+=q.accepted;
  }
  cout<<id<<" "<<type<<" "<<a<<" "<<b<<" "<<c<<" "<<d<<" raw "<<raw<<" fit "<<fit<<" cut "<<cut<<" inspected "<<complete<<" accepted "<<accepted<<" timeout "<<unresolved<<" sec "<<seconds()-st<<" total "<<seconds()<<endl;out.flush();
 }
}
