#include <cstdio>
#include <cstdlib>
#include <algorithm>
#include <array>
#include <vector>
#include <cstdint>
using namespace std;
using P=array<int,3>;
P ord(P p){sort(p.begin(),p.end(),greater<int>());return p;}
int main(int argc,char **argv){
 int N=atoi(argv[1]),r=atoi(argv[2]),L=atoi(argv[3]),a=atoi(argv[4]),b=atoi(argv[5]);
 P p={a,b,N-a-b};
 int lo=max(0,N-2*r);
 vector<P> row[3];
 for(int i=0;i<3;i++)for(int x=0;x<=L;x++)for(int y=0;y<=L;y++){
  int z=p[i]-x-y;
  if(z<0||z>L)continue;
  if(!i&&(x<y||y<z))continue;
  row[i].push_back({x,y,z});
 }
 FILE* file=fopen(argv[6],"wb");long long k=0;
 for(P A:row[0])for(P B:row[1]){
  int left[3]={},right[3]={L,L,L};
  for(int j=0;j<3;j++)for(int h=0;h<3;h++){
   int u=A[(j+h)%3]+B[(j+2*h)%3];
   left[j]=max(left[j],lo-u);right[j]=min(right[j],r-u);
  }
  if(left[0]+left[1]+left[2]>p[2]||right[0]+right[1]+right[2]<p[2])continue;
  for(int x=left[0];x<=right[0];x++) for(int y=max(left[1],p[2]-x-right[2]);y<=min(right[1],p[2]-x-left[2]);y++){
   P C={x,y,p[2]-x-y};
   P T[3]; bool valid=true;
   for(int h=0;h<3;h++){
    for(int j=0;j<3;j++)T[h][j]=A[j]+B[(j+h)%3]+C[(j+2*h)%3];
    T[h]=ord(T[h]);
    if(N==102&&T[h][0]>40) valid=false;
   }
   if(!valid)continue;
   if(p[0]==p[1]&&A<ord(B))continue;
   sort(T,T+3,greater<P>());
   uint8_t V[18];int i=0;
   for(auto U:{A,B,C,T[0],T[1],T[2]})for(int v:U)V[i++]=v; 
   fwrite(V,18,1,file);k++;
  }
 }
 fclose(file);printf("%d %d %d R %d %lld\n",a,b,p[2],r,k);
}
