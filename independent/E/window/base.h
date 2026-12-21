#pragma once
#include <iostream>
#include <algorithm>
#include <vector>
#include <array>
#include <map>
#include <set>
#include <unordered_map>
#include <cassert>
#include <fstream>
#include <sstream>
#include <chrono>
#ifdef _MSC_VER
#include <intrin.h>
#else
#include <x86intrin.h>
#define __popcnt64 __builtin_popcountll
#define __popcnt __builtin_popcount
#endif
#include <omp.h>
using namespace std;
using V=vector<int>;
using U=unsigned long long;
double start=omp_get_wtime();
double seconds(){return omp_get_wtime()-start;}
struct Mask{
 U l=0,h=0;
 int n()const{return int(__popcnt64(l)+__popcnt64(h));}
 int first()const{return l?int(_tzcnt_u64(l)):64+int(_tzcnt_u64(h));}
 bool has(int i)const{return ((i<64?l:h)>>(i%64))&1;}
 void set(int i){(i<64?l:h)|=1ULL<<(i%64);}
 void reset(int i){(i<64?l:h)&=~(1ULL<<(i%64));}
 Mask operator&(Mask b)const{return {l&b.l,h&b.h};}
 Mask operator|(Mask b)const{return {l|b.l,h|b.h};}
 Mask operator-(Mask b)const{return {l&~b.l,h&~b.h};}
 bool operator<(Mask b)const{return l!=b.l?l<b.l:h<b.h;}
 bool operator==(Mask b)const{return l==b.l&&h==b.h;}
 explicit operator bool()const{return l||h;}
 V vec()const{V v;for(Mask m=*this;m;){int i=m.first();m.reset(i);v.push_back(i);}return v;}
};
Mask mask(const V& v){Mask a;for(int x:v)a.set(x);return a;}
ostream& operator<<(ostream& o,const V& a){for(int i:a)o<<i<<" ";return o;}
V readv(string l){istringstream in(l);V v;int x;while(in>>x)v.push_back(x);return v;}
int addi(int x,int y){return x+y==0?0:(x%3+y%3)%3+3*addi(x/3,y/3);}
int dot(int x,int y){return x*y==0?0:(x%3*(y%3)+dot(x/3,y/3))%3;}
int neg(int x){return addi(x,x);}
int S[729][729],L[729][729],D[729][729],H[729][729];
Mask full;
void init(int n=243){
 for(int i=0;i<81;i++)full.set(i);
 for(int i=0;i<n;i++)for(int j=0;j<n;j++){
 S[i][j]=addi(i,j);L[i][j]=neg(S[i][j]);D[i][j]=addi(i,neg(j));H[i][j]=dot(i,j);}
}
bool cap(const V& v){bool mark[729]={};for(int i:v){if(mark[i])return false;mark[i]=true;}
 for(int i:v)for(int j:v)if(i<j&&mark[L[i][j]])return false;return true;}
V dirs(int n){V v;for(int x=1;x<n;x++)if(x<neg(x))v.push_back(x);return v;}
V extend(const V& v,int n){vector<bool> ok(n,true);for(int x:v)for(int y:v)ok[L[x][y]]=false;V r;for(int i=0;i<n;i++)if(ok[i])r.push_back(i);return r;}
using Map=array<unsigned char,243>;
Map ident(int n){Map a={};for(int i=0;i<n;i++)a[i]=(unsigned char)i;return a;}
V act(const Map& f,const V& v){V b;for(int i:v)b.push_back(f[i]);sort(b.begin(),b.end());return b;}
struct Obj{
 int n;
 V a;
 U c[243]={},key=0;
 Obj(const V& v,int nn=81):n(nn),a(v){
  for(int x:a)c[x]=1ULL<<63;
  for(int d:dirs(n)){
   int p[3]={};for(int x:a)p[H[d][x]]++;
   for(int i=0;i<3;i++){U u=p[i]*4096+min(p[(i+1)%3],p[(i+2)%3])*64+max(p[(i+1)%3],p[(i+2)%3]);
    u=(u^(u>>7))*0x9e3779b97f4a7c15ULL;u=(u^(u>>29))*0xd6e8feb86659fd93ULL;
    key+=u;
    for(int x=0;x<n;x++)if(H[d][x]==i)c[x]+=u;
   }
  }
  for(int i=0;i<n;i++)key+=c[i]*c[i];
 }
};
struct Iso{
 const Obj &a,&b;
 bool all;vector<Map> ans;
 int X[243],Y[243];bool used[243]={};
 bool go(int m){
  if(m==a.n){Map f={};for(int i=0;i<m;i++)f[X[i]]=(unsigned char)Y[i];
   if(act(f,a.a)!=b.a)return false;
   ans.push_back(f);return !all;}
  int x=-1,k=10000;
  for(int i:a.a)if(!used[i]){int r=0;for(int j:a.a)r+=a.c[j]==a.c[i];if(r<k)k=r,x=i;}
  if(x==-1){for(int i=0;i<a.n;i++)if(!used[i]){x=i;break;}}
  if(!m){X[0]=x;used[x]=true;for(int y:b.a)if(a.c[x]==b.c[y]){Y[0]=y;if(go(1))return true;}used[x]=false;return false;}
  int z=D[x][X[0]];
  for(int i=0;i<m;i++){used[X[m+i]=S[X[i]][z]]=true;used[X[2*m+i]=D[X[i]][z]]=true;}
  for(int y=0;y<a.n;y++)if(a.c[x]==b.c[y]){
   int w=D[y][Y[0]],i=0;
   for(;i<m;i++)if(y==Y[i]||a.c[X[m+i]]!=b.c[Y[m+i]=S[Y[i]][w]]||a.c[X[2*m+i]]!=b.c[Y[2*m+i]=D[Y[i]][w]])break;
   if(i==m&&go(3*m))return true;
  }
  for(int i=m;i<3*m;i++)used[X[i]]=false;return false;
 }
 Iso(const Obj& x,const Obj& y,bool al=false):a(x),b(y),all(al){if(a.key==b.key)go(0);}
};
struct Types{
 int n;vector<Obj> obs;unordered_map<U,V> by;
 Types(int nn=81):n(nn){}
 int add(const V& a,Map* out=nullptr){
  Obj t(a,n);V& ids=by[t.key];
  for(int i:ids){Iso f(t,obs[i]);if(f.ans.size()){if(out)*out=f.ans[0];return i;}}
  if(out)*out=ident(n);
  ids.push_back(int(obs.size()));obs.push_back(t);return ids.back();
 }
 void save(string file){ofstream o(file);for(auto& t:obs)o<<t.a<<"\n";}
 void load(string file){ifstream f(file);string l;while(getline(f,l))add(readv(l));}
};


