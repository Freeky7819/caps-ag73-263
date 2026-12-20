"""Koliko dodatnih projektivnih smeri sprosti brisanje v 48-kapi?"""
from itertools import product,combinations
from collections import Counter
import json
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from meja import check

def norm(x):
    j=next(a for a in x if a)
    return tuple((a*j)%3 for a in x)


def models():
    # Farr in Lisonek, 4.2
    P=[p for p in product(range(3),repeat=6) if any(p) and norm(p)==p]
    check(len(P)==364)
    F=[]
    for p in P:
        key=''.join(str(i+1) for i,a in enumerate(p) if a)
        if ((len(key)==6 and p.count(2)%2==0) or key in ('134','136','145','235','246','156')
            or (key in ('123','124','125','126') and p[0]==p[1])):F.append(p)
    # Edel in Bierbrauer, norme v F9
    D=[[x for x in product(range(3),repeat=2) if sum(a*a for a in x)%3==j] for j in range(3)]
    B=[(1,j)+a+b for j in (1,2) for a,b in product(D[j],repeat=2)]
    B.extend(x+a+b for x in ((1,0),(0,1)) for r,s in ((0,1),(2,0)) for a in D[r] for b in D[s])
    return P,{'FL':sorted(F),'EB':sorted(B)}


def secants(P,K):
    check(len(set(K))==len(K)==48 and set(K)<=set(P))
    S={p:[] for p in P if p not in K}
    for i,j in combinations(range(len(K)),2):
        for k in (1,-1):
            q=norm(tuple((a+k*b)%3 for a,b in zip(K[i],K[j])))
            check(q in S)
            S[q].append((i,j))
    for pairs in S.values():
        check(pairs and len(set(sum(pairs,())))==2*len(pairs))
    return S


def opened(S,d):
    scores=Counter()
    for p,pairs in S.items():
        if len(pairs)>d:continue
        # Iz vsakega para izberemo prvo krajišče, če je v množici,
        # sicer drugo. Če je izbrano drugo, prvo ni dovoljeno.
        for seq in product(*pairs):
            forbidden=set(seq)
            forbidden.update(a for a,b in pairs if b in forbidden)
            fixed=sum(1<<i for i in seq)
            rest=[1<<i for i in range(48) if i not in forbidden]
            for ext in combinations(rest,d-len(seq)):
                scores[fixed+sum(ext)]+=1
    return scores

def certificate():
    P,M=models()
    data={}
    for tag,K in M.items():
        S=secants(P,K)
        H=[]
        for d in range(1,7):
            scores=opened(S,d)
            H.append([len(scores),max(scores.values(),default=0)])
        data[tag]=[list(sorted(map(len,S.values()))),H]
    return data


if __name__=='__main__':
    D=certificate()
    check(D==json.loads(Path(__file__).with_suffix('.json').read_text('ascii')))
    for tag,(S,H) in D.items():
        print(tag,Counter(S),H)
        print('Pri vsaj 42 parih iz modela je velikost največ',
              max([96]+[96-d+2*f for d,(n,f) in enumerate(H,1)]))
