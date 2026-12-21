#include "search.h"
struct Task{
 int r,s,t,idx;
 Mask A,allow[81],edge[81];V a;
 vector<Map> g;
 U visits[12]={},tests=0,hits=0;
 Types& results;
 bool canon(Mask c){
  V v=c.vec();
  for(auto& f:g)for(int x:v){
   Mask z;
   for(int y:v)z.set(f[D[y][x]]);
   Mask d=z-c;if(d&&d.first()<(c-z).first())return false;
  }
  return true;
 }
 void go(Mask p,Mask c,Mask b,int k){
  visits[k]++;
  int free=b.n()-s;
  if(free<0)return;
  if(k==t){
   if(b.n()>27&&!canon(c))return;
   tests++;
   auto cb=[&](Mask h){
    hits++;V v=a;for(int x:h.vec())v.push_back(x+81);for(int x:c.vec())v.push_back(x+162);
    #pragma omp critical
    {assert(cap(v));int count=int(results.obs.size());
    if(results.add(v)==count){cout<<"new "<<count<<" "<<r<<" "<<s<<" "<<t<<" "<<idx<<" "<<seconds()<<endl;
     ofstream o("g"+to_string(r+s+t),ios::app);o<<v<<"\n";}}
   };
   caps(b,{},s,cb);return;
  }
  if(k>=4&&free<=9){
   Mask q=b;int cut=0;
   while(q){int x=q.first();q.reset(x);Mask e=q&thru(x,q);if(e){int y=e.first();q.reset(y);q.reset(L[x][y]);if(++cut>free)return;}}
  }
  while(p){int x=p.first();p.reset(x);Mask b1=b&allow[x];if(b1.n()<s)continue;
   Mask c1=c;c1.set(x);
   Mask p1=(p&edge[x])-thru(x,c);
   if(p1.n()>=t-k-1)go(p1,c1,b1,k+1);
  }
 }
 void run(const Obj& o){
  a=o.a;A=mask(a);for(int i=0;i<81;i++)allow[i]=full-thru(i,A);
  g=move(Iso(o,o,true).ans);
  for(auto& f:g){int v=f[0];for(int i=0;i<81;i++)f[i]=(unsigned char)D[f[i]][v];}
  sort(g.begin(),g.end());g.erase(unique(g.begin(),g.end()),g.end());
  Mask c;c.set(0);
  if(t==1){go({},c,allow[0],1);return;}
  assert(t>=2);
  int rep[81]={};
  for(int x=1;x<81;x++)if(!rep[x])for(auto& f:g)rep[f[x]]=rep[neg(f[x])]=x;
  for(int x=1;x<81;x++)if(rep[x]==x){
   for(int i=0;i<81;i++){edge[i]={};for(int j=0;j<81;j++)if(rep[D[i][j]]>=x)edge[i].set(j);}
   Mask d=c;d.set(x);Mask p=edge[x]&edge[0];p.reset(neg(x));
   // Origin can be chosen at the start of any oriented minimal edge.
   // Within its stabilizer, choose the smallest possible third point.
   if(t==2)go({},d,allow[0]&allow[x],2);
   else{
    V stab;
    for(int i=0;i<(int)g.size();i++)if(g[i][x]==x||g[i][x]==neg(x))stab.push_back(i);
    while(p){int y=p.first();p.reset(y);
     bool ok=true;for(int i:stab)if((g[i][x]==x?int(g[i][y]):S[x][g[i][y]])<y){ok=false;break;}
     if(!ok)continue;Mask e=d;e.set(y);
     go((p&edge[y])-thru(y,d),e,allow[0]&allow[x]&allow[y],3);
    }
   }
  }
  #pragma omp critical
  {cout<<r<<" "<<s<<" "<<t<<" id "<<idx<<" G "<<g.size()<<" visits ";for(int i=2;i<=t;i++)cout<<visits[i]<<" ";cout<<"tests "<<tests<<" hits "<<hits<<" sec "<<seconds()<<endl;}
 }
};
int main(int argc,char** argv){
 init();prep();int k=atoi(argv[1]);Types res(243);res.load("g"+to_string(k));
 for(int r=20;r>=16;r--)for(int s=r;s>=14;s--){
  int t=k-r-s;if(t<2||t>s)continue;
  int w=0;for(int i:{r,s,t}){int y=3*i-k;w+=y*y*(y*(243-k)+(k*k-243));}
  if(argc>2){if(r!=atoi(argv[2])||s!=atoi(argv[3]))continue;}
  else if(w>0||r==t)continue;
  Types f;f.load("f"+to_string(r));
  #pragma omp parallel for schedule(dynamic) num_threads(10)
  for(int i=0;i<(int)f.obs.size();i++){
   if(argc>4&&(i<atoi(argv[4])||i>=atoi(argv[5])))continue;
   Task z={r,s,t,i,{},{},{},{},{},{},0,0,res};z.run(f.obs[i]);
  }
 }
 cout<<"total "<<res.obs.size()<<" sec "<<seconds()<<endl;
}
