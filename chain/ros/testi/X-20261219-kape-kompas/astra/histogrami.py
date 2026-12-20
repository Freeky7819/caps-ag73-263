"""Razločevanje razredov s preprostimi afinimi invariantami."""
from pathlib import Path
import sys
from itertools import combinations
from collections import Counter,defaultdict
DIR=Path(__file__).resolve().parent
sys.path.insert(0,str(DIR))
from geometry import P,DOT,ALL,NEG,ADD,check
from pairs import A

def hist(z):
    return tuple(sorted(Counter(z).items()))

def secants(X):
    sec=Counter(NEG[ADD[x][y]] for x,y in combinations(X,2))
    return hist(sec[v] for v in ALL if v not in X)

def local(X):
    sec=Counter(NEG[ADD[x][y]] for x,y in combinations(X,2))
    return hist(hist(sec[NEG[ADD[x][y]]] for y in X if y!=x) for x in X)

def signature(X):
    sec=Counter(NEG[ADD[x][y]] for x,y in combinations(X,2))
    return tuple(sorted(sum(sec[NEG[ADD[x][y]]]-1 for y in X if y!=x) for x in X))

def catalog():
    rows=(DIR/'razredi.txt').read_text('ascii').splitlines()
    out=[]
    seen=set()
    for line in rows:
        k,y,l,*s=map(int,line.split())
        key=signature((set(A)-set(s))|{y})
        check(key not in seen and len(key)==k)
        seen.add(key)
        out.append(' '.join(map(str,key)))
    return out

def verify():
    rows=[list(map(int,l.split())) for l in (DIR/'razredi.txt').read_text('ascii').splitlines()]
    base=[[sum(DOT[i][x]==j for x in A) for j in range(3)] for i in P]
    for n in (103,102):
        blocks=defaultdict(list)
        for k,y,l,*s in rows:
            if k!=n:continue
            profiles=[]
            for i,b in zip(P,base):
                v=b.copy()
                v[DOT[i][y]]+=1
                for x in s:v[DOT[i][x]]-=1
                profiles.append(tuple(sorted(v,reverse=True)))
            check(max(p[1] for p in profiles)==41)
            blocks[hist(profiles)].append((set(A)-set(s))|{y})
        print(n,"razredov",sum(map(len,blocks.values())),"različnih histogramov smeri",
              len(blocks),"velikosti skupin",sorted(Counter(map(len,blocks.values())).items()))
        groups=list(blocks.values())
        for f in (secants,local):
            parts=[]
            for group in groups:
                if len(group)==1:
                    parts.append(group)
                    continue
                new=defaultdict(list)
                for X in group:new[f(X)].append(X)
                parts.extend(new.values())
            groups=parts
            print(f.__name__,len(groups),"skupin, velikosti",sorted(Counter(map(len,groups)).items()))
        check(all(len(g)==1 for g in groups))

    data=catalog()
    check(data==(DIR/'podpisi.txt').read_text('ascii').splitlines())
    print("Paralelogrami ločijo vseh",len(data),"razredov.")

def lookup(path):
    lines=Path(path).read_text('utf-8-sig').splitlines()
    check(len(lines) in (102,103) and all(len(s)==6 and set(s)<=set('012') for s in lines))
    X={int(s,3) for s in lines}
    check(len(X)==len(lines) and all(NEG[ADD[i][j]] not in X for i,j in combinations(X,2)))
    code=' '.join(map(str,signature(X)))
    table=(DIR/'podpisi.txt').read_text('ascii').splitlines()
    if code not in table:
        print("V tabeli ni enakega podpisa.")
        return
    print("Ujemanje podpisa v vrstici",1+table.index(code),"datoteke razredi.txt.")
    print("Razred je določen ob pogojih BLIZU.md. Samo ujemanje teh pogojev ne dokazuje.")

if __name__=='__main__':
    if len(sys.argv)>1:lookup(sys.argv[1])
    else:verify()
