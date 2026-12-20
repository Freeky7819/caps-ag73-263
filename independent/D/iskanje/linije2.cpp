#include <cstdio>
#include <cstdlib>
#include <algorithm>
#include <array>
#include <vector>
#include <cstdint>
#include <set>
#include <functional>
using namespace std;
using P=array<int,3>;
using M=array<P,3>;
P ord(P p){sort(p.begin(),p.end(),greater<int>());return p;}
P rows(M m){P p={};for(int i=0;i<3;i++)for(auto j:m[i])p[i]+=j;return p;}
M trans(M m){for(int i=0;i<3;i++)for(int j=0;j<i;j++)swap(m[i][j],m[j][i]);return m;}
int dir(int u,int i,int j){return u==0?i:(j+(u-1)*i)%3;}
M change(M m,int u,int v){
 M t;
 for(int i=0;i<3;i++)for(int j=0;j<3;j++)t[dir(u,i,j)][dir(v,i,j)]=m[i][j];
 return t;
}
P P0={40,40,22},Q={40,39,23};
set<array<int,5>> bad;
bool isbad(M m,P p,P q){
 if(p<q){m=trans(m);swap(p,q);}
 P a=rows(m),b=rows(trans(m));array<int,5> best={};
 for(int i=0;i<3;i++)if(a[i]==p[0])for(int j=0;j<3;j++)if(b[j]==q[0])
 for(int k=0;k<3;k++)if(k!=i&&a[k]==p[1])for(int l=0;l<3;l++)if(j!=l&&b[l]==q[1]){
  array<int,5> b0={(p==Q)+(q==Q),m[i][j],m[i][l],m[k][j],m[k][l]};
  best=max(best,b0);
  if(p==q){swap(b0[2],b0[3]);best=max(best,b0);}
 }
 return bad.count(best);
}
int main(int argc,char **argv){
 FILE* bf=fopen("mreze.txt","r");char s[10];array<int,5> t;
 while(fscanf(bf,"%s%d%d%d%d",s,&t[1],&t[2],&t[3],&t[4])==5){
  t[0]=(s[0]=='Q')+(s[1]=='Q');bad.insert(t);
 }
 fclose(bf);
 bool Z=atoi(argv[1]);FILE* f=fopen(Z?"z1.dat":"z0.dat","wb");
 long long n=0,skips=0;
 for(int a=34;a<=42;a++)for(int b=(103-a)/2;b<=min(40,a);b++){
  P p={a,b,102-a-b};
  if(Z&&(a-b)%3)continue;
  vector<P> row[3];
  for(int i=0;i<3;i++)for(int x=0;x<=20;x++)for(int y=0;y<=20;y++){
   int z=p[i]-x-y;
   if(z<0||z>20||(!i&&(x<y||y<z)))continue;
   row[i].push_back({x,y,z});
  }
  long long cnt=0;int r=min(a,40);
  for(P A:row[0])for(P B:row[1]){
   if(a==b&&A<ord(B))continue; if(B[0]<max(B[1],B[2])) continue; if(A[1]==A[2]&&B[1]<B[2])continue; if(A[0]==A[1]&&A[1]!=A[2]&&B[1]<B[2])continue;
   int left[3]={},right[3]={20,20,20};
   for(int j=0;j<3;j++)for(int h=0;h<3;h++){
    int u=A[(j+h)%3]+B[(j+2*h)%3];
    left[j]=max(left[j],102-2*r-u);right[j]=min(right[j],r-u);
   }
   if(left[0]+left[1]+left[2]>p[2]||right[0]+right[1]+right[2]<p[2])continue;
   for(int x=left[0];x<=right[0];x++) for(int y=max(left[1],p[2]-x-right[2]);y<=min(right[1],p[2]-x-left[2]);y++){
    if(left[2]>right[2])continue;
    P C={x,y,p[2]-x-y};
    if(p[1]==p[2]&&ord(B)<ord(C))continue;
    M m={A,B,C};
    P ps[4]={p};
    bool ok=true;
    for(int u=1;u<4;u++){
     P q=ord(rows(change(m,u,0)));ps[u]=q;
     if(q>p||(Z&&(q[0]-q[1])%3)){ok=false;break;}
    }
    if(!ok)continue;
    for(int u=0;u<4;u++)if(ps[u]==P0||ps[u]==Q)for(int v=u+1;v<4;v++)if(ps[v]==P0||ps[v]==Q)
     if(isbad(change(m,u,v),ps[u],ps[v]))ok=false;
    if(!ok){skips++;continue;}
    uint8_t vv[9];int i=0;
    for(auto T:m)for(int v:T)vv[i++]=v; 
    fwrite(vv,9,1,f);n++;cnt++;
   }
  }
  printf("%d,%d %lld\n",a,b,cnt);
 }
 printf("Z=%d n=%lld skips=%lld\n",Z,n,skips);fclose(f);
}

