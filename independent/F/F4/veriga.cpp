// Pair search and one-point extension. Requires only the NEXT size for induction.
// Lowest requested goal governs pruning. The same leaves cover every size up to high.
#include "iskanje.hpp"
#ifdef NDEBUG
#error Enable assertions
#endif
struct Proof {
 U W[113]={},single[113]={},swap1=0,bad=0;
 void add(const Proof &p){
   for(int k=0;k<=112;k++){W[k]+=p.W[k];single[k]+=p.single[k];}
   swap1+=p.swap1;bad+=p.bad;
 }
};
thread_local Proof stats;
int high;
ofstream failures;
void Solver::result(const State &v){
 V pts;pts.reserve(115);pts.insert(pts.end(),core->D.begin(),core->D.end());
 auto &a=*t.p,&b=*t.q;
 for(int k=0;k<2;k++){
   for(int i=0;i<a.n[k];i++)pts.push_back(a.z[k][i]+81*(k+1));
   for(int i=0;i<b.n[k];i++)pts.push_back(b.z[k][i]+243*(k+1));
 }
 for(int i=0;i<4;i++){
   for(Bits z:{v.used[i],v.avail[i]})while(z.x||z.y)pts.push_back(z.take()+81*(2-i/2)+243*(2-i%2));
 }
 const int k=(int)pts.size();
 assert(k>=goal&&k<=112);
 bool in[729]={},blocked[729]={};
 for(int x:pts){assert(x>=0&&x<729&&!in[x]);in[x]=true;blocked[x]=true;}
 // Check every unordered pair against the leaf and mark all prohibited extensions.
 for(int i=0;i<k;i++){
   auto &r=th[pts[i]];
   for(int j=0;j<i;j++){
     int z=r[pts[j]];assert(!in[z]);blocked[z]=true;
   }
 }
 ++st->finals;++stats.W[k];
 if(k>high)return; // any target X in this leaf already has another point in W
 for(int z=0;z<729;z++)if(!blocked[z]){
   ++stats.single[k];return; // direct extension k -> k+1
 }
 if(k==103){
   // For F2 only: seek a 104-cap retaining 102 points.
   int sec[729]={},x1[729]={},x2[729]={},prior[729]={};
   for(int x:pts)for(int y:pts)if(x<y){int z=th[x][y];++sec[z];x1[z]=x;x2[z]=y;}
   for(int z=0;z<729;z++)if(sec[z]==1){
     assert(!in[z]);
     for(int x:{x1[z],x2[z]}){
       if(prior[x]){
         int y=prior[x]-1,w=th[z][y];
         if(w==x||!in[w]){
            assert(z!=y && sec[y]==1 && (x1[y]==x || x2[y]==x));
            ++stats.swap1;return;
         }
       }
       prior[x]=z+1;
     }
   }
 }
 ++stats.bad;
 #pragma omp critical(writebad)
 {failures<<pts<<'\n';}
}
int main(int argc,char **argv){
 if(argc!=5){cerr<<"veriga goal high threshold cut\n";return 2;}
 Timer t;init();goal=atoi(argv[1]);high=atoi(argv[2]);threshold=atoi(argv[3]);cut=atoi(argv[4]);
 assert(goal>=103&&goal<=high&&high<=109&&threshold>=41&&threshold<=45&&cut>=16&&cut<=20);
 string tag=string(argv[1])+"_"+argv[2]+"_"+argv[3]+"_"+argv[4];
 ifstream f("rezultati/jedra16.txt");failures.open("rezultati/odprti_"+tag+".txt");
 assert(f&&failures);
 cout<<"RUN "<<tag<<" threads "<<omp_get_max_threads()<<" inputs rezultati/jedra16.txt"<<endl;
 ScanStats total;Proof proof;int last=0,cores=0;U expected=0,perd[21]={};
 while(f>>ws&&f.good()){
   Core c;c.load(f);assert(c.id>last);last=c.id;
   if(c.d<cut)continue;
   int count=(int)c.jobs.size();ScanStats st;Proof local;
   while(count>0&&c.L[c.jobs[count-1].first].m<threshold)--count;
   if(!count)continue;
   ++cores;U np=0;for(int z=0;z<count;z++)np+=c.jobs[z].second;
   expected+=np;perd[c.d]+=np;
   #pragma omp parallel
   {
    ScanStats u;Solver sol;stats=Proof{};
    #pragma omp for schedule(dynamic,1)
    for(int h=0;h<count;h++){
      int i=c.jobs[h].first,end=c.jobs[h].second;Row row;row.start(c.L[i]);
      for(int j=0;j<end;j++)sol.run(c,row,i,j,u);
    }
    #pragma omp critical(merge)
    {st.add(u);local.add(stats);}
   }
   assert(st.all==np);total.add(st);proof.add(local);failures.flush();
   cout<<"D "<<c.id<<" "<<c.d<<" "<<count<<" "<<st<<" bad "<<local.bad<<" t "<<t.get()<<endl;
 }
 failures.flush();assert(failures&&last==2668&&total.all==expected&&cores>0);
 U sum=0;
 for(int d=cut;d<=20;d++)cout<<"PAIRS "<<d<<" "<<perd[d]<<endl;
 cout<<"STATS "<<total<<endl;
 for(int k=goal;k<=112;k++){
   sum+=proof.W[k];cout<<"LEAF "<<k<<" "<<proof.W[k]<<" added "<<proof.single[k]<<" swap "<<(k==103?proof.swap1:0)<<endl;
 }
 assert(sum==total.finals);
 U larger=0;for(int k=112;k>=goal;k--){
   if(k<=high)cout<<"N "<<k<<" larger "<<larger<<" equal "<<proof.W[k]<<" covered_equal "<<proof.single[k]+(k==103?proof.swap1:0)<<endl;
   larger+=proof.W[k];
 }
 cout<<"END "<<tag<<" cores "<<cores<<" pairs "<<expected<<" leaves "<<sum<<" bad "<<proof.bad<<" sec "<<t.get()<<endl;
 return proof.bad?1:0;
}
