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
 V a;int c[20],b[21];int need[10];Bits keep[81],ok[81];int cmax,cmin;
 U leaf[10]={},large[10]={},passed[10]={},found[10]={};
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
 int tri[64][3]; U inc[81];
 void enumerate(int d,Bits avail,Bits force,int k,U edges){
   if(!edges){
     // Any remaining k points outside force can be dropped.
     if(!k){int s=0;while(avail.x||avail.y)b[s++]=avail.take();hit(d,s);return;}
     Bits z=avail-force;while(z.count()>=k){int w=z.take();Bits g=avail;g.del(w);
       enumerate(d,g,force,k-1,0);force.add(w);}
     return;
   }
   if(k<=0)return;
   int t=bot(edges);
   for(int j=0;j<3;j++){
     int x=tri[t][j];if(force.has(x))continue;
     int deg=pc(inc[x]&edges);
     Bits g=avail;g.del(x);
     enumerate(d,g,force,k-1,edges&~inc[x]);
     if(deg>k)return;
     force.add(x);
   }
 }
 void solve(int d,Bits f,int extra){
   int v[81],m=0,r=0;Bits z=f;
   while(z.x||z.y){int x=z.take();inc[x]=0;
     for(int j=0;j<m;j++){int y=v[j],w=th[x][y];if(!z.has(w))continue;
       if(r==64){pick(d,0,need[d],f);return;}
       tri[r][0]=x;tri[r][1]=y;tri[r][2]=w;++r;
     }
     v[m++]=x;
   }
   for(int t=0;t<r;t++)for(int j=0;j<3;j++)inc[tri[t][j]]|=U(1)<<t;
   U e=r==64?~U(0):(U(1)<<r)-1;
   for(int j=0;j<m;j++){
     int x=v[j];if(pc(inc[x]&e)>extra){
        f.del(x);e&=~inc[x];if(--extra<0)return;
     }
   }
   enumerate(d,f,{},extra,e);
 }
 inline void test(int d,Bits f){
   int r=need[d];int extra=f.count()-r;
   ++leaf[d];if(extra<0)return;++large[d];
   if(!poss(f,extra))return;
   ++passed[d];solve(d,f,extra);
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
int main(int argc,char **argv){
 Timer t;init(243);
 for(int i=0;i<81;i++)for(int j=0;j<81;j++)bit[i][j].add(th[i][j]);
 auto all=readcaps("rezultati/stiri.txt");
 n=atoi(argv[1]);int lo=atoi(argv[2]),hi=atoi(argv[3]);
 string tag=string(argv[1])+"_"+argv[2]+"_"+argv[3];ofstream out("rezultati/pet_"+tag+".txt");
 Classes total(243);int m=0;map<int,int> num;
 vector<V> jobs;
 for(auto &v:all)if((int)v.size()>=16)jobs.push_back(v);
 reverse(jobs.begin(),jobs.end());hi=min(hi,(int)jobs.size());
 cout<<"n="<<n<<" first="<<lo<<" end="<<hi<<" of "<<jobs.size()<<endl;
 #pragma omp parallel for schedule(dynamic,1)
 for(int i=lo;i<hi;i++){
   Timer t0;Search s;s.a=jobs[i];s.id=i;s.run();
   #pragma omp critical
   {
    for(auto &c:s.sols.list)if(total.insert(c.v))out<<c.v<<endl;
    cout<<"id="<<i<<" a="<<s.a.size()<<" count="<<++m<<" unique="<<total.list.size()<<" local="<<s.sols.list.size()<<" wall="<<t.get()<<" dt="<<t0.get();
    for(int k=s.cmin;k<=s.cmax;++k)cout<<" c"<<k<<"="<<s.leaf[k]<<","<<s.large[k]<<","<<s.passed[k]<<","<<s.found[k];
    cout<<endl;
   }
 }
 cout<<"done="<<m<<" unique="<<total.list.size()<<" time="<<t.get()<<endl;
}
