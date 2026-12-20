// Try all direct additions in order. If necessary remove an original point
// with as many freed places as possible, breaking ties by the nearby blockers.
inline int witness(V a){
 int n=(int)a.size(),original=n;a.reserve(113);
 int sec[729]={};bool inside[729]={};
 for(int x:a){assert(!inside[x]);inside[x]=true;}
 for(int j=0;j<n;j++){
    auto &s=th[a[j]];for(int i=0;i<j;++i)++sec[s[a[i]]];
 }
 for(int x:a)assert(!sec[x]);
 for(int loss=0;loss<=16;loss++){
    for(int z=0;z<729;z++)if(!inside[z]&&!sec[z]){
       inside[z]=true;for(int x:a)++sec[th[z][x]];
       a.push_back(z);++n;
       if(n>=103){if(loss)assert(iscap(a,729));return loss;}
    }
    if(loss==16)break;
    int best=0,i0=-1;
    for(int i=0;i<original;i++){
       int cost=0;auto &s=th[a[i]];
       for(int x:a){int m=sec[s[x]];cost+= (m==1?1000:(m==2?30:(m==3?1:0)));}
       if(cost>best){best=cost;i0=i;}
    }
    if(i0<0)break;
    int x=a[i0];a[i0]=a[--original];a[original]=a.back();a.pop_back();--n;
    for(int y:a)--sec[th[x][y]];
    // fill liberated points first, not the position just removed
    int before=n;
    for(int j=0;j<before;j++){
       int z=th[x][a[j]];
       if(!sec[z]&&!inside[z]){
         inside[z]=true;for(int v:a)++sec[th[z][v]];
         a.push_back(z);++n;
         if(n>=103){assert(iscap(a,729));return loss+1;}
       }
    }
    inside[x]=false;
 }
 return -1;
}
