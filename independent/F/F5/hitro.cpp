#include "hitro.hpp"
#ifdef NDEBUG
#error Enable assertions
#endif
struct Proof{
 U size[113]={},good[3][18]={},bad=0,memo=0;
 void add(const Proof &p){
   for(int k=0;k<=112;k++)size[k]+=p.size[k];
   for(int i=0;i<3;i++)for(int j=0;j<18;j++)good[i][j]+=p.good[i][j];
   bad+=p.bad;memo+=p.memo;
 }
};
thread_local Proof stats;
ofstream failures;
U failed=0;
// A cap W of size >=103 suffices by the strengthened F2. Search for a nearby one.
#include "prica.hpp"
void Solver::result(const State &v){
 int k=t.p->m+t.q->m-core->d;
 for(int i=0;i<4;i++)k+=v.used[i].count()+v.avail[i].count();
 assert(k>=101&&k<=112);
 ++stats.size[k];++st->finals;
 if(k>=103)return;
 V pts;pts.reserve(112);pts.insert(pts.end(),core->D.begin(),core->D.end());
 auto &a=*t.p,&b=*t.q;
 for(int j=0;j<2;j++){
   for(int i=0;i<a.n[j];i++)pts.push_back(a.z[j][i]+81*(j+1));
   for(int i=0;i<b.n[j];i++)pts.push_back(b.z[j][i]+243*(j+1));
 }
 for(int i=0;i<4;i++)for(Bits z:{v.used[i],v.avail[i]})while(z.x||z.y)
    pts.push_back(z.take()+81*(2-i/2)+243*(2-i%2));
 assert(int(pts.size())==k);
 int r=witness(pts);
 if(r>=0){assert(r<=16);++stats.good[k-101][r];return;}
 ++stats.bad;
 #pragma omp critical(writebad)
 {if(failed++<10000)failures<<pts<<'\n';}
}
int main(int argc,char **argv){
 if(argc!=6){cerr<<"f5 dmin dmax mod residue tag\n";return 2;}
 Timer t;init();goal=101;cut=10;threshold=41;
 int dmin=atoi(argv[1]),dmax=atoi(argv[2]);U m=strtoull(argv[3],nullptr,10),r=strtoull(argv[4],nullptr,10);
 string tag=argv[5];ifstream f("rezultati/jedra10.txt");failures.open("rezultati/odprti_"+tag+".txt");
 assert(f&&failures&&m>0&&r<m&&10<=dmin&&dmin<=dmax&&dmax<=20);
 cout<<"RUN "<<tag<<" d "<<dmin<<" "<<dmax<<" mod "<<m<<" rem "<<r<<" threads "<<omp_get_max_threads()<<endl;
 ScanStats total;Proof proof;int last=-1;U pos=0,byd[21]={};ScanStats sd[21];
 while(f>>ws&&f.good()){
   Core c;c.load(f);++last;assert(c.id==last);if(c.d<dmin||c.d>dmax)continue;
   ScanStats st;Proof local;
   struct Task{int i,start,end;U offset;};
   vector<Task> jobs;
   for(auto e:c.jobs){
     assert(c.L[e.first].m>=41);
     for(int j=0;j<e.second;j+=2048){
       int b=min(e.second,j+2048);
       U off=(r+m-pos%m)%m;
       if(off<U(b-j))jobs.push_back({e.first,j,b,off});
       pos+=b-j;byd[c.d]+=b-j;
     }
   }
   if(jobs.empty())continue;
   vector<Row> table(c.L.size());
   #pragma omp parallel for schedule(static)
   for(int i=0;i<int(c.L.size());i++)table[i].start(c.L[i]);
   #pragma omp parallel
   {
    ScanStats u;Solver sol;stats=Proof{};sol.table=table.data();
    #pragma omp for schedule(dynamic,1)
    for(int h=0;h<(int)jobs.size();h++){
      auto x=jobs[h];
      for(U j=x.start+x.offset;j<U(x.end);j+=m)sol.run(c,table[x.i],x.i,(int)j,u);
    }
    #pragma omp critical(merge)
    {st.add(u);local.add(stats);}
   }
   total.add(st);sd[c.d].add(st);proof.add(local);failures.flush();
   cout<<"D "<<c.id<<" "<<c.d<<" "<<st<<" 101 "<<local.size[101]<<" 102 "<<local.size[102]<<" bad "<<local.bad<<" t "<<t.get()<<endl;
 }
 failures.flush();assert(failures&&last==1197&&total.all==(pos+m-1-r)/m&&proof.bad==failed);
 U sum=0,done=0;
 for(int d=dmin;d<=dmax;d++)cout<<"PAIRS "<<d<<" "<<byd[d]<<" stats "<<sd[d]<<endl;
 cout<<"STATS "<<total<<endl;
 for(int k=101;k<=112;k++){
   sum+=proof.size[k];cout<<"LEAF "<<k<<" "<<proof.size[k];
   if(k<=102){cout<<" removed";for(int j=0;j<=16;j++){cout<<" "<<proof.good[k-101][j];done+=proof.good[k-101][j];}}
   else done+=proof.size[k];cout<<endl;
 }
 assert(sum==total.finals&&done+proof.bad==sum);
 cout<<"END "<<tag<<" pairs "<<pos<<" checked "<<total.all<<" leaves "<<sum<<" covered "<<done<<" bad "<<proof.bad<<" sec "<<t.get()<<endl;
 return proof.bad?1:0;
}
