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
 for(int k=0;k<(p.size()==q.size()?2:1);k++){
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
#ifdef NDEBUG
#error Enable assertions
#endif
int main(){
 Timer t;init(243);int hmin=10,hmax=20;
 vector<Core> core;map<V,V> index;
 vector<vector<V>> lists;
 map<int,int> counts;int flags[21]={},spanchecked[21]={};
 struct Slice{int d,l;};vector<Slice> slices;
 for(int d:dirs(243)){int l=1;while(!dt[d][l])l*=3;slices.push_back({d,l});}
 auto caps=readcaps("rezultati/katalog.txt");
 assert(slices.size()==121);
 for(auto &cap:caps)counts[int(cap.size())]++;
 for(auto &x:counts)cout<<"N "<<x.first<<" "<<x.second<<endl;
 for(int i=0;i<int(caps.size());i++){
  if(caps[i].size()<41)continue;
  assert(caps[i].size()<=45&&iscap(caps[i],243));
  V p[3];for(auto dl:slices){
    int d=dl.d,l=dl.l;
    for(auto &v:p)v.clear();
    for(int x:caps[i])p[dt[d][x]].push_back(x%l+(x/(3*l))*l);
    for(int j=0;j<3;j++){
      int h=(int)p[j].size();assert(h<=20);flags[h]++;if(h<hmin||h>hmax)continue;
      Shape a(p[j],81);
      auto &bucket=index[a.key()];
      V span{0};for(int y:p[j]){
       int v=su[y][p[j][0]];if(find(span.begin(),span.end(),v)==span.end())span=spanadd(span,v);
      }
      assert(span.size()==81);spanchecked[h]++;
      int r=-1;V g;
      for(int m:bucket){
         auto z=isos(a,Shape(core[m].v,81));if(!z.size())continue;
         g=z[0];r=m;break;
      }
      if(r<0){
        r=int(core.size());bucket.push_back(r);core.push_back({p[j],isos(a,a,true),r});lists.emplace_back();
        g=core[r].group[0];
      }
      V z=normalized(p[(j+1)%3],p[(j+2)%3],g);
      
      lists[r].push_back(move(z));
    }
  }
 }
 for(int d=0;d<=20;d++)cout<<"FLAG "<<d<<" "<<flags[d]<<" span_checked "<<spanchecked[d]<<endl;
 cout<<"cores "<<core.size()<<" aligned "<<t.get()<<endl;
 ofstream out("rezultati/jedra10.txt");assert(out);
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
 out.close();assert(out);cout<<"done "<<t.get()<<endl;
}
