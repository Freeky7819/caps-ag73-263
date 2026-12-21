#include "solve.h"
struct Final: Solve{
 int duo[4][4];long long calls,budget;bool known;Four hillpart,initial;
 bool rec(Four p,Four c,int k){
  if(++calls>budget)return true;
  int cnt[4],m[4],total=0,base=0;
  for(int i=0;i<4;i++){cnt[i]=c[i].n();m[i]=min(20,cnt[i]+p[i].n());base+=cnt[i];total+=m[i];}
  if(total<k)return false;
  if(known){
   int extra=0;
   for(int i=0;i<4;i++)extra+=(c[i]-hillpart[i]).n()+min(m[i]-cnt[i],(p[i]-hillpart[i]).n());
   if(extra<=14)return false;
  }
  int low[4];
  for(int i=0;i<4;i++){
   low[i]=max(cnt[i],k-total+m[i]);
   for(int j=0;j<4;j++)if(j!=i){
    if(cnt[i]+cnt[j]>duo[i][j])return false;
    int a=((i^j)==1 ? (i^2) : (i^1));
    int b=i^j^a;
    low[i]=max(low[i],k-duo[a][b]-m[j]);
   }
   if(low[i]>m[i])return false;
  }
  if(base==k){
   V v=points(c);assert(v.size()==98&&cap(v));
   V e=extend(v,729);if(e.size()!=14)return true;
   v.insert(v.end(),e.begin(),e.end());if(!cap(v))return true;
   if(known)return true;
   known=true;hillpart=c;
   for(int y:e){int j=y/81;if(j%3&&j>=3)hillpart[(j/3-1)*2+j%3-1].set(y%81);}
   return false;
  }
  int at=-1,score=-1000000;
  for(int i=0;i<4;i++)if(m[i]>cnt[i]){
   int z=low[i]>cnt[i]?10000+200*(low[i]-cnt[i])/p[i].n()-p[i].n():-p[i].n();
   if(z>score)score=z,at=i;
  }
  int i=at;int bound=max(1,low[i]-cnt[i]);
  while(p[i].n()>=bound){
   Mask cand=p[i];if(known&&(cand-hillpart[i]))cand=cand-hillpart[i];int x=cand.first();p[i].reset(x);Four r=p;
   for(int j=0;j<4;j++)if(j!=i)r[j]=r[j]-neigh[i][x][j];
   r[i]=r[i]-thru(x,c[i]);c[i].set(x);
   if(rec(r,c,k))return true;
   c[i].reset(x);
  }
  if(low[i]==cnt[i]){p[i]={};return rec(p,c,k);}
  return false;
 }
 bool getHill(){
  Solve s;s.T=T;s.U1=U1;s.V1=V1;s.W=W;s.Z=Z;
  V a,b;for(int z:points({})){if(z<243)a.push_back(z);if(z/81%3==0)b.push_back(z%81+z/243*81);}
  for(int i:extend(a,243))(i<81?s.T:i<162?s.U1:s.V1).set(i%81);
  for(int i:extend(b,243))(i<81?s.T:i<162?s.W:s.Z).set(i%81);
  auto r=s.pools();int n=112-int(s.points({}).size());
  if(size(r)<n||!s.search(r,n,120)||s.nodes>120)return false;
  V v=s.points(s.answer);if(v.size()!=112||!cap(v))return false;
  known=true;hillpart=s.answer;
  Four outside;for(int j=0;j<4;j++)outside[j]=initial[j]-hillpart[j];
  if(size(outside)<15)return true;
  return !s.search(outside,15,200);
 }
 bool check(long long b){
  calls=0;budget=b;known=false;initial=pools();int n=98-int(points({}).size());if(getHill())return false;
  for(int i=0;i<4;i++)for(int j=0;j<4;j++)if(i!=j){
   duo[i][j]=((i^j)==3?45:41)-edge[i][j].n();
   for(Mask q=initial[i];q;){int x=q.first();q.reset(x);neigh[i][x][j]=thru(x,edge[i][j]);}
  }
  return rec(initial,{},n);
 }
};
int main(int argc,char** argv){
 init(729);prep();ifstream in(argv[1]);ofstream out(argv[2]);long long limit=atoll(argv[3]);int step=atoi(argv[4]);int lines=0;
 U all=0,open=0,vis=0,wit=0;string line;
 while(in){
  vector<string> chunk;
  for(int i=0;i<20000&&getline(in,line);i++)if(lines++%step==0)chunk.push_back(line);
  #pragma omp parallel for schedule(dynamic,8)  reduction(+:all,open,vis,wit)
  for(int i=0;i<(int)chunk.size();i++){
   auto& l=chunk[i];int k;long long n;istringstream a(l);a>>k>>n;
   Final s;Mask m[9];int x;while(a>>x)m[x/81].set(x%81);s.T=m[0];s.U1=m[1];s.V1=m[2];s.W=m[3];s.Z=m[6];
   all++;bool yes=s.check(limit);vis+=s.calls;wit+=s.known;
   if(yes){open++;
    #pragma omp critical
    {out<<k<<" "<<s.calls<<" "<<s.points({})<<"\n";}
   }
  }
  if(lines%100000==0||!in)cout<<"lines "<<lines<<" tested "<<all<<" open "<<open<<" witnesses "<<wit<<" visits "<<vis<<" sec "<<seconds()<<endl;
 }
}
