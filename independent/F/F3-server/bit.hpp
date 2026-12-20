#pragma once
#include "geom.hpp"
#ifdef _MSC_VER
#include <intrin.h>
inline int pc(U x){return (int)__popcnt64(x);}
inline int bot(U x){unsigned long r;_BitScanForward64(&r,x);return (int)r;}
#else
inline int pc(U x){return __builtin_popcountll(x);}
inline int bot(U x){return __builtin_ctzll(x);}
#endif
struct Bits{
 U x=0,y=0;
 int count()const{return pc(x)+pc(y);}
 int take(){if(x){int i=bot(x);x&=x-1;return i;}int i=bot(y);y&=y-1;return i+64;}
 bool has(int i)const{return ((i<64?x:y)>>(i&63))&1;}
 void add(int i){(i<64?x:y)|=U(1)<<(i&63);}
 void del(int i){(i<64?x:y)&=~(U(1)<<(i&63));}
 Bits operator&(Bits b)const{return {x&b.x,y&b.y};}
 Bits operator-(Bits b)const{return {x&~b.x,y&~b.y};}
};
inline Bits full={~U(0),(U(1)<<17)-1},bit[81][81];

