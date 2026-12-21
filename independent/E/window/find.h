int nodes,limit;
Mask neigh[4][81][4];
int order[4],maxi[4],minimum[4];
bool dfs(Four p,Four c,int k){
 if(++nodes>limit)return true;
 int bounds[4],total=0;
 for(int i=0;i<4;i++){
  int count=c[i].n(),n=p[i].n();
  if(n+count<minimum[i])return false;
  bounds[i]=min(n,maxi[i]-count);total+=bounds[i];
 }
 if(total<k)return false;
 if(k==0){answer=c;return true;}
 // Greedy cover by cliques of forbidden pairs, visiting large pools first
 int list[324],end[324],n=0,z=0;
 Four left=p;
 for(int j=0;j<4;j++){
  int i=order[j];
  while(left[i]){
   int x=left[i].first();left[i].reset(x);
   list[n++]=i*81+x;
   Four q={};for(int l=j+1;l<4;l++){int a=order[l];q[a]=left[a]&neigh[i][x][a];}
   for(int l=j+1;l<4;l++){
    int a=order[l];if(!q[a])continue;
    int y=q[a].first();left[a].reset(y);list[n++]=81*a+y;
    for(int h=l+1;h<4;h++){int b=order[h];q[b]=q[b]&neigh[a][y][b];}
   }
   end[z++]=n;
  }
 }
 if(z<k)return false;
 while(z>=k){
  int stop=z==1?0:end[z-2];z--;
  while(n>stop){
   int v=list[--n],i=v/81,x=v%81;p[i].reset(x);
   Four r=p,cc=c;
   for(int a=0;a<4;a++)if(i!=a)r[a]=r[a]-neigh[i][x][a];
   r[i]=r[i]-thru(x,c[i]);cc[i].set(x);
   if(cc[i].n()==maxi[i])r[i]={};
   if(dfs(r,cc,k-1))return true;
   if(p[i].n()<bounds[i]){bounds[i]--;if(--total<k)return false;}
   if(p[i].n()+c[i].n()<minimum[i])return false;
  }
 }
 return false;
}
bool search(Four p,int k,int budget,Four c={},const int* target=nullptr){
 nodes=0;limit=budget;
 for(int i=0;i<4;i++){
  maxi[i]=target?target[i]:20;minimum[i]=target?target[i]:0;
  if(maxi[i]==c[i].n())p[i]={};
  order[i]=i;
  for(Mask q=p[i];q;){
   int x=q.first();q.reset(x);
   for(int j=0;j<4;j++)if(j!=i)neigh[i][x][j]=thru(x,edge[i][j]);
  }
 }
 sort(order,order+4,[&](int a,int b){return p[a].n()>p[b].n();});
 return dfs(p,c,k);
}
