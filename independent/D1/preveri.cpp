#include <cstdio>
#include <cstdlib>
#include <cstdint>
#include <array>
#include <algorithm>
#include <fstream>
#include <iostream>
#include <climits>
#include <chrono>
#include <string>
using namespace std;
using i64=long long;
constexpr i64 lim=LLONG_MAX;
void check(bool b){if(!b){cerr<<"NAPAKA"<<endl;exit(1);}}
i64 times(i64 x,i64 y){
 check(x!=-lim-1&&y!=-lim-1);
 if((abs(x)>3000000000LL || abs(y)>3000000000LL)&&y!=0)check(abs(x)<=lim/abs(y));
 return x*y;
}
void inc(i64& a,i64 b){
 if(b>0)check(a<=lim-b);else check(a>=-lim-b);
 a+=b;
}
constexpr int B=80;
using P=array<int,3>;
struct F{
 P p;
 i64 g[6]={},r[3][2]={},X[3][B]={},Y[B]={};
 int t[6]={};
 int id(int v)const{for(int j=0;j<3;j++)if(p[j]==v)return j;check(false);return -1;}
};
int target[6]={21318,-3060,1,121,0,0};
i64 gl[6];
int idx[43][43];
F f[B];
i64 val[B][B][3][3],pair0[B][B],alone[B],row[B][3][21];
int dim,z,h,w;
i64 dot(const i64 *a,const i64*b,int k){
 i64 v=0;
 for(int i=0;i<k;i++)inc(v,times(a[i],b[i]));
 return v;
}
i64 choose2(int r){return r*(r-1)/2;}
i64 choose3(int r){return r*(r-1)*(r-2)/6;}
i64 moment(int r,int j){
 i64 a=121*r,b=a+2*40*choose2(r),c=a+6*40*choose2(r)+6*13*choose3(r);
 return j==2?9*b-3*r*a:27*c-27*r*b+6*r*r*a;
}
void prep(int id){
 char nm[80];sprintf(nm,"cert%02d.txt",id);ifstream in(nm);check(in.good());
 for(auto &r:idx)for(auto &x:r)x=-1;
 int a0;in>>z>>a0>>target[4]>>target[5]>>dim>>h>>w;
 check(z==(id==0)&&0<dim&&dim<=B&&0<=h&&h<=B&&0<=w&&w<=B);
 if(z)check(target[4]==0&&target[5]==0&&a0==0);
 else check(a0+target[4]+target[5]==121);
 cout<<"cert "<<id<<" Z "<<z<<" res "<<a0<<" "<<target[4]<<" "<<target[5]<<" ";
 for(auto &x:gl)in>>x;
 check(gl[2]>=0);
 for(int i=0;i<dim;i++){
  F &u=f[i];u=F{};
  for(auto &a:u.p)in>>a;
  auto p=u.p;
  check(p[0]<=42&&p[1]<=40&&p[0]>=p[1]&&p[1]>=p[2]&&p[2]>=0&&p[0]+p[1]+p[2]==102);
  check(idx[p[0]][p[1]]==-1);idx[p[0]][p[1]]=i;
  for(auto &x:u.g)in>>x;
  check(u.g[2]>=0);
  for(int j=0;j<3;j++){
   for(auto &x:u.r[j])in>>x;
   for(int k=0;k<h;k++)in>>u.X[j][k];
   if(j&&p[j]==p[j-1]){
    for(int k=0;k<2;k++)check(u.r[j][k]==u.r[j-1][k]);
    for(int k=0;k<h;k++)check(u.X[j][k]==u.X[j-1][k]);
   }
  }
  for(int k=0;k<w;k++)in>>u.Y[k];
  for(int a:p){int d=a-34;u.t[0]+=d*d;u.t[1]+=d*d*(d+5);}
  u.t[2]=p[0]>40;u.t[3]=((p[0]-p[1])%3==0);
  u.t[4]=(u.t[3]&&p[0]%3==1);u.t[5]=(u.t[3]&&p[0]%3==2);
  if(z)for(int k=3;k<6;k++)check(!u.g[k]&&!gl[k]);
 }
 check(!in.fail());
 for(int i=0;i<dim;i++){
  auto &u=f[i];
  alone[i]=0;
  for(int k=0;k<6;k++){
   inc(alone[i],times(u.g[k],u.t[k]-target[k]));
   inc(alone[i],times(gl[k],91*u.t[k])); // konstantni del globalne enacbe odstejemo enkrat na mrezo
  }
  for(int a=0;a<3;a++){
   int m=u.p[a];
   for(int j=0;j<2;j++)inc(alone[i],times(u.r[a][j],-moment(m,j+2)));
   for(int x=0;x<=20;x++){
    int d=3*x-m;
    row[i][a][x]=times(u.r[a][0],121*d*d);
    inc(row[i][a][x],times(u.r[a][1],121*d*d*d));
   }
   for(int b=0;b<3;b++)
    inc(alone[i],times(dot(u.X[a],u.X[b],h),m*(u.p[b]-102*(a==b))));
  }
  inc(alone[i],times(dot(u.Y,u.Y,w),-1));
  for(int j=0;j<dim;j++){
   auto &v=f[j];
   auto &e=pair0[i][j];e=times(dot(u.Y,v.Y,w),-242);
   for(int k=0;k<6;k++){
    inc(e,times(u.g[k],121*v.t[k]));
    inc(e,times(v.g[k],121*u.t[k]));
   }
   for(int a=0;a<3;a++)for(int b=0;b<3;b++){
    i64 q=times(dot(u.X[a],v.X[b],h),242);
    inc(e,times(q,u.p[a]*v.p[b]));
    val[i][j][a][b]=times(q,-102);
   }
  }
 }
}
int main(int argc,char**argv){
 auto t0=chrono::steady_clock::now();
 int first=argc>1?atoi(argv[1]):0,last=argc>2?atoi(argv[2]):11;
 for(int it=first;it<=last;it++){
  prep(it);
  ifstream inp(z?"z1.dat":"z0.dat",ios::binary);check(inp.good());
  uint8_t M[9];i64 minimum=lim,n=0,constant=0;
  for(int k=0;k<6;k++)inc(constant,times(gl[k],-target[k]));
  int d[4][9];
  for(int j=0;j<9;j++)for(int u=0;u<4;u++)d[u][j]=u==0?j/3:(j%3+(u-1)*(j/3))%3;
  while(inp.read((char*)M,9)){
   int p[4],t[4][9];i64 L=constant;
   for(int u=0;u<4;u++){
    P a={};
    for(int j=0;j<9;j++){check(M[j]<=20);a[d[u][j]]+=M[j];}
    P b=a;sort(b.begin(),b.end(),greater<int>());
    check(b[0]<=42&&b[1]<=40);p[u]=idx[b[0]][b[1]];check(p[u]>=0);
    const auto &F0=f[p[u]];check(F0.p==b);
    inc(L,alone[p[u]]);
    for(int j=0;j<9;j++){
     t[u][j]=F0.id(a[d[u][j]]);
     inc(L,row[p[u]][t[u][j]][M[j]]);
    }
    for(int v=0;v<u;v++){
     inc(L,pair0[p[u]][p[v]]);
     auto &q=val[p[u]][p[v]];
     for(int j=0;j<9;j++)inc(L,times(q[t[u][j]][t[v][j]],M[j]));
    }
   }
   n++;minimum=min(minimum,L);
   if(L<=0){
    cout<<"L="<<L<<" mreza";for(int j:M)cout<<" "<<j;cout<<endl;return 2;
   }
  }
  check(inp.eof()&&inp.gcount()==0);
  check(n==(z?179378:1572966));
  cout<<"n "<<n<<" min "<<minimum<<" s "<<chrono::duration<double>(chrono::steady_clock::now()-t0).count()<<endl;
 }
}
