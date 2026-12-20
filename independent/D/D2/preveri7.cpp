#include <algorithm>
#include <array>
#include <chrono>
#include <climits>
#include <fstream>
#include <iostream>
#include <string>
#include <vector>
#include <cstdlib>
using namespace std;
using P=array<int,3>;
using I=long long;
constexpr I unit=10000000;
void check(bool b){if(!b){cerr<<"NAPAKA"<<endl;exit(1);}}
I mul(I a,I b){check(a>LLONG_MIN&&b>LLONG_MIN&&(!b||abs(a)<=LLONG_MAX/abs(b)));return a*b;}
I add(I a,I b){check(b>0?a<=LLONG_MAX-b:a>=-LLONG_MAX-b);return a+b;}
P ord(P p){sort(p.begin(),p.end(),greater<int>());return p;}
int sq(int x){return x*x;}
int D(P p){int v=0;for(int a:p)v+=sq(a-88)*(a-76);return v;}
int S(P p){int v=0;for(int a:p)v+=sq(a-88);return v;}
bool strong(P p){return 169224LL*D(p)<50424LL*S(p);}
I power(int n,int j){
 I a=364*n,b=a+121LL*n*(n-1),c=a+363LL*n*(n-1)+40LL*n*(n-1)*(n-2);
 return j==2?9*b-3*n*a:27*c-27*n*b+6*n*n*a;
}
struct Weights {
 I r2=0,r3=0,sp=0,ex=0,up=0,lo=0,cp=0,cm=0;
};
struct Row{P a;I y;};
vector<Row> rows(int r,char mode,Weights w,int i){
 vector<Row> out;
 for(int x=0;x<=45;x++)for(int y=0;y<=45;y++){
  int z=r-x-y;
  if(z<0||z>45||(i==0&&(x<y||y<z))||(i==1&&(x<y||x<z)))continue;
  P p={x,y,z};auto v=ord(p);
  int a=v[0],b=v[1],c=v[2];I L=0;
  for(int m:p){
   int t=3*m-r;
   L=add(L,mul(w.r2,t*t));L=add(L,mul(w.r3,t*t*t));
  }
  if(mode=='U')out.push_back({p,L});
  if(mode=='D'&&b<=41&&(r!=101||a<43||b<=39))
   out.push_back({p,add(L,a>=42?w.ex:0)});
  if(mode=='T'){
   int d=113-r;
   if(c>=36-d && max(a-40,0)+max(b-36,0)+max(c-36,0)<=1)out.push_back({p,L});
   if(c<=23&&c>=22-d&&b>=45-d){
    I t=add(L,w.sp);
    t=add(t,mul(add(w.up,-w.lo),sq(45-a)+sq(45-b)+2*sq(22-c)));
    t=add(t,mul(add(w.cp,-w.cm),c));out.push_back({p,t});
   }
  }
 }
 for(auto u:out)check(abs(u.y)<=10000000000000000LL);
 return out;
}
void solve(int a,string mode){
 P p={a,200-a,64};
 bool same=p[0]==p[1]&&mode[0]==mode[1];
 mode+='U';
 ifstream in("dual"+to_string(a)+mode.substr(0,2)+".txt");
 check(in.good());
 auto read=[&](){I v=0;in>>v;check(in.good()&&-1000000000000LL<=v&&v<=1000000000000LL);return v;};
 auto neg=[&](){I y=read();check(y<=0);return y;};
 I L0=read();Weights w[3];
 for(int i=0;i<3;i++){
  if(same&&i==1)continue;
  w[i].r2=read();w[i].r3=read();
  if(mode[i]=='T')w[i].sp=read();
 }
 for(int i=0;i<2;i++){
  if(same&&i==1){w[1]=w[0];continue;}
  auto &v=w[i];
  if(mode[i]=='D')v.ex=neg();
  if(mode[i]=='T'){v.up=neg();v.lo=neg();v.cp=neg();v.cm=neg();}
 }
 string junk;check(!(in>>junk));
 I rhs=mul(L0,364);
 vector<Row> A[3];
 for(int i=0;i<3;i++){
  auto v=w[i];int n=p[i],d=113-n;
  rhs=add(rhs,mul(v.r2,power(n,2)));rhs=add(rhs,mul(v.r3,power(n,3)));
  rhs=add(rhs,mul(v.sp,56));rhs=add(rhs,v.ex);
  rhs=add(rhs,mul(v.up,45*d+22*d*d+76-26*d));
  rhs=add(rhs,mul(v.lo,-45*(d-1)-22*(d-1)*(d-1)));
  rhs=add(rhs,mul(v.cp,11*n+9));rhs=add(rhs,mul(v.cm,-11*n));
  A[i]=rows(n,mode[i],v,i);
 }
 constexpr int bad=100000000;
 int V[136][136];
 for(int x=0;x<=135;x++)for(int y=0;y<=135;y++){
  P b=ord({x,y,264-x-y});
  V[x][y]=(b[0]>112||b[2]<0||(b[2]<=63&&strong(b)))?bad:D(b);
 }
 I best=LLONG_MAX,count=0;
 for(auto u:A[0])for(auto v:A[1]){
  if(same&&u.a<ord(v.a))continue;
  int b[3][2];
  for(int h=0;h<3;h++)for(int j=0;j<2;j++)b[h][j]=u.a[j]+v.a[(j+h)%3];
  for(auto t:A[2]){
   auto &c=t.a;
   int x=V[b[0][0]+c[0]][b[0][1]+c[1]];if(x==bad)continue;
   int y=V[b[1][0]+c[2]][b[1][1]+c[0]];if(y==bad)continue;
   int z=V[b[2][0]+c[1]][b[2][1]+c[2]];if(z==bad)continue;
   best=min(best,unit*(x+y+z)-L0-u.y-v.y-t.y);count++;
  }
 }
 check(count>0);
 I gap=add(add(rhs,mul(best,364)),-unit*(50424-D(p)));
 cout<<p[0]<<" "<<p[1]<<" "<<mode.substr(0,2)<<" n "<<count<<" rhs "<<rhs<<" min "<<best<<" gap "<<gap<<endl;
 check(gap>0);
}
int main(){
 auto start=chrono::steady_clock::now();
 int n=0;vector<P> others;
 for(int a=88;a<=112;a++)for(int b=(265-a)/2;b<=a;b++){
  P p={a,b,264-a-b};if(!strong(p))continue;
  if(p[2]<=63)n++;else others.push_back(p);
 }
 cout<<"profili z ostro neenakostjo in t<=63: "<<n<<endl;
 check(others==vector<P>({{100,100,64},{101,99,64}}));
 for(string s:{"DD","TD","TT"})solve(100,s);
 for(string s:{"DD","TD","DT","TT"})solve(101,s);
 cout<<"OK, s "<<chrono::duration<double>(chrono::steady_clock::now()-start).count()<<endl;
}
