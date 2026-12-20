"""Fazni test za 102 in 103. Zunanji projektivni izrek je naveden v FAZA.md."""
import sys
import json
from pathlib import Path
from itertools import combinations
from collections import Counter
sys.path.insert(0,str(Path(__file__).resolve().parent))
from geometry import P,DOT,ALL,NEG,ADD,check
from pairs import A


def triangle_free(n,edges):
    return not any((a,b) in edges and (b,c) in edges and (a,c) in edges
                   for a,b,c in combinations(range(n),3))


def independent(n,edges,k):
    return any(all(p not in edges for p in combinations(I,2)) for I in combinations(range(n),k))


def cubic():
    # Preostanek osmih oglišč pri kubičnem grafu na dvanajstih.
    # Dva soseda oglišča stopnje 2 ter pet preostalih oglišč.
    E={(0,1),(0,2)}
    count=0
    for C in combinations(combinations(range(3,8),2),5):
        e=E.union(C)
        if not triangle_free(8,e):continue
        if any(sum(i in p for p in C)!=2 for i in range(3,8)):continue
        for i in range(3,8):
            for j in range(3,8):
                check(independent(8,e|{(1,i),(2,j)},4))
                count+=1
    check(count>0)
    return count


def choose4():
    # V neodvisni peterici iščemo štirico brez kolinearne trojice.
    T=list(combinations(range(5),3))
    count=0
    for mask in range(1<<len(T)):
        triples=[set(t) for i,t in enumerate(T) if mask>>i&1]
        if any(len(x&y)>1 for x,y in combinations(triples,2)):continue
        check(any(all(p in t for t in triples) for p in range(5)))
        count+=1
    return count


def threshold(n):
    for r in range(49,-1,-1):
        m=n-2*r
        # Kdaj je zagotovljena dopolnitev do projektivnih 49?
        gain=4 if m>=12 else 3 if m>=9 else 2 if m>=3 else 1 if m>=1 else 0
        if r+gain<49 or r+49<94:return r+1
    raise ValueError()


def phase(X,p):
    total=0
    for i in P:
        d=DOT[i]
        counts=[0,0,0]
        for x in X:counts[(d[x]-d[p])%3]+=1
        total+=(counts[1]-counts[2])**2
    return total


def classify(X):
    check(len(X)==len(set(X)) and all(x in ALL for x in X))
    sec=Counter(NEG[ADD[x][y]] for x,y in combinations(X,2))
    check(not set(X).intersection(sec))
    # Vsota kvadratov razlike števcev se zmanjša pri večjem zrcalnem preseku.
    peak,p=max((2*sec[x]+int(x in X),x) for x in ALL)
    check(peak%2==0)
    return p,peak//2,243*(len(X)-peak)


def verify():
    data=json.loads(Path(__file__).with_name('ogledalo.json').read_text('ascii'))
    print('Kubični preostanki',cubic(),'peterice',choose4())
    found={102:Counter(),103:Counter()}
    checked=set()
    for line in Path(__file__).with_name('razredi.txt').read_text('ascii').splitlines():
        n,y,k,*s=map(int,line.split())
        X=(set(A)-set(s))|{y}
        check(len(X)==n)
        p,r,f=classify(X)
        check(p==0 and r>=n-57)
        if (n,r) not in checked:
            check(phase(X,p)==f and phase(X,y)==243*(n-1))
            checked.add((n,r))
        found[n][r]+=1
    for n in (102,103):
        r=threshold(n)
        check(r<=n-57)
        check(sorted(found[n].items())==[tuple(x) for x in data[str(n)]])
        print(n,'razredi z enim dodatkom po parih',sorted(found[n].items()))
        print('Bližina natanko pri vsaj',r,'parih, tedaj vsaj',n-57)
        print('Minimum fazne vsote pri bližnjih do',243*(n-2*(n-57)),
              'pri oddaljenih od',243*(n-2*(r-1)))
    print('Ob projektivnem izreku iz FAZA.md. P102 in P103 sta odprta.')


if __name__=='__main__':
    if len(sys.argv)==1:verify()
    else:
        lines=Path(sys.argv[1]).read_text('utf-8-sig').splitlines()
        check(len(lines) in (102,103) and all(len(s)==6 and set(s)<=set('012') for s in lines))
        X=[int(s,3) for s in lines]
        p,r,f=classify(X)
        check(phase(X,p)==f)
        print('Središče (desetiški indeks)',p,'parov',r,'fazna vsota',f)
        print('bližnja' if r>=threshold(len(X)) else 'oddaljena')
