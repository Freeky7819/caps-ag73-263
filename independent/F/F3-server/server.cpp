#include "streznik.hpp"
#include <stdexcept>
#include <ctime>
ofstream raw;
void Solver::result(const State &v){
 V pts=core->D;auto &a=*t.p,&b=*t.q;
 for(int k=0;k<2;k++){
   for(int x:a.part(k))pts.push_back(x+81*(k+1));
   for(int x:b.part(k))pts.push_back(x+243*(k+1));
 }
 for(int i=0;i<4;i++){
   for(Bits z:{v.used[i],v.avail[i]})while(z.x||z.y)pts.push_back(z.take()+81*(2-i/2)+243*(2-i%2));
 }
 assert(iscap(pts,729));assert(int(pts.size())>=goal);
 ++st->finals;
 if(pts.size()>=105)return;
 if(pts.size()>=103)return; // F2 proves >=102 common points on any 103-subset.
 if(pts.size()==102&&!freepts(pts,729).empty())return;
 // Try deleting one point. If that admits at least two compatible additions,
 // F2 in the stronger form gives at least 100 common points.
 if(pts.size()==102){
   int sec[729]={},one[729]={},two[729]={};
   for(int x:pts)for(int y:pts)if(x<y){int z=th[x][y];++sec[z];one[z]=x;two[z]=y;}
   int witness[729]={};
   for(int z=0;z<729;z++)if(sec[z]==1){
     for(int x:{one[z],two[z]}){
       if(witness[x]){
         int w=th[z][witness[x]-1];if(w==x||find(pts.begin(),pts.end(),w)==pts.end())return;
       }
       witness[x]=z+1;
     }
   }
 }
 #pragma omp critical
 raw<<pts<<'\n';
}

// mode 0 = full, 1 = largest slice >=41, 2 = largest slice 40.
// shard r of m: linear pair indices r, r+m, ... . Indexing starts at 0.
// No results from mode 0 are valid unless all indices are covered.
int main(int argc,char **argv){
 Timer t;init();goal=102;ifstream f("rezultati/jedra16.txt");ScanStats total;
 if(argc!=5){cerr<<"server mode m r output-prefix\n";return 2;}
 int mode=atoi(argv[1]);U m=strtoull(argv[2],nullptr,10),r=strtoull(argv[3],nullptr,10);
 raw.open(string(argv[4])+".txt");
 if(!f||!raw||!m||r>=m||mode<0||mode>2)return 3;
 cout<<"mode "<<mode<<" m "<<m<<" r "<<r<<endl;
 U pos=0;int last=0;
 while(f>>ws&&f.good()){
   Core c;c.load(f);int k=int(c.jobs.size());ScanStats st;last=c.id;
   int split=0;while(split<(int)c.L.size()&&c.L[split].m>=41)++split;
   struct Task{int h,start,stop;U offset;};
   vector<Task> jobs;
   for(int z=0;z<k;z++){
     int i=c.jobs[z].first;auto &P=c.L[i];
     if(P.m!=40)continue;
     int start=mode==2?split:0;
     int stop=split;
     if(mode!=1 && c.d>=17 && c.d<=19 && P.n[0]>=16 && P.n[0]<=c.d)stop=int(c.L.size());
     // P is the distinguished 40-cap. Q runs through all orientations.
     if(start>=stop)continue;
     for(int j=start;j<stop;j+=16384){
       int b=min(stop,j+16384);
       U first=(r+m-pos%m)%m;
       if(first<U(b-j))jobs.push_back({i,j,b,first});pos+=b-j;
     }
   }
   if(jobs.empty())continue;
   #pragma omp parallel
   {
    ScanStats u;Solver sol;Row row;int prev=-1;
    #pragma omp for schedule(dynamic,1)
    for(int z=0;z<(int)jobs.size();z++){
      auto v=jobs[z];
      if(v.h!=prev){prev=v.h;row.start(c.L[v.h]);}
      for(U j=v.start+v.offset;j<U(v.stop);j+=m)
        sol.run(c,row,v.h,(int)j,u);
    }
    #pragma omp critical
    st.add(u);
   }
   total.add(st);raw.flush();if(!raw)return 5;
   cout<<"id="<<c.id<<" d="<<c.d<<" "<<st<<" t="<<t.get()<<endl;
 }
 if(last!=2668||total.all!=(pos+m-1-r)/m)return 4;
 cout<<"DONE mode="<<mode<<" m="<<m<<" r="<<r<<" pairs="<<pos<<" checked="<<total.all<<" allstats "<<total<<" t="<<t.get()<<endl;
}

