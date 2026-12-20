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
struct Limits{
 int R,axis[2],down[2],diag;
 int d;const Layer *p,*q;
 bool setup(int h,const Layer&pp,const Layer&qq){
   d=h;p=&pp;q=&qq;int a=p->m,b=q->m; // a <= b
   R=102-a-b+d;diag=a-d;
   if(2*diag<R)return false;
   for(int i=0;i<2;++i){
     int x=p->n[1-i],y=q->n[1-i];
     axis[i]=(x>=16?b:45)-x;down[i]=(y>=16?a:45)-y;
   }
   return true;
 }
 bool possible(const int *s)const{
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
template<class F> inline void pivot(const Core &c,const Row &row,const Layer &p,const Layer &q,ScanStats &st,F callback){
  ++st.all;
  Limits t;if(!t.setup(c.d,p,q))return;
  ++st.base;Bits s[4];row.cells(q,s);
  int b[4];for(int i=0;i<4;i++)b[i]=min(20,s[i].count());
  if(!t.possible(b))return;
  ++st.size;
  int u=upperMatch(s[0],s[3],c.links);
  if(u<t.R-t.diag||min(t.diag,u)+upperMatch(s[1],s[2],c.links)<t.R)return;
  ++st.opp;
  int w=upperMatch(s[0],s[1],row.ban[1]);
  if(w<t.R-t.axis[1]||min(t.axis[0],w)+upperMatch(s[2],s[3],row.ban[0])<t.R)return;
  ++st.cross;
  callback(t,s,b);
}

