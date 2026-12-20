// Iz neobveznega hitrega pregleda dobimo le namige, ki jih pet.py v celoti preveri.
// Na vhodu so stavki v DIMACS brez glave, prazna vrstica z 0 in nato surova sled.
#include <iterator>
#include <algorithm>
#include <vector>
#include <cstdio>
#include <cstdlib>
#ifdef _WIN32
#include <fcntl.h>
#include <io.h>
#endif
#include <cstdint>
#include <climits>
#include <string>
using namespace std;
using V=vector<int>;

struct Rule{V c;int expires;};
vector<Rule> db(1);
V watch[5000],units;
int val[5000],reason[5000];
V trail,links;
void add(V& c,int expires){
    int i=(int)db.size();
    if(c.size()==1)units.push_back(i);
    if(c.size()>=2)for(int j=0;j<2;j++)watch[c[j]].push_back(i);
    db.push_back({move(c),expires});c.clear();
}
void setlit(int l,int i){
    val[l]=1;val[l^1]=-1;
    reason[l]=i;trail.push_back(l);
}
int rup(const V& c){
    for(int l:c){
        if(val[l]==1)return -1;
        if(!val[l])setlit(l^1,0);
    }
    for(int i:units){
        int l=db[i].c[0];
        if(val[l]<0)return i;
        if(!val[l])setlit(l,i);
    }
    for(size_t h=0;h<trail.size();++h){
        int l=trail[h]^1;
        auto& w=watch[l];
        for(size_t j=0;j<w.size();){
            int i=w[j];
            if(db[i].expires<(int)db.size()){w[j]=w.back();w.pop_back();continue;}
            auto& a=db[i].c;
            if(a[0]==l)swap(a[0],a[1]);
            if(val[a[0]]==1){++j;continue;}
            size_t k=2;while(k<a.size()&&val[a[k]]<0)++k;
            if(k<a.size()){
                swap(a[k],a[1]);watch[a[1]].push_back(i);
                w[j]=w.back();w.pop_back();continue;
            }
            if(val[a[0]]<0)return i;
            setlit(a[0],i);++j;
        }
    }
    return 0;
}
int mark[5000];
void trace(int i){
    if(i>0){
        links.push_back(i);
        for(int l:db[i].c)mark[l^1]=1;
        for(auto it=trail.rbegin();it!=trail.rend();it++){
            int l=*it;
            if(mark[l]&&reason[l]){
                int j=reason[l];links.push_back(j);
                for(int k:db[j].c)if(k!=l)mark[k^1]=1;
            }
            mark[l]=0;
        }
    }
    for(int l:trail)val[l]=val[l^1]=0;
    trail.clear();
}
void put(FILE* f,int m){while(m>127){fputc(128|(m&127),f);m>>=7;}fputc(m,f);}

int number(){
    unsigned n=0;
    for(int s=0;s<=28;s+=7){
        int b=getchar();if(b<0)return -1;
        n|=unsigned(b&127)<<s;
        if(b<128)return int(n);
    }
    exit(4);
}
int main(){
#ifdef _WIN32
    _setmode(_fileno(stdin),_O_BINARY);
    _setmode(_fileno(stdout),_O_BINARY);
#endif
    V c;int x;
    while(scanf("%d",&x)==1){
        if(!x&&c.empty())break;
        if(x>2030||x< -2030)return 5;
        if(x)c.push_back(abs(x)*2+(x<0));
        else add(c,INT_MAX);
    }
    if(getchar()!=10)return 6;
    int base=(int)db.size(),life;
    while((life=number())>=0){
        if(life>10000000)return 7;
        int v=0;
        while((x=number())!=0){
            if(x<0||x>4061)return 8;
            v+=x;
            if(v<2||v>4061)return 9;
            c.push_back(v);
        }
        int r=rup(c);
        if(r<=0)return 10;
        trace(r);
        int i=(int)db.size();
        put(stdout,(int)links.size());
        for(int j:links)put(stdout,j<base?2*j:2*(i-j)+1);
        links.clear();
        if(c.empty())return 0;
        add(c,i+life);
    }
    return 11;
}
