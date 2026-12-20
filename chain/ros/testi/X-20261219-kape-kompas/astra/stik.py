"""Štetje parov med slojema pri pragu 26. Glej STIK.md."""
from pathlib import Path
from itertools import combinations
from collections import Counter
import json
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from geometry import V,ALL,ADD,NEG,DOT,check
from pairs import A


def cap(K):
    check(all(NEG[ADD[x][y]] not in K for x,y in combinations(K,2)))


def scan(K,threshold):
    # Vsak par določa enega od 729 centrov.
    hist=Counter()
    for u in ALL:
        if u>=NEG[u]:continue
        L=[[x for x in K if DOT[u][x]==i] for i in range(3)]
        hits=[]
        for X,Y in combinations(L,2):
            if max(len(X),len(Y))<41:continue
            R=Counter(NEG[ADD[x][y]] for x in X for y in Y)
            for p,n in R.items():
                if n>=threshold:hits.append((p,n))
        check(len(hits)<=1)
        if hits:
            p,n=hits[0]
            check(p==0)
            hist[n]+=1
    return hist


def verify():
    cert=json.loads(Path(__file__).with_suffix('.json').read_text('ascii'))
    h=json.loads(Path(__file__).with_name('precni.json').read_text('ascii'))[0]
    check(type(h)==int and h==26)
    M=set(A)
    cap(M)
    check(len(M)==112 and all(NEG[x] in M for x in M))
    pairs=Counter(NEG[ADD[x][y]] for x,y in combinations(M,2))
    other=max(pairs[x] for x in ALL if x)+1
    check(other<h)
    count=0
    tested=0
    for u in ALL:
        if u>=NEG[u]:continue
        L=[{x for x in M if DOT[u][x]==i} for i in range(3)]
        z,a,b=map(len,L)
        if a+1<41 and b+1<41:continue
        check((z,a,b)==(22,45,45))
        count+=1
        for y in ALL:
            if DOT[u][y] or y in M:continue
            check(any(NEG[ADD[x][y]] in L[0] for x in L[0]))
            tested+=1
    lower=45-(112-(103-1))
    check(lower>=h and count==cert['directions'] and tested==cert['tests'])
    lines=Path(__file__).with_name('stik103.txt').read_text('ascii').splitlines()
    X={V.index(tuple(map(int,s))) for s in lines}
    check(len(X)==len(lines)==103 and len(X&M)==102)
    cap(X)
    hist=scan(X,h)
    check(min(hist)==lower and sum(hist.values())==count)
    check(sorted([k,v] for k,v in hist.items())==cert['witness'])
    print('Stranska sloja z vsaj enim velikosti 41 ali več')
    print('Ob vhodih STIK.md je število prečnih parov do',h-1,'ali vsaj',lower)
    print('Smeri z vsaj',h,'ujemajočimi se pari je 0 ali',count)
    print('Pri bližnji kapi zunaj njenega središča največ',other)
    print('Pregledi dodatne točke',tested,'histogram priče',sorted(hist.items()))


if __name__=='__main__':verify()
