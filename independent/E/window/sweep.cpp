#include "fast.h"
#include <immintrin.h>
// Take one representative of every oriented basis modulo the linear parts of Aut(A).
struct Sweep{
 using M=__m256i;
 V A;vector<array<unsigned char,40>> B;vector<Map> group;
 M masks[243],fullmask;
 int begin,end,maxrep;
 U reps=0,passed=0,risks=0;
 ofstream out;
 void prep(){
  Types a(243),b(243);a.load("g45");b.load("g40");b.load("extra40");A=a.obs[0].a;
  group=Orient::group(A);
  for(auto& o:b.obs){
   V v=o.a,e=extend(o.a,243);v.insert(v.end(),e.begin(),e.end());sort(v.begin(),v.end());
   if(v.size()==45&&cap(v)&&!Iso(Obj(v,243),a.obs[0]).ans.empty())continue;
   array<unsigned char,40> r={};copy(o.a.begin(),o.a.end(),r.begin());B.push_back(r);
  }
  fullmask=_mm256_set_epi64x((1ULL<<51)-1,-1,-1,-1);
  for(int j=0;j<243;j++){
   U r[4]={};
   for(int x:A){int i=L[x][j];r[i/64]|=1ULL<<(i%64);}
   masks[j]=_mm256_loadu_si256((const M*)r);
  }
  cout<<"A "<<A.size()<<" group "<<group.size()<<" B "<<B.size()<<" sec "<<seconds()<<endl;
 }
 static inline int pop(M x){
  U y[4];_mm256_storeu_si256((M*)y,x);
  return int(__popcnt64(y[0])+__popcnt64(y[1])+__popcnt64(y[2])+__popcnt64(y[3]));
 }
 U excluded=0;
 bool close(const V& b){
  int overlap[243]={};
  for(int x:A)for(int y:b)overlap[L[x][y]]++;
  int z=int(max_element(overlap,overlap+243)-overlap);
  if(overlap[z]<25)return false;
  V h=A;int mult[243]={};bool marked[243]={};
  for(int x:A){
   int y=L[x][z];h.push_back(243+y);
   for(int a:A)marked[L[a][y]]=true;
  }
  for(int a:A)for(int y:b)mult[L[a][y]]++;
  int outside=0;
  for(int i=0;i<243;i++)if(!marked[i])h.push_back(486+i);else if(mult[i]<=2)outside++;
  if(43+overlap[z]+15-outside<84)return false;
  if(h.size()!=112||!cap(h))return false;
  excluded++;return true;
 }
 void verify(const Map& f,int idx){
  passed++;bool mark[243]={};for(int j:B[idx])mark[f[j]]=true;
  int singles[45]={},pairs[45][45]={},empty=0;
  for(int z=0;z<243;z++){
   int u=-1,v=-1,w=-1;
   for(int i=0;i<45;i++)if(mark[L[z][A[i]]]){
    if(u<0)u=i;else if(v<0)v=i;else{w=i;break;}
   }
   if(w>=0)continue;
   if(v>=0)pairs[u][v]++;else if(u>=0)singles[u]++;else empty++;
  }
  for(int u=0;u<45;u++)for(int v=u+1;v<45;v++){
   int h=empty+singles[u]+singles[v]+pairs[u][v];if(h<15)continue;
   // Need 101-r-s points, even when s=41. Use the relaxed bound 15 here.
   V b;for(int j:B[idx])b.push_back(f[j]);
   if(close(b))return;
   risks++;out<<idx<<" "<<A[u]<<" "<<A[v]<<" "<<h<<" "<<b<<endl;
  }
 }
 void test(const Map& f){
  reps++;
  alignas(32) M r[243];for(int i=0;i<243;i++)r[i]=masks[f[i]];
  for(int idx=0;idx<(int)B.size();idx++){
   auto& b=B[idx];M zero=fullmask,one=fullmask,two=fullmask;
   for(int j=0;j<40;j++){
    M z=r[b[j]];
    two=_mm256_and_si256(two,_mm256_or_si256(one,_mm256_xor_si256(z,fullmask)));
    one=_mm256_and_si256(one,_mm256_or_si256(zero,_mm256_xor_si256(z,fullmask)));
    zero=_mm256_andnot_si256(z,zero);
   }
   if(pop(two)>=15)verify(f,idx);
  }
 }
 int shard=0;
 void go(int m,Map& f,const V& st){
  bool used[243]={};for(int i=0;i<m;i++)used[f[i]]=true;
  for(int z=1;z<243;z++)if(!used[z]){
   if(maxrep&&reps>=maxrep)return;
   bool ok=true;V ns;
   for(int i:st){int x=group[i][z];if(x<z){ok=false;break;}if(x==z)ns.push_back(i);}
   if(!ok)continue;
   if(m==9){int h=shard++;if(h<begin||h>=end)continue;}
   for(int i=0;i<m;i++)f[i+m]=(unsigned char)S[f[i]][z],f[i+2*m]=(unsigned char)D[f[i]][z];
   if(m==81)test(f);else go(m*3,f,ns);
  }
 }
 void run(){
  Map f={};V st;for(int i=0;i<group.size();i++)st.push_back(i);
  go(1,f,st);
  cout<<"range "<<begin<<" "<<end<<" shards_seen "<<shard<<" bases "<<reps<<" tests "<<reps*B.size()<<" passed "<<passed<<" risks "<<risks<<" excluded_orientations "<<excluded<<" sec "<<seconds()<<endl;
 }
};
int main(int argc,char** argv){
 init(729);Sweep s;s.begin=atoi(argv[1]);s.end=atoi(argv[2]);s.out.open(argv[3]);s.maxrep=argc>4?atoi(argv[4]):0;s.prep();s.run();
}
