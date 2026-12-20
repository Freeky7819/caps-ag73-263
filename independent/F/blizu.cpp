#include "iskanje.hpp"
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
 if(pts.size()>=104)return; // F1 established independently
 if(pts.size()==103&&!freepts(pts,729).empty())return;
 // Try deleting one point. If that admits at least two compatible additions,
 // F1 gives a 112-cap containing at least 102 of these points.
 if(pts.size()==103){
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
int main(int argc,char **argv){
 Timer t;init();ifstream f("rezultati/jedra16.txt");ScanStats total;
 goal=atoi(argv[1]);threshold=atoi(argv[2]);int step=atoi(argv[3]),lo=atoi(argv[4]),hi=atoi(argv[5]);raw.open(string("rezultati/")+argv[6]+".txt");
 assert(f&&raw);
 cout<<"target "<<goal<<" layer "<<threshold<<" step "<<step<<" first "<<lo<<" last "<<hi<<endl;
 while(f>>ws&&f.good()){
   Core c;c.load(f);int k=int(c.jobs.size());ScanStats st;
   if(c.id<lo||c.id>hi)continue;
   while(k>0&&c.L[c.jobs[k-1].first].m<threshold)--k;
   if(!k)continue;
   #pragma omp parallel
   {
    ScanStats u;Solver sol;
    #pragma omp for schedule(dynamic,1)
    for(int h=0;h<k;h+=step){
       int i=c.jobs[h].first,end=c.jobs[h].second;Row row;row.start(c.L[i]);
       for(int j=0;j<end;j++)
          sol.run(c,row,i,j,u);
    }
    #pragma omp critical
    st.add(u);
   }
   total.add(st);raw.flush();
   if(st.all>100||st.finals)cout<<"id="<<c.id<<" d="<<c.d<<" "<<st<<" t="<<t.get()<<endl;
 }
 cout<<"total "<<total<<" t="<<t.get()<<endl;
}
