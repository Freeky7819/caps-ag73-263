#pragma once
#include "base.h"
Mask opp[81][256*11];
void prep(){
 for(int i=0;i<81;i++)for(int j=0;j<81;j++)for(int z=0;z<256;z++)if(z&(1<<(j%8)))opp[i][j/8*256+z].set(L[i][j]);
}
inline Mask thru(int x,Mask m){
 auto p=opp[x];Mask a={};for(int i=0;i<8;i++)a=a|p[i*256+((m.l>>(8*i))&255)];
 for(int i=0;i<3;i++)a=a|p[2048+i*256+((m.h>>(8*i))&255)];return a;
}
template<class F> void caps(Mask pool,Mask fixed,int k,F& cb){
 int excess=pool.n()-k;if(excess<0)return;
 if(k==0){cb(fixed);return;}
 int best=-1,bscore=-1;
 for(Mask q=pool;q;){
  int i=q.first();q.reset(i);
  int score=(thru(i,pool)&(pool|fixed)).n()-1;
  if(score>bscore){best=i;bscore=score;if(score>2*excess||score>=8)break;}
 }
 pool.reset(best);
 if(bscore<=2*excess){
  Mask a=fixed;a.set(best);
  caps(pool-thru(best,fixed),a,k-1,cb);
 }
 if(excess)caps(pool,fixed,k,cb);
}

