"""Pregled dveh rezov. Bitna mesta 7j ... 7j+6 pripadajo paru ±P[j]."""
from geometry import (V,E,NEG,ADD,P,rep,M,DOT,SING,check,transpose,inverse,
                      image,copies)
from forms import root, decode
from collections import Counter
from functools import lru_cache

U = sum(1<<(7*j) for j in range(len(P)))
WIDTH = 7*len(P)
FLAG = 64*U
POS = {v:1<<(7*j) for j,v in enumerate(P)}
BASE = 16*U+4*sum(POS[x] for x in M)
PERP = {i:3*sum(POS[x] for x in P if DOT[i][x]==0) for i in M}
A = sorted(M)+[NEG[i] for i in sorted(M)]
SUB = [[ADD[v][NEG[x]] for x in A] for v in range(729)]
BITS = [1<<i for i in range(224)]

@lru_cache(maxsize=1)
def cases():
    return [tuple(i for i,v in enumerate(SING) if v in c) for c in copies()]

def setup(n):
    t=root(decode(n))
    ix=image(inverse(t))
    it=image(transpose(t))
    a=[rep[ix[i]] for i in SING]
    b=[rep[it[i]] for i in SING]
    return a,b

def low(m,e):
    return ((e+64)*U-m)&FLAG

def unpack(w):
    while w:
        x=w&-w
        yield P[(x.bit_length()-1)//7]
        w^=x

def edge_masks(a,c,ys):
    number=[0]*729
    for j,i in enumerate(c):
        number[a[i]]=BITS[112+j]
        number[NEG[a[i]]]=BITS[168+j]
    return [(v,tuple(BITS[j]|number[w] for j,w in enumerate(SUB[v]) if number[w]))
            for v in ys]

def possible(lst, budget, target):
    """Sprosti oba konca vsakega rezerviranega roba, obračunaj enega."""
    if target<=0:
        return True
    if len(lst)<target:
        return False
    # Medsebojno disjunktni robovi zahtevajo različne izbrise.
    if len(lst)>25 or target<=budget+4:
        used=miss=0
        for row in lst:
            for edge in row:
                if not edge&used:
                    used|=edge
                    break
            else:
                miss+=1
                if miss+budget>=target:
                    break
        if miss+budget<target:
            return False
    lst=sorted(lst,key=len)
    # Prazne lahko vzamemo vse.
    z=sum(not r for r in lst)
    if z>=target:
        return True
    target-=z
    lst=lst[z:]
    for i in range(len(lst)-target+1):
        chosen=lst[i]
        left=budget-len(chosen)
        if left<0:
            return False
        if target==1:
            return True
        mask=sum(chosen)
        rest=[]
        for r in lst[i+1:]:
            q=tuple(x for x in r if not (x&mask))
            if len(q)<=left:
                rest.append(q)
        if possible(rest,left,target-1):
            return True
    return False

def scan(ns,e=10,target=12,threshold=10):
    cs=cases()
    counts=Counter()
    bad=[]
    for n in ns:
        a,b=setup(n)
        # Prištej 4 za točke druge kape in 3 za vsako skupno pravokotno smer.
        # Število skupnih smeri shranjujemo nad zadnjim mestom.
        vals=[4*POS[x]+(PERP[y]+(1<<WIDTH) if y in M else 0)
              for x,y in zip(a,b)]
        for idx,c in enumerate(cs):
            h=sum(map(vals.__getitem__,c))
            k=h>>WIDTH
            m=BASE+(h&((1<<WIDTH)-1))-k*U
            w=low(m,threshold)
            count=2*w.bit_count()+int(2*k<=threshold)
            counts[count]+=1
            if count<target:
                continue
            ys=list(unpack(w))
            if target>e+1 and direct_pairs(a,c,ys):
                continue
            ys+=[NEG[i] for i in ys]
            if 2*k<=threshold:
                ys.append(0)
            rows=edge_masks(a,c,ys)
            if possible([r for v,r in rows],e,target):
                bad.append((n,idx))
    return counts,bad



def direct_pairs(a,c,ys):
    """Izberi en rob za vsak ±z skupaj z nasprotnim, brez skupnih krajišč."""
    remaining=sum(SIGNED[a[i]] for i in c)
    used=0
    for v in ys:
        row=remaining & INTER[v]
        while row:
            b=row.bit_length()-1
            r=PROJECT[ADD[v][NEG[b]]]
            if not used & r:
                used|=r
                remaining^=SIGNED[b]
                break
            row^=1<<b
        else:
            return False
    return True

SIGNED=[(1<<x)|(1<<NEG[x]) for x in range(729)]
PROJECT=[1<<rep[x] for x in range(729)]
INTER=[sum(1<<j for j in row) for row in SUB]
