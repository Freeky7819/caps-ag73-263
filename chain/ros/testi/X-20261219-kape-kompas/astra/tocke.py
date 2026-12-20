"""Koordinate vseh predstavnikov iz razredi.txt in zgled z enajstimi izbrisi."""
from pathlib import Path
import sys
from itertools import combinations
DIR=Path(__file__).resolve().parent
sys.path.insert(0,str(DIR))
from geometry import V,NEG,ADD,check,enc
from pairs import A

def representatives():
    def trits(i):return ''.join(map(str,V[i]))
    for row in (DIR/'razredi.txt').read_text('ascii').splitlines():
        n,y,length,*deleted=map(int,row.split())
        X=(set(A)-set(deleted))|{y}
        check(len(X)==n and all(NEG[ADD[a][b]] not in X for a,b in combinations(X,2)))
        yield ' '.join(map(trits,sorted(X)))

def example():
    lines=(DIR/'kapa236.txt').read_text('ascii').splitlines()
    X={int(s[:6],3) for s in lines if s[6]=='1'}
    Y={int(s[:6],3) for s in lines if s[6]=='2'}
    z=enc((1,)*6)
    deleted={x for x in X if ADD[z][NEG[x]] in Y}
    check(len(deleted)==11)
    result={s for s in lines if s[6]!='1' or int(s[:6],3) not in deleted}
    result.add('2222220')
    check(len(result)==226)
    for x,y in combinations(result,2):
        check(''.join(str((-int(u)-int(v))%3) for u,v in zip(x,y)) not in result)
    return sorted(result)

def verify():
    rows=list(representatives())
    check(rows==(DIR/'tocke_razredov.txt').read_text('ascii').splitlines())
    pts=example()
    check(pts==(DIR/'kapa226.txt').read_text('ascii').splitlines())
    print('Neposredno preverjenih predstavnikov',len(rows))
    print('Velikost primera po 11 izbrisih in dodatku',len(pts))

if __name__=='__main__':verify()
