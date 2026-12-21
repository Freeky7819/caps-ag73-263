#pragma once
#include <cstdint>
#ifndef _MSC_VER
static inline unsigned long long __popcnt64(unsigned long long x){return __builtin_popcountll(x);}
static inline unsigned int __popcnt(unsigned int x){return __builtin_popcount(x);}
static inline unsigned char _BitScanForward64(unsigned long *i,unsigned long long x){if(!x)return 0;*i=__builtin_ctzll(x);return 1;}
static inline unsigned char _BitScanForward(unsigned long *i,unsigned int x){if(!x)return 0;*i=__builtin_ctz(x);return 1;}
#endif
#include <cstring>
