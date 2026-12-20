#pragma once
#include "bit.hpp"
using Range=vector<pair<int,int>>;
struct Layer{
 unsigned char n[2],m,z[2][20];
 V part(int t)const{return V(z[t],z[t]+n[t]);}
};
struct Core{
 int id,d;V D;vector<Layer> L;Range jobs;Bits links[81];
 void load(istream &f){
   char w;f>>w;assert(w=='D');f>>id;string s;getline(f,s);istringstream r(s);int x;
   while(r>>x)D.push_back(x);d=int(D.size());assert(iscap(D,81));
   for(int i=0;i<81;i++)for(int y:D)links[i].add(th[i][y]);
   while(f>>ws&&f.peek()=='A'){
     int k;f>>w>>k;int j=int(L.size());
     for(int i=0;i<k;i++){
       f>>ws;getline(f,s);Layer h={};int u=0;
       for(int a=0;a<(int)s.size();){
          if(s[a]<'0'||s[a]>'9'){a++;continue;}
          int y=0;while(a<(int)s.size()&&s[a]>='0'&&s[a]<='9')y=10*y+s[a++]-48;
          if(!u)h.n[0]=y;else if(u<=h.n[0])h.z[0][u-1]=y;else h.z[1][h.n[1]++]=y;u++;
       }
       h.m=h.n[0]+h.n[1]+d;assert(h.m>=40&&h.m<=45&&h.n[1]<=h.n[0]&&h.n[0]<=20);
       assert(L.empty()||L.back().m>=h.m);L.push_back(h);
     }
     jobs.emplace_back(j,int(L.size()));
   }
 }
};
inline int upperMatch(Bits a,Bits b,const Bits *m){
 if(a.count()>b.count())swap(a,b);
 int ub=a.count()+b.count();while(a.x||a.y){
   Bits z=m[a.take()]&b;
   if(z.x||z.y){b.del(z.take());--ub;}
 }
 return ub;
}
inline int goal=104, threshold=41,cut=16;
struct Limits{
 int R,axis[2],down[2],diag;
 int d;const Layer *p,*q;
 bool setup(int h,const Layer&pp,const Layer&qq){
   d=h;p=&pp;q=&qq;int a=p->m,b=q->m; // a <= b
   R=goal-a-b+d;diag=a-d;
   if(2*diag<R)return false;
   for(int i=0;i<2;++i){
     int x=p->n[1-i],y=q->n[1-i];
     axis[i]=b-x;down[i]=(y>=cut?a:b)-y;
     if(b==40 && i==0)axis[0]=22-x;
   }
   return true;
 }
 bool possible(const int *s)const{
   if(p->m==40&&q->m==40){
     int r=axis[0],v=axis[1];
     int l=max(0,r-s[1]),h=min(s[0],r),g=max(0,v-s[3]),k=min(s[2],v);
     if(l>h||g>k)return false;
     // l <= x <= h, g <= y <= k; L<=x+y<=U, D<=x-y<=T
     int L=R-down[1],U=down[0],D=r-diag,T=diag-v;
     if(L>U||D>T||l+g>U||h+k<L||l-k>T||h-g<D)return false;
     if(2*l>U+T||2*h<L+D||2*g>U-D||2*k<L-T)return false;
   }
   if(min(diag,s[0]+s[3])+min(diag,s[1]+s[2])<R)return false;
   if(min(axis[0],s[0]+s[1])+min(axis[1],s[2]+s[3])<R)return false;
   if(min(down[0],s[0]+s[2])+min(down[1],s[1]+s[3])<R)return false;
   return true;
 }
};
struct ScanStats{
 U all=0,base=0,size=0,opp=0,cross=0,other=0,finals=0,nodes=0;
 void add(const ScanStats &s){all+=s.all;base+=s.base;size+=s.size;opp+=s.opp;cross+=s.cross;other+=s.other;finals+=s.finals;nodes+=s.nodes;}
};
inline ostream& operator<<(ostream& o,const ScanStats &s){return o<<s.all<<" "<<s.base<<" "<<s.size<<" "<<s.opp<<" "<<s.cross<<" "<<s.other<<" "<<s.finals<<" "<<s.nodes;}
struct Row{
 Bits ban[2][81];
 void start(const Layer&a){
   for(int i=0;i<2;i++)for(int x=0;x<81;x++){
     Bits z;for(int j=0;j<a.n[i];j++)z.add(th[x][a.z[i][j]]);ban[i][x]=z;
   }
 }
 void cells(const Layer&b,Bits *s)const{
   for(int j=0;j<2;j++){
     Bits f=full,g=full;
     for(int k=0;k<b.n[j];k++){int x=b.z[j][k];f=f-ban[0][x];g=g-ban[1][x];}
     s[j]=f;s[j+2]=g;
   }
 }
};

inline int capsBound(Bits z,int budget=0){
 int sz=z.count();if(sz<=2||sz-budget>=34)return min(20,sz);
 int w[81],n=0;
 while(z.x||z.y){
   int x=z.take(),old=n;
   for(int i=0;i<n;++i){int u=th[x][w[i]];if(z.has(u)){
     --sz;z.del(u);w[i]=w[--n];break;
   }}
   if(n==old)w[n++]=x;
 }
 return min(20,sz);
}
struct State{
 Bits avail[4],used[4];
};
struct Solver{
 const Bits* edges[4][4];Limits t;ScanStats *st;
 const Core *core;int pi,qj;int lower[4];int level=0;
 bool bound(int *u)const{
   if(!t.possible(u))return false;
   for(int i=0;i<4;i++)if(u[i]<lower[i])return false;
   return true;
 }
 int cover(const State&v,int inc){
   // Greedily extend edges to triangles and tetrahedra, in cell order.
   Bits rem[4];for(int i=0;i<4;i++)rem[i]=v.avail[i];
   int ub=inc; 
   for(int i=0;i<3;i++){
     Bits singles;
     while(rem[i].x||rem[i].y){
       int x=rem[i].take();
       int j=i+1;
       for(;j<4;j++){
         Bits pairset=rem[j]&edges[i][j][x];if(!pairset.x&&!pairset.y)continue;
         int y=pairset.take();rem[j].del(y);
         for(int k=j+1;k<4;k++){
           Bits tri=rem[k]&edges[i][k][x]&edges[j][k][y];
           if(!tri.x&&!tri.y)continue;
           int z=tri.take();rem[k].del(z);
           if(k==2){
              Bits four=rem[3]&edges[i][3][x]&edges[j][3][y]&edges[2][3][z];if(four.x||four.y)rem[3].del(four.take());
           }
           break;
         }
         ++ub;break;
       }
       if(j==4)singles.add(x);
     }
     ub+=capsBound(singles);
   }
   return ub+capsBound(rem[3]);
 }
 void result(const State &v);
 void dfs(State v,int inc,bool root){
   ++st->nodes;
   int u[4],f[4];for(int i=0;i<4;++i){
     int r=v.used[i].count();f[i]=r;u[i]=min(20,r+v.avail[i].count());if(u[i]<lower[i])return;
   }
   if(!t.possible(u))return;
   if(f[0]+f[1]>t.axis[0]||f[2]+f[3]>t.axis[1]||f[0]+f[2]>t.down[0]||f[1]+f[3]>t.down[1]||
      f[0]+f[3]>t.diag||f[1]+f[2]>t.diag)return;
   if(cover(v,inc)<t.R)return;
   if(root)++st->other;
   int best=0,bi=-1,bx=-1;
   for(int i=0;i<4;i++){
     Bits r=v.avail[i];while(r.x||r.y){
       int x=r.take(),score=0;
       for(int j=0;j<4;j++)if(i!=j)score+=(edges[i][j][x]&v.avail[j]).count();
       if(score>best){best=score;bi=i;bx=x;}
     }
   }
   if(!best){
     // No cross edges. Find a forbidden triple with at least two unchosen vertices.
     for(int i=0;i<4&&bi<0;i++){
       Bits r=v.avail[i];while((r.x||r.y)&&bi<0){
         int x=r.take();Bits z=r;
         while(z.x||z.y){
           int w=th[x][z.take()];if(z.has(w)||v.used[i].has(w)){bi=i;bx=x;break;}
         }
       }
     }
     if(bi<0){result(v);return;}
   }
   v.avail[bi].del(bx);State q=v;
   for(int j=0;j<4;j++)if(j!=bi)q.avail[j]=q.avail[j]-edges[bi][j][bx];
   Bits taken=q.used[bi];while(taken.x||taken.y)q.avail[bi].del(th[bx][taken.take()]);
   q.used[bi].add(bx);
   dfs(q,inc+1,false);
   dfs(v,inc,false);
 }
 void run(const Core &c,const Row &row,int i,int j,ScanStats &stats){
   st=&stats;++st->all;
   const Layer &p=c.L[i],&q=c.L[j];if(!t.setup(c.d,p,q))return;
   ++st->base;State v={};row.cells(q,v.avail);
   int u[4];for(int l=0;l<4;l++){
     u[l]=min(20,v.avail[l].count());
     lower[l]=max(0,(2*t.R-t.diag-t.axis[1-l/2]-t.down[1-l%2]+1)/2);
   }
   if(!bound(u))return;
   ++st->size;
   for(int l=0;l<4;l++)u[l]=capsBound(v.avail[l]);
   if(!bound(u))return;
   ++st->opp;
   if(q.m==40){
     if(upperMatch(v.avail[0],v.avail[1],row.ban[1])<t.axis[0])return;
     if(upperMatch(v.avail[2],v.avail[3],row.ban[0])<t.axis[1])return;
   }
   int x=upperMatch(v.avail[1],v.avail[2],c.links);
   if(x<t.R-t.diag||min(t.diag,x)+u[0]+u[3]<t.R)return;
   ++st->cross;
   Row col;col.start(q);
   for(int l=0;l<4;l++){
     edges[l][l^1]=row.ban[1-l/2];edges[l][l^2]=col.ban[1-l%2];edges[l][l^3]=c.links;
   }
   core=&c;pi=i;qj=j;
   dfs(v,0,true);
 }
};
