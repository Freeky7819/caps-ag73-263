from pathlib import Path
src=Path('base.h').read_text().replace('#include <intrin.h>','''#ifdef _MSC_VER
#include <intrin.h>
#else
#include <x86intrin.h>
#define __popcnt64 __builtin_popcountll
#define __popcnt __builtin_popcount
#endif''')
Path('base.h').write_text(src)
src=Path('e2.cpp').read_text()
i=src.index('   for(int z=0;z<243;z++){',src.index('// Need'))
j=src.index('   risks++;',i)
src=src[:i]+src[j:]
src=src.replace('if(m==81)test(f);else go(m*3,f,ns);','if(m==81)test(f);else go(m*3,f,ns);')
Path('server2.cpp').write_text(src)
src=Path('stage.cpp').read_text().replace('int b=3^3^i^j^a;', 'int b=i^j^a;').replace('int a=(i^j)==1?i^2:(i^j)==2?i^1:i^1;', 'int a=((i^j)==1 ? (i^2) : (i^1));')
src=src.replace('num_threads(7)','').replace('int calls,budget;', 'long long calls,budget;').replace('bool check(int b)', 'bool check(long long b)').replace('int limit=atoi(argv[3]),step=atoi(argv[4]);','long long limit=atoll(argv[3]);int step=atoi(argv[4]);').replace('int k,n;istringstream', 'int k;long long n;istringstream')
src=src.replace('  while(p[i].n()>=bound){','''  while(p[i].n()>=bound){''')
Path('server3.cpp').write_text(src)

