#include "fast.h"
struct Fiber{U a,b;int key,n;};
struct Test{
 V a,b;int da,db,need;
 int m[243],aa[243][8],bb[243][8];
 U reps=0,passed=0,hist[20]={};
 ofstream &out;
 bool solve(Fiber *F,int count,int want,U x,U y,int p,int q){
  if(want<=0)return true;
  int rem=p+q;
  if(count<want||rem==0)return false;
  // choose a hole with maximum residual matching size
  Fiber G[243];
  for(int j=count-1;j>=want-1;j--){
   Fiber f=F[j];int n=f.n;U ax=f.a&~x,by=f.b&~y;
   int t=0;
   for(int i=0;i<j;i++){
    Fiber u=F[i];
    if(u.n>rem-n){
     int r=u.n-(rem-n);
     if(min(p,int(__popcnt64(u.a&ax)))+min(q,int(__popcnt64(u.b&by)))<r)continue;
    }
    G[t++]=u;
   }
   if(t<want-1)continue;
   if(want==1)return true;
   U l[8],r[8];int d=0;
   for(int i=0;i<m[f.key];i++){
    U z=1ULL<<aa[f.key][i],w=1ULL<<bb[f.key][i];if(!(x&z)&&!(y&w))l[d]=z,r[d++]=w;
   }
   assert(d==n);
   for(int z=0;z<(1<<n);z++){
    int c=int(__popcnt(z));if(c>p||n-c>q)continue;
    U xx=x,yy=y;
    for(int i=0;i<n;i++)if(z&(1<<i))xx|=l[i];else yy|=r[i];
    Fiber R[243];int e=0,want1=want-1;
    for(int i=0;i<t;i++){
     if(t-i+e<want1)break;
     Fiber u=G[i];int h=u.n-int(__popcnt64(u.a&(xx^x))+__popcnt64(u.b&(yy^y)));
     if(h>rem-n)continue;
     int k=u.key;h=0;
     for(int s=0;s<m[k];s++)h+=!((xx>>aa[k][s])&1)&&!((yy>>bb[k][s])&1);
     if(h==0){if(--want1==0)return true;}
     else if(h<=rem-n){u.n=h;R[e++]=u;}
    }
    if(e>=want1&&solve(R,e,want1,xx,yy,p-c,q-n+c))return true;
   }
  }
  return false;
 }
 void operator()(const Map& f){
  reps++;int d=da+db;
  memset(m,0,sizeof m);
  for(int i=0;i<a.size();i++)for(int j=0;j<b.size();j++)m[L[a[i]][f[b[j]]]]++;
  int sz[10]={};for(int i:m)if(i<=d)sz[i]++;
  hist[min(sz[0],19)]++;
  int cnt=0,off[10];for(int i=1;i<=d;i++)off[i]=cnt,cnt+=sz[i];
  if(cnt+sz[0]<need)return;
  Fiber F[243];int id[243];
  for(int k=0;k<243;k++)if(m[k]&&m[k]<=d){id[k]=off[m[k]]++;F[id[k]]={0,0,k,m[k]};m[k]=0;}
  for(int i=0;i<a.size();i++)for(int j=0;j<b.size();j++){
   int u=L[a[i]][f[b[j]]];if(m[u]>d)continue;
   Fiber& v=F[id[u]];v.a|=1ULL<<i;v.b|=1ULL<<j;
   aa[u][m[u]]=i;bb[u][m[u]++]=j;
  }
  if(solve(F,cnt,need-sz[0],0,0,da,db)){
   passed++;
   #pragma omp critical
   {out<<act(f,b)<<endl;}
  }
 }
};
int main(int argc,char** argv){
 init();int r=atoi(argv[1]),s=atoi(argv[2]),da=atoi(argv[3]),db=atoi(argv[4]),need=atoi(argv[5]);assert(da+db<=8);
 Types u(243),v(243);u.load("g"+to_string(r));v.load("g"+to_string(s));V a=u.obs[0].a,b=v.obs[0].a;
 b=Orient::rebasis(b);Orient gl(a,b);ofstream out(argv[6]);
 U total=0,hits=0;int done=0;
 #pragma omp parallel for schedule(dynamic) num_threads(7)
 for(int k=1;k<=int(gl.pairs.size());k++){
  if(argc>7&&k>atoi(argv[7]))continue;
  Test cb={a,b,da,db,need,{},{},{},0,0,{},out};gl.run(k,cb);
  #pragma omp critical
  {total+=cb.reps;hits+=cb.passed;done++;
   if(cb.reps)cout<<"pair "<<k<<" reps "<<cb.reps<<" pass "<<cb.passed<<" hist ";if(cb.reps){for(U z:cb.hist)cout<<z<<" ";cout<<"sec "<<seconds()<<endl;}}
 }
 cout<<"total "<<total<<" passed "<<hits<<" done "<<done<<" sec "<<seconds()<<endl;
}
