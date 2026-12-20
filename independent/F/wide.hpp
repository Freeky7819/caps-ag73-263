#include "geom.hpp"
#ifdef _MSC_VER
#include <intrin.h>
inline int pc(U x){return (int)__popcnt64(x);}
inline int bot(U x){unsigned long r;_BitScanForward64(&r,x);return (int)r;}
#else
inline int pc(U x){return __builtin_popcountll(x);}
inline int bot(U x){return __builtin_ctzll(x);}
#endif
struct Bits{
 U x=0,y=0;
 int count()const{return pc(x)+pc(y);}
 int take(){if(x){int i=bot(x);x&=x-1;return i;}int i=bot(y);y&=y-1;return i+64;}
 bool has(int i)const{return ((i<64?x:y)>>(i&63))&1;}
 void add(int i){(i<64?x:y)|=U(1)<<(i&63);}
 void del(int i){(i<64?x:y)&=~(U(1)<<(i&63));}
 Bits operator&(Bits b)const{return {x&b.x,y&b.y};}
 Bits operator-(Bits b)const{return {x&~b.x,y&~b.y};}
};
Bits full={~U(0),(U(1)<<17)-1},bit[81][81];
int n=40;
struct Search{
 V a;int c[21],b[21];int need[21];Bits keep[81],ok[81];int cmax,cmin;
 U leaf[21]={},large[21]={},passed[21]={},found[21]={};
 Classes sols{243};int id;
 void hit(int d,int s){
   V v=a;for(int i=0;i<d;i++)v.push_back(c[i]+162);for(int i=0;i<s;i++)v.push_back(b[i]+81);
   assert((int)v.size()==n&&iscap(v,243));++found[d];sols.insert(v);
 }
 void pick(int d,int s,int req,Bits f){
   if(!req){hit(d,s);return;}
   while(f.count()>=req){
     int x=f.take();Bits g=f;
     for(int j=0;j<s;j++)g=g-bit[x][b[j]];
     b[s]=x;pick(d,s+1,req-1,g);
   }
 }
 // Find mutually disjoint lines, giving a quick upper bound.
 inline bool poss(Bits f,int extra){
    int w[81],s=0;
    while(f.x||f.y){
      int x=f.take(),j=0,old=s;
      for(;j<s;j++){
         int y=th[x][w[j]];
         if(f.has(y)){if(--extra<0)return false;f.del(y);w[j]=w[--s];break;}
      }
      if(old==s)w[s++]=x;
    }
    return true;
 }
 inline void test(int d,Bits f){
   int r=need[d];int extra=f.count()-r;
   ++leaf[d];if(extra<0)return;++large[d];
   if(!poss(f,extra))return;
   ++passed[d];pick(d,0,r,f);
 }
 void extendC(int d,Bits todo,Bits f){
   while(todo.x||todo.y){
     int x=todo.take();Bits g=f&keep[x];
     if(d+1>=cmin){c[d]=x;test(d+1,g);}
     if(d+1==cmax||g.count()<need[cmax])continue;
     Bits z=todo&ok[x];for(int j=0;j<d;++j)z=z-bit[x][c[j]];
     c[d]=x;extendC(d+1,z,g);
   }
 }
 void run(){
   int h=(int)a.size();cmin=cmax=-1;
   for(int t=0;t<=8;t++){
     int r=n-h-t;
     if(r>h||r<t)continue;
     int e=h*h+r*r+t*t-h*r-r*t-h*t;
     int z=(3*h-n)*(3*r-n)*(n-3*t)/2;
     if(e&&z*(243-n)>=(n*n-243)*e){
       need[t]=r;if(cmin<0)cmin=t;cmax=t;
     }
   }
   assert(cmin>=0);for(int d=cmin;d<=cmax;d++)assert(need[d]==n-h-d);
   for(int x=0;x<81;x++){keep[x]=full;for(int y:a)keep[x].del(th[x][y]);}
   if(cmin==0)test(0,full);
   if(cmax==0)return;
   c[0]=0;if(cmin<=1)test(1,keep[0]);if(cmax==1)return;
   auto group=autlin(a,81);
   for(int delta:dirs(81)){
     bool low=true;for(auto &u:group)if(min(u[delta],neg[u[delta]])<delta){low=false;break;}
     if(!low)continue;
     for(int x=0;x<81;x++){
       ok[x]=Bits{};
       for(int y=0;y<81;y++){
         bool allowed=true;
         for(auto &u:group)if(u[su[y][x]]<delta||u[su[x][y]]<delta){allowed=false;break;}
         if(allowed)ok[x].add(y);
       }
     }
     c[1]=delta;Bits f=keep[0]&keep[delta];
     if(cmin<=2)test(2,f);
     if(cmax>2)extendC(2,(ok[0]&ok[delta])-bit[0][delta],f);
   }
 }
};

