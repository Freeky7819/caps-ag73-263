#include "geom.hpp"
struct Core{
 V v; vector<V> group;int id;
 map<V,V> can;
 // output first image in each stabilizer orbit, then all images 
 int count=0;U pairs=0;map<int,int> sizes;
};
V normalized(const V&b,const V&c,const V&g){
 V p=b,q=c;if(!g.empty()){for(int&x:p)x=g[x];for(int&x:q)x=g[x];}
 // Choose which side is first by cardinality. Resolve ties both ways.
 if(p.size()<q.size())swap(p,q);
 V best;
 for(int k=0;k<=(p.size()==q.size());k++){
   for(int a:p){
     V h;h.reserve(p.size()+q.size()+1);h.push_back((int)p.size());
     for(int x:p)h.push_back(su[x][a]);
     sort(h.begin()+1,h.end());
     if(!best.empty()&&lexicographical_compare(best.begin(),best.begin()+h.size(),h.begin(),h.end()))continue;
     int l=int(h.size());
     for(int x:q)h.push_back(ad[x][a]);
     sort(h.begin()+l,h.end());
     if(best.empty()||h<best)best=move(h);
   }
   swap(p,q);
 }
 return best;
}
int main(int argc,char **argv){
 Timer t;init(243);int hmin=atoi(argv[1]);int hmax=atoi(argv[2]);
 auto all=readcaps("rezultati/stiri.txt");
 vector<Core> core;map<V,V> index;
 int id=0;for(auto &a:all){
   if(a.size()<hmin||a.size()>hmax){++id;continue;}
   index[Shape(a,81).key()].push_back(int(core.size()));
   Shape s(a,81);core.push_back({a,isos(s,s,true),id++});
 }
 vector<vector<V>> lists(core.size());
 struct Slice{int d,l;};vector<Slice> slices;
 for(int d:dirs(243)){int l=1;while(!dt[d][l])l*=3;slices.push_back({d,l});}
 auto caps=readcaps("rezultati/katalog.txt");
 int jobs=(int)caps.size();cout<<"caps="<<jobs<<" cores="<<core.size()<<endl;
 #pragma omp parallel for schedule(dynamic,4)
 for(int i=0;i<jobs;i++){
  V p[3];for(auto dl:slices){
    int d=dl.d,l=dl.l;
    for(auto &v:p)v.clear();
    for(int x:caps[i])p[dt[d][x]].push_back(x%l+(x/(3*l))*l);
    for(int j=0;j<3;j++){
      int h=(int)p[j].size();if(h<hmin||h>hmax)continue;
      Shape a(p[j],81);
      auto found=index.find(a.key());assert(found!=index.end());
      int r=-1;V g;
      for(int m:found->second){
         auto z=isos(a,Shape(core[m].v,81));if(!z.size())continue;
         g=z[0];r=m;break;
      }
      assert(r>=0);
      V z=normalized(p[(j+1)%3],p[(j+2)%3],g);
      #pragma omp critical
      lists[r].push_back(move(z));
    }
  }
 }
 cout<<"aligned "<<t.get()<<endl;
 ofstream out("rezultati/jedra"+string(argv[1])+".txt");
 map<int,U> sums;
 for(int r=0;r<int(core.size());r++){
   Core &c=core[r];auto &L=lists[r];if(!L.size())continue;
   sort(L.begin(),L.end());L.erase(unique(L.begin(),L.end()),L.end());
   sort(L.begin(),L.end(),[](const V&x,const V&y){return x.size()>y.size()||(x.size()==y.size()&&x<y);});
   set<V> seen;int num=0;
   out<<"D "<<c.id<<" "<<c.v<<'\n';
   for(auto &v:L){
     if(seen.count(v))continue;
     int b=v[0];V p(v.begin()+1,v.begin()+1+b),q(v.begin()+1+b,v.end());
     set<V> orbit;for(auto &g:c.group)orbit.insert(normalized(p,q,g));
     assert(orbit.count(v));out<<"A "<<orbit.size()<<'\n';++num;
     for(auto &w:orbit){out<<w<<'\n';assert(seen.insert(w).second);}
     c.pairs+=seen.size();c.sizes[int(c.v.size()+v.size()-1)]++;
   }
   cout<<"id="<<c.id<<" d="<<c.v.size()<<" aut="<<c.group.size()<<" raw="<<L.size()<<" reps="<<num<<" all="<<seen.size()<<" pairs="<<c.pairs;
   for(auto &e:c.sizes)cout<<" n"<<e.first<<"="<<e.second;
   cout<<" t="<<t.get()<<endl;sums[(int)c.v.size()]+=c.pairs;
 }
 for(auto &e:sums)cout<<"d="<<e.first<<" sum="<<e.second<<endl;
 cout<<"done "<<t.get()<<endl;
}
