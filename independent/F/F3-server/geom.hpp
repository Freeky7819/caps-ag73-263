#pragma once
#include <algorithm>
#include <array>
#include <cassert>
#include <chrono>
#include <cmath>
#include <cstdio>
#include <cstdlib>
#include <iostream>
#include <fstream>
#include <sstream>
#include <map>
#include <set>
#include <vector>
#include <string>
#include <numeric>
#include <cstdint>
#include <utility>
#include <unordered_map>
#include <unordered_set>
#include <functional>
#ifdef _OPENMP
#include <omp.h>
#endif
using namespace std;
using V=vector<int>;
using U=uint64_t;
struct Timer{
  chrono::steady_clock::time_point t=chrono::steady_clock::now();
  double get()const{return chrono::duration<double>(chrono::steady_clock::now()-t).count();}
};
constexpr int pw(int n){return n==0?1:pw(n-1)*3;}
constexpr int dot3(int x,int y){return x&&y?((x%3)*(y%3)+dot3(x/3,y/3))%3:0;}
constexpr int add3(int x,int y){return x&&y?((x%3+y%3)%3+3*add3(x/3,y/3)):x+y;}
const int MX=729;
inline int ad[MX][MX], su[MX][MX], th[MX][MX], neg[MX], dr[MX][MX], dt[MX][MX];
inline void init(int N=MX){
 for(int i=0;i<N;++i)neg[i]=add3(i,i);
 for(int i=0;i<N;++i)for(int j=0;j<N;++j){
   ad[i][j]=add3(i,j); th[i][j]=neg[ad[i][j]]; su[i][j]=add3(i,neg[j]);
   dr[i][j]=min(su[i][j],neg[su[i][j]]); dt[i][j]=dot3(i,j);
 }
}
inline V freepts(const V &v,int n){
 bool z[MX]={};
 for(int x:v)for(int y:v)z[th[x][y]]=true;
 V r;for(int x=0;x<n;x++) if(!z[x])r.push_back(x);return r;
}
inline bool iscap(const V& v,int n){
 bool z[MX]={};for(int x:v){if(x<0||x>=n||z[x])return false;z[x]=1;}
 for(int x:v)for(int y:v)if(x!=y&&z[th[x][y]])return false;
 return true;
}
inline ostream& operator<<(ostream& o,const V &x){
 for(int i=0;i<int(x.size());++i)o<<(i?" ":"")<<x[i];return o;
}
inline vector<V> readcaps(string fn){
 ifstream in(fn);if(!in){cerr<<"Missing "<<fn<<endl;exit(2);} string s;vector<V> q;
 while(getline(in,s)){istringstream r(s);int x;V v;while(r>>x)v.push_back(x);if(v.size())q.push_back(v);}
 return q;
}
inline V dirs(int n){V z;for(int x=1;x<n;++x)if(x<neg[x])z.push_back(x);return z;}
inline array<int,3> profile(const V&v,int d){
 array<int,3> r={};for(int x:v)++r[dt[x][d]];sort(r.begin(),r.end(),greater<int>());return r;
}
inline V signature0(const V&v,int n){
 V r;for(int d:dirs(n)){auto p=profile(v,d);r.push_back(p[0]*100+p[1]);}sort(r.begin(),r.end());return r;
}
// Point and pair colours are necessary conditions only. Each isomorphism
// is finally checked on every point of the source set.
struct Shape {
 V v;int n;V col; int dif[MX]={},sec[MX]={};
 vector<V> edge;
 Shape(const V &w,int N):v(w),n(N){
   for(int a:v)for(int b:v)if(a<b){++dif[dr[a][b]];++sec[th[a][b]];}
   for(int a:v){
     V row;for(int b:v)row.push_back(64*dif[dr[a][b]]+sec[th[a][b]]);
     edge.push_back(row);sort(row.begin(),row.end());
     unsigned h=0;for(int j:row)h=h*239017u+j;col.push_back(int(h));
   }
 }
 V key()const{V c=col;sort(c.begin(),c.end());return c;}
};
inline V spanadd(const V &s,int y){
 V v=s;for(int x:s)v.push_back(ad[x][y]);for(int x:s)v.push_back(su[x][y]);return v;
}
inline vector<V> isos(const Shape &a,const Shape &b,bool all=false){
 vector<V> out; int n=a.n,k=(int)a.v.size();
 if(k!=(int)b.v.size()||a.key()!=b.key())return out;
 V frame; V span={0}; bool seen[MX]={};seen[0]=1;
 while(int(span.size())<n||frame.empty()){
   int best=k+1,ix=-1;
   for(int i=0;i<k;++i){
     if(!frame.empty()&&seen[su[a.v[i]][a.v[frame[0]]]])continue;
     int cnt=0;for(int j=0;j<k;++j)if(a.col[j]==a.col[i]){
       bool ok=1;for(int f:frame)if(a.edge[f][i]!=a.edge[f][j]){ok=0;break;}cnt+=ok;
     }
     if(cnt<best){best=cnt;ix=i;if(best==1)break;}
   }
   assert(ix>=0);
   if(!frame.empty()){span=spanadd(span,su[a.v[ix]][a.v[frame[0]]]);for(int x:span)seen[x]=1;}
   frame.push_back(ix);
 }
 int origin=a.v[frame[0]];
 V target;int mask[MX]={};for(int x:b.v)mask[x]=1;
 V coord(n); for(int i=0;i<n;++i)coord[ad[span[i]][origin]]=i;
 function<bool(const V&)> rec=[&](const V &im){
   int m=(int)target.size();
   if(m==int(frame.size())){
     int o=b.v[target[0]];
     for(int x:a.v)if(!mask[ad[im[coord[x]]][o]])return false;
     V f(n);for(int x=0;x<n;++x)f[x]=ad[im[coord[x]]][o];
     out.push_back(move(f));return !all;
   }
   int i=frame[m];
   for(int j=0;j<k;++j)if(a.col[i]==b.col[j]){
      bool ok=1;for(int l=0;l<m;++l)if(a.edge[i][frame[l]]!=b.edge[j][target[l]]){ok=0;break;}
      if(!ok)continue;
      int y=m?su[b.v[j]][b.v[target[0]]]:0;
      if(m&&find(im.begin(),im.end(),y)!=im.end())continue;
      target.push_back(j);bool res=m?rec(spanadd(im,y)):rec(im);target.pop_back();
      if(res)return true;
   }
   return false;
 };
 rec({0});return out;
}
struct Classes{
 int n;vector<Shape> list;map<V,V> keys;
 Classes(int N):n(N){}
 bool insert(const V&v){
  Shape a(v,n);V &u=keys[a.key()];
  for(int j:u)if(!isos(a,list[j]).empty())return false;
  u.push_back((int)list.size());list.push_back(move(a));return true;
 }
};
inline vector<V> autlin(const V&v,int n){
 Shape t(v,n);auto g=isos(t,t,true);
 for(auto &f:g){int x=f[0];for(int &y:f)y=su[y][x];}
 sort(g.begin(),g.end());g.erase(unique(g.begin(),g.end()),g.end());return g;
}
