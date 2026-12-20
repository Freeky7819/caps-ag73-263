"""Vsi afini razredi z velikim presekom pri velikostih od 99 do 112."""
from pathlib import Path
import sys
from itertools import combinations
from math import comb
from collections import Counter
DIR=Path(__file__).resolve().parent
sys.path.insert(0,str(DIR))
from blizu import A,group,stabilizers,ADD,NEG,check

def cycles(pts,m):
    left=set(pts)
    while left:
        a=min(left)
        b=a
        l=0
        while b in left:
            left.remove(b)
            l+=1
            b=m[b]
        check(a==b)
        yield l

def factor(p,c,r):
    # Pomnoži s c+z^r, zavrzi previsoke stopnje.
    for j in reversed(range(len(p))):
        p[j]=c*p[j]+(p[j-r] if j>=r else 0)

def fixed(m,y):
    p=[1]+[0]*4
    pairs={frozenset((i,j)) for i,j in combinations(A,2) if NEG[ADD[i][j]]==y}
    singles=set(A)-set.union(*(set(e) for e in pairs))
    check(len(pairs)==10 and len(singles)==92 and m[y]==y)
    while pairs:
        edge=min(pairs,key=min)
        a=b=min(edge)
        e=edge
        l=0
        while e in pairs:
            pairs.remove(e)
            b=m[b]
            e=frozenset(m[v] for v in e)
            l+=1
        check(e==edge and b in edge)
        factor(p,2*int(b==a),l)
    for l in cycles(singles,m):
        if l<len(p):factor(p,1,l)
    return p

def contained():
    # Akcijo potrebujemo samo na 112 točkah.
    from geometry import V
    codes=[(x,[(j,k) for j,k in enumerate(V[x]) if k]) for x in A]
    G=group()
    count=Counter()
    for mat in G:
        both=[(0,v,NEG[v]) for v in mat]
        m={}
        for x,support in codes:
            y=0
            for j,k in support:y=ADD[y][both[j][k]]
            m[x]=y
        count[tuple(sorted(cycles(A,m)))]+=1
    total=[0]*14
    for lengths,num in count.items():
        p=[1]+[0]*13
        for l in lengths:
            if l<len(p):factor(p,1,l)
        for i,k in enumerate(p):total[i]+=num*k
    check(count[(1,)*112]==1 and all(x%len(G)==0 for x in total))
    print("Cikličnih tipov na M",len(count),flush=True)
    return [v//len(G) for v in total]

def compute():
    inside=contained()
    other=[]
    for y,stab in stabilizers():
        allp=[fixed(m,y) for m in stab]
        direct=[sum(comb(10,j)*2**(10-j)*comb(92,r-j) for j in range(r+1))
                for r in range(5)]
        check(direct in allp)
        nums=list(map(sum,zip(*allp)))
        check(all(x%len(stab)==0 for x in nums))
        other.append([v//len(stab) for v in nums])
    lines=["n vsebovane dodatek1 dodatek13 skupaj"]
    for n in range(112,98,-1):
        a=inside[112-n]
        b,c=(v[103-n] if n<=103 else 0 for v in other)
        if n==103:check((b,c)==(10,8))
        if n==102:check((b,c)==(655,198))
        lines.append(' '.join(map(str,(n,a,b,c,a+b+c))))
    return '\n'.join(lines)+'\n'

def verify():
    result=compute()
    print(result,end='')
    check(result==(DIR/'stevila.txt').read_text('ascii'))

if __name__=='__main__':verify()
