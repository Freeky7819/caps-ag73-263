#include <cstdio>
#include <cstdlib>
#include <algorithm>
#include <array>
#include <vector>
#include <cstdint>
#include <functional>
using namespace std;
using P=array<int,3>;
P ord(P p){if(p[0]<p[1])swap(p[0],p[1]);if(p[1]<p[2])swap(p[1],p[2]);if(p[0]<p[1])swap(p[0],p[1]);return p;}
bool ok(P p,int n,char k){
 int a=p[0],b=p[1],c=p[2];
 if(k=='D')return b<=41&&(n!=101||a<43||b<=39);
 if(k=='U')return true;
 int e=k=='T',d=112-n+e;
 bool canO=(a<=40+e && b<=36+e && c>=36-d && max(0,a-40)+max(0,b-36)+max(0,c-36)<=e);
 bool canS=(c<=22+e && b>=45-d && c>=22-d);
 return canO||canS;
}
bool compat(P p,int n){
 if(n>=102)return ok(p,n,n<=103?'T':'H');
 if(n==101)return ok(p,n,'T')||ok(p,n,'D');
 return true;
}
int main(int argc,char **argv){
 int r=atoi(argv[1]),s=atoi(argv[2]),R=atoi(argv[3]),S=atoi(argv[4]);
 char *mode=argv[5];int lo=264-R-S;
 P p={r,s,264-r-s};
 vector<P> row[3];
 for(int i=0;i<2;i++)for(int x=0;x<=45;x++)for(int y=0;y<=45;y++){
  int z=p[i]-x-y;
  if(z<0||z>45||(!i&&(x<y||y<z))||(i==1&&(x<y||x<z)))continue;
  if(!ok(ord({x,y,z}),p[i],mode[i])) continue;
  row[i].push_back({x,y,z});
 }
 FILE* file=fopen(argv[6],"wb");long long k=0;
 int W[115][115];FILE* wfile=fopen(argv[7],"rb");fread(W,sizeof(W),1,wfile);fclose(wfile);
 for(P A:row[0])for(P B:row[1]){
  if(p[0]==p[1]&&mode[0]==mode[1]&&A<ord(B))continue;
  int left[3]={},right[3]={45,45,45};
  for(int j=0;j<3;j++)for(int h=0;h<3;h++){
   int u=A[(j+h)%3]+B[(j+2*h)%3];
   left[j]=max(left[j],lo-u);right[j]=min(right[j],R-u);
  }
  if(left[0]+left[1]+left[2]>p[2]||right[0]+right[1]+right[2]<p[2]||left[2]>right[2])continue;
  for(int x=left[0];x<=right[0];x++) for(int y=max(left[1],p[2]-x-right[2]);y<=min(right[1],p[2]-x-left[2]);y++){
   P C={x,y,p[2]-x-y};
   P T[3]; bool valid=true;int cost=0;
   for(int h=0;h<3;h++){
    for(int j=0;j<3;j++)T[h][j]=A[j]+B[(j+h)%3]+C[(j+2*h)%3];
    P U=ord(T[h]);
    int w=W[U[0]][U[1]];
    if(w>100000000){valid=false;break;}
    cost+=w;
    for(int j=0;j<3;j++)
     if(false&&!compat(ord({A[j],B[(j+h)%3],C[(j+2*h)%3]}),T[h][j])){valid=false;break;}
    if(!valid)break;
    T[h]=U;
   }
   if(!valid)continue;
   uint8_t V[18];int i=0;
   for(auto U:{A,B,C,T[0],T[1],T[2]})for(int v:U)V[i++]=v; 
   fwrite(V,18,1,file);k++;
  }
 }
 fclose(file);
}

