// Standalone check of the two ways of counting labelled (cap,hyperplane) pairs.
// No common headers with the search. Counts automorphisms without storing them.
#include <vector>
#include <cassert>
#include <set>
#include <map>
#include <algorithm>
#include <sstream>
#include <fstream>
#include <iostream>
#include <string>
#include <chrono>
#ifdef NDEBUG
#error Enable assertions
#endif
using namespace std;
using Points=vector<int>;
int plus3[243][243],minus3[243][243],third[243][243],scalar[243][243];
void arithmetic(){
 for(int i=0;i<243;i++)for(int j=0;j<243;j++)for(int m=1;m<243;m*=3){
   int a=i/m%3,b=j/m%3;
   plus3[i][j]+=((a+b)%3)*m;minus3[i][j]+=((a-b+3)%3)*m;
   third[i][j]+=((6-a-b)%3)*m;
   scalar[i][j]=(scalar[i][j]+a*b)%3;
 }
}
Points ints(string line){
 istringstream in(line);Points ans;int k;
 while(in>>k)ans.push_back(k);
 return ans;
}
void cap(const Points &x,int N){
 bool present[243]={};
 for(int a:x){assert(0<=a && a<N && !present[a]);present[a]=true;}
 for(int a:x)for(int b:x)if(a<b)assert(!present[third[a][b]]);
}
struct Order{
 // Images have to preserve the number of secants and cap membership
 // of every point in each successively larger affine flat.
 int q,lab[243]={},n=0;
 int src[243]={},dst[243]={},base[6]={};
 Points choices[6];
 long long count=0;
 void extend(int level,int len){
   if(len==q){count++;return;}
   for(int a:choices[level]){
     if(!level){dst[0]=a;extend(1,1);continue;}
     bool ok=true;
     for(int i=0;i<len;i++)if(dst[i]==a){ok=false;break;}
     if(!ok)continue;
     int u=minus3[a][dst[0]];
     for(int i=0;i<len;i++){
       int z=dst[len+i]=plus3[dst[i]][u],w=dst[2*len+i]=minus3[dst[i]][u];
       if(lab[src[len+i]]!=lab[z] || lab[src[2*len+i]]!=lab[w]){ok=false;break;}
     }
     if(ok)extend(level+1,len*3);
   }
 }
 Order(const Points &v,int Q):q(Q){
   for(int a:v){lab[a]=-1;for(int b:v)if(a<b)lab[third[a][b]]++;}
   // Choose a basis in the cap. A histogram at each point is invariant.
   map<Points,Points> cl;
   for(int a:v){
     Points h;
     for(int b:v)h.push_back(lab[third[a][b]]);
     sort(h.begin(),h.end());cl[h].push_back(a);
   }
   for(int len=0;len<q;){
     int x=-1;Points best;
     for(auto &kv:cl)for(int a:kv.second){
       if(find(src,src+len,a)!=src+len)continue;
       Points opt;
       for(int b:kv.second){
         bool ok=true;
         for(int j=0;j<n;j++)
           if(lab[third[a][base[j]]]!=lab[third[b][base[j]]]){ok=false;break;}
         if(ok)opt.push_back(b);
       }
       if(x==-1||opt.size()<best.size()){x=a;best=opt;}
     }
     assert(x>=0&&n<6);
     // At exploration time the images of the previous basis points vary.
     // Keep the entire colour class for this level.
     for(auto &kv:cl)if(find(kv.second.begin(),kv.second.end(),x)!=kv.second.end())
       choices[n]=kv.second;
     base[n++]=x;
     if(!len){src[0]=x;len=1;continue;}
     int u=minus3[x][src[0]];
     for(int i=0;i<len;i++){src[len+i]=plus3[src[i]][u];src[2*len+i]=minus3[src[i]][u];}
     len*=3;
   }
   extend(0,0);assert(count>0);
 }
};
// Canonical sorted list under translations of opposite signs, first part sent through 0.
Points norm(const Points &a,const Points &b){
 Points best;
 for(int p:a){
   Points z;
   for(int x:a)z.push_back(minus3[x][p]);
   for(int x:b)z.push_back(plus3[x][p]);
   sort(z.begin(),z.begin()+a.size());sort(z.begin()+a.size(),z.end());
   if(best.empty()||z<best)best=z;
 }
 return best;
}
int main(){
 auto start=chrono::steady_clock::now();arithmetic();string s;
 ifstream catalog("rezultati/katalog.txt"),cores("rezultati/jedra16.txt"),small("rezultati/stiri.txt");
 assert(catalog&&cores&&small);vector<Points> ds;
 while(getline(small,s))ds.push_back(ints(s));
 int id=0;
 while(getline(catalog,s)){
   Points x=ints(s);cap(x,243);++id;if(x.size()<41)continue;
   int marks[21]={},cnt=0;
   for(int f=1;f<243;f++)if(f<minus3[0][f]){
     int v[3]={};for(int a:x)v[scalar[a][f]]++;
     for(int k:v){assert(k<=20);marks[k]++;cnt++;}
   }
   assert(cnt==363);
   cout<<"C "<<id<<" "<<x.size()<<" "<<Order(x,243).count;
   for(int d=16;d<=20;d++)cout<<" "<<marks[d];
   cout<<'\n';
 }
 assert(id==6620);
 int last=0;
 while(getline(cores,s)){
   assert(s[0]=='D');Points v=ints(s.substr(2));int k=v[0];v.erase(v.begin());
   assert(k>last&&k<int(ds.size())&&ds[k]==v);last=k;
   cap(v,81);int d=(int)v.size(),prev=45,cnt[46]={},labelled[46]={};
   set<Points> seen;
   while(cores.peek()=='A'){
     getline(cores,s);int l=stoi(s.substr(2));assert(l>0);int h=0;
     for(int i=0;i<l;i++){
       getline(cores,s);assert(cores);
       if(i&&h==40)continue;
       auto r=ints(s);int t=(int)r.size()+d-1;
       if(!i){h=t;assert(h<=prev&&h>=40);prev=h;}
       assert(t==h);
       if(h==40)continue;
       int a=r[0];assert(20>=a&&a>=h-d-a&&h-d-a>0);
       Points p(r.begin()+1,r.begin()+1+a),q(r.begin()+1+a,r.end());
       Points w=v;
       for(int x:p){assert(0<=x&&x<81);w.push_back(81+x);}
       for(int x:q){assert(0<=x&&x<81);w.push_back(162+x);}
       cap(w,243);
       auto z=norm(p,q);assert(equal(z.begin(),z.end(),r.begin()+1));
       int mult=162;
       if(p.size()==q.size()){
          auto y=norm(q,p);assert(z<=y);if(y==z)mult=81;
       }
       assert(seen.insert(r).second);
       cnt[h]++;labelled[h]+=mult;
     }
   }
   if(!seen.empty()){
     cout<<"D "<<k<<" "<<d<<" "<<Order(v,81).count;
     for(int i=41;i<=45;i++)cout<<" "<<cnt[i]<<" "<<labelled[i];
     cout<<endl;
   }
 }
 assert(last==2668);
 cout<<"OK "<<chrono::duration<double>(chrono::steady_clock::now()-start).count()<<endl;
}

