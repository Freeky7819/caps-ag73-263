"""Ali je vsaka bližnja 103-kapa prepoznavna iz samih velikosti rezov?"""
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from stars import V,P,S,A,N,check
from face import vec,dot
from spomin import auto
from itertools import combinations,product
from collections import Counter
from math import comb

def signature(a,b):
    return max(a,b)<=3 or (min(a,b)<=2 and max(a,b)<=4)

def projections():
    H=list(S)+[243+x for x in P]+[486+N[x] for x in P]
    def proj(i,j,x):
        return (i*(x//243)+dot(vec(j),vec(x%243)))%3
    table=[]
    for i,j in [(1,0)]+[(i,j) for i in range(3) for j in V if j<N[j]]:
        z=[proj(i,j,x) for x in H]
        if z.count(0)==22:
            check(z.count(1)==z.count(2)==45)
            table.append(z)
    check(len(table)==56)
    check(all(sum(z[i]==0 for z in table)==11 for i in range(112)))
    check(all(sum(z[i]==z[j]==0 for z in table)>=2 for i,j in combinations(range(112),2)))
    return table

def reps():
    G=auto()
    seen=set()
    for c in combinations(range(len(S)),3):
        if c in seen:continue
        for g in G:
            t=tuple(sorted(S.index(g[S[i]]) for i in c))
            seen.add(t)
        yield c
    check(len(seen)==comb(22,3))

def forms6():
    H=[(0,*vec(x)) for x in S]+[(1,*vec(x)) for x in P]+[(2,*vec(N[x])) for x in P]
    check(len(set(H))==112 and all(tuple((-x-y)%3 for x,y in zip(p,q)) not in H for p,q in combinations(H,2)))
    return H

def extend(b,v):
    return b+[tuple((x+k*y)%3 for x,y in zip(q,v)) for k in (1,2) for q in b]


def bridge(R,T):
    check(len(R)==2)
    H=forms6()
    def basis(idx):
        b=[(0,)*6]
        for j in idx:b=extend(b,H[j])
        check(len(set(b))==729)
        return b
    u=basis([0,2,11,30,31,32])
    v=basis([34,36,37,14,65,2])
    image=dict(zip(u,v))
    check({image[h] for h in H}==set(H))
    check({image[H[i]] for i in R[0]}=={H[i] for i in R[1]})
    witness={H[i] for i in range(112) if i not in R[0]}
    text=Path(__file__).with_name('izjema103.txt').read_text('ascii')
    check(sorted(''.join(map(str,p)) for p in witness)==text.splitlines())
    print('Oba kandidata po novem izboru smeri sta linearno ekvivalentna.')
    print('Izjema, število izbrisov v obeh velikih slojih',sorted(pattern(T,R[0]).items()))


def pattern(T,lost):
    return Counter(tuple(sorted(sum(z[i]==j for i in lost) for j in (1,2))) for z in T)


def outlier():
    from naboj import ones
    hs=ones()[1]
    nums=[sum(v for (a,b,c),v in h.items() if signature(45-a,45-b)) for h in hs]
    check(len(nums)==18 and min(nums)>0)
    print('Ena zunanja točka, število smeri s prvim znakom',sorted(Counter(nums).items()))


def cross():
    # Preseki dveh razdelitev s prvim slojem 45 pri oddaljeni kapi.
    # Med seboj pravokotnih koordinat ne zahtevamo.
    from itertools import permutations
    rows=set(permutations((18,18,9)))|{(15,15,15)}
    candidates=[]
    for x in rows:
        for y,z in product(range(18),repeat=2):
            if (x[0],y,z) not in rows or max(x[1:])>17:continue
            for b in range(29,41):
                c=103-45-b
                if c>=z and b>=y:
                    candidates.append(b+max(x[1:])+17+c-z)
    print('Za dva sloja s 45 točkami ob drugih do 40 je vsota drugih največ',max(candidates))
    check(max(candidates)<80)


def faces40():
    masks=[0]*45
    total=0
    for u in V:
        if u>=N[u]:continue
        row=[dot(vec(u),vec(x)) for x in P]
        for j in range(3):
            if row.count(j)==18:
                for i,t in enumerate(row):
                    if t==j:masks[i]|=1<<total
                total+=1
    dist=Counter(total-(a|b|c|d|e).bit_count() for a,b,c,d,e in combinations(masks,5))
    check(sum(dist.values())==comb(45,5) and min(dist)>0)
    print('18-rezi po 5 izbrisih iz P, vseh izbir',sum(dist.values()),'najmanj',min(dist))

def run():
    outlier()
    cross()
    faces40()
    primary=[]
    exceptional=set()
    T=projections()
    first=list(reps())
    print('Trojice',first,flush=True)
    mid=range(22)
    big=range(22,67)
    other=range(67,112)
    base=list(combinations(big,3))
    for mode,tail in [('6',big),('5+1',other),('5+0',mid)]:
        Q=list(combinations(big,3)) if mode=='6' else [(a,b,c) for a,b in combinations(big,2) for c in tail]
        size=len(Q)
        masks=[]
        for z in T:
            bank={}
            for i,(a,b,c) in enumerate(Q):
                h=(z[a],z[b],z[c])
                key=h.count(1),h.count(2)
                if key not in bank:bank[key]=bytearray((size+7)//8)
                bank[key][i//8]|=1<<(i%8)
            B={k:int.from_bytes(w,'little') for k,w in bank.items()}
            masks.append({(a,b):sum(m for (i,j),m in B.items() if not signature(a+i,b+j))
                          for a in range(7) for b in range(7-a)})
        # Pri 5+0 je četrti izbris v S. Oba dela izbrisov v velikem sloju uredimo.
        count=left=0
        for U in first:
            rows=[(tuple(z),z[a],z[b],z[c],M) for z,M in zip(T,masks) for a,b,c in [U]]
            for v,w,d in base:
                count+=1
                remain=(1<<size)-1
                for z,a,b,c,M in rows:
                    h=a,b,c,z[v],z[w],z[d]
                    remain &= M[h.count(1),h.count(2)]
                    if not remain:break
                while remain:
                    q=remain&-remain
                    remain^=q
                    a,b,c=Q[q.bit_length()-1]
                    if d>=a or c in U:continue
                    left+=1
                    lost=U+(v,w,d,a,b,c)
                    h=pattern(T,lost)
                    check(sum(h.values())==56 and h[0,6]==2 and h[0,5]==6)
                    check(not any(signature(*k) for k in h))
                    exceptional.add(tuple(sorted(h.items())))
                    if mode=='6':primary.append(lost)
        print(mode,count,size,left,flush=True)
    check(len(exceptional)==1)
    bridge(primary,T)
    print('Največ razredov bližnjih 103-kap brez prvega znaka',len(primary)-1)
if __name__=='__main__':run()
