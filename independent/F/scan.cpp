#include "spoj.hpp"
int main(int argc,char **argv){
 Timer t;init(81);ifstream f("rezultati/jedra16.txt");ScanStats total;
 int step=atoi(argv[1]);
 while(f>>ws&&f.good()){
   Core c;c.load(f);int k=int(c.jobs.size());ScanStats st;
   #pragma omp parallel
   {
    ScanStats u;
    #pragma omp for schedule(dynamic,2)
    for(int h=0;h<k;h+=step){
       int i=c.jobs[h].first,end=c.jobs[h].second;Row row;row.start(c.L[i]);
       for(int j=0;j<end;j++)
          pivot(c,row,c.L[i],c.L[j],u,[&](const Limits&t,Bits*s,int*b){++u.other;});
    }
    #pragma omp critical
    st.add(u);
   }
   total.add(st);
   if(st.all>100000||c.d>=19)cout<<"id="<<c.id<<" d="<<c.d<<" "<<st<<" t="<<t.get()<<endl;
 }
 cout<<"total "<<total<<" t="<<t.get()<<endl;
}
