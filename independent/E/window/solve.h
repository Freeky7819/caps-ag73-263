#include "cross.h"
using Four=array<Mask,4>;
struct Solve{
 Mask T,U1,V1,W,Z;
 Mask edge[4][4];
 int need;
 Four pools(){
  edge[0][1]=edge[1][0]=W;edge[2][3]=edge[3][2]=Z;
  edge[0][2]=edge[2][0]=U1;edge[1][3]=edge[3][1]=V1;
  edge[0][3]=edge[3][0]=edge[1][2]=edge[2][1]=T;
  return {holes(V1,Z),holes(U1,Z),holes(V1,W),holes(U1,W)};
 }
 V points(const Four& P){
  V v;int j=0;for(auto a:{T,U1,V1,W,P[0],P[1],Z,P[2],P[3]}){for(int x:a.vec())v.push_back(x+81*j);j++;}return v;
 }
 static int size(const Four& P){return P[0].n()+P[1].n()+P[2].n()+P[3].n();}
Four answer;
#include "find.h"
 bool hill(Four p){
  V a,b;
  for(int i:T.vec()){a.push_back(i);b.push_back(i);}
  for(int i:U1.vec())a.push_back(i+81);for(int i:V1.vec())a.push_back(i+162);
  for(int i:W.vec())b.push_back(i+81);for(int i:Z.vec())b.push_back(i+162);
  Solve s=*this;
  for(int i:extend(a,243))(i<81?s.T:i<162?s.U1:s.V1).set(i%81);
  for(int i:extend(b,243))(i<81?s.T:i<162?s.W:s.Z).set(i%81);
  Four r=s.pools();V v=s.points(r);
  if(v.size()!=112||!cap(v))return false;
  int outside=0;for(int i=0;i<4;i++)outside+=(p[i]-r[i]).n();
  return outside<=14;
 }
};

