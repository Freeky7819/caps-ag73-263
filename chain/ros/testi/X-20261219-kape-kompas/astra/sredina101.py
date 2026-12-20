"""Preskus skupnega histograma na vseh X=(A−D)∪{y}, |D|=12, y zunaj A."""
from pathlib import Path
import sys
ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT))
from lega import P, DOT, A, facts, labels
from geometry import check, ADD, NEG
from blizu import generate
from math import comb
from itertools import product,combinations
from collections import Counter
import json
C = json.loads((ROOT/'isti_objekt.json').read_text('utf8'))


def enumerate101():
    check(set(C['A']) == set(A) and len(A) == 112)
    check(all(NEG[ADD[x][z]] not in A for x, z in combinations(A, 2)))
    check(all(NEG[x] in A for x in A))
    check(all(tuple(sum(DOT[u][i]==j for i in A) for j in range(3))==v
              for u,v in zip(P,facts())))
    archive = generate()
    check(archive == (ROOT/'razredi.txt').read_text('ascii'))
    # Kot pri prag101.labels101. Izbrisni besedi imata dve štiribitni
    # polji na smer. Offset +1 je za eno zunanjo točko.

    source=[(s,y) for row in archive.splitlines()
            for n,y,j,*s in [tuple(map(int,row.split()))] if n==102]
    check(len(source)==853 and len(P)==364 and sum(x[0]==22 for x in facts())==56)
    code={}
    for sp,c,r in ((0,40,36),(1,22,45)):
        for i,j in product(range(-1,13),repeat=2):
            k=11-i-j
            if min(i,j,k)<-1 or sum(max(0,z) for z in (i,j,k))>12:continue
            val=16*(i+1)+(j+1)
            key=sp,c-i,r-min(j,k),r-max(j,k)
            # Sprejmemo vse možnosti, tudi če ne uporabimo meje 45.
            code[sp,val]=key
    keys=sorted(set(code.values()))
    costs=[{i:1<<(9*keys.index(q)) for (t,i),q in code.items() if t==s} for s in (0,1)]
    us=sorted(zip(P,facts()),key=lambda row:row[1][0]==22)
    def word(x):
        return int.from_bytes(bytes((16,1,0)[DOT[u][x]] for u,_ in us),'little')
    words={x:word(x) for x in A}
    shift=int.from_bytes(bytes([17])*364,'little')
    a,b=(d.__getitem__ for d in costs)
    # Za število ponovitev zadošča devet bitov, ker je smeri 364.
    H={}
    for idx,(s,y) in enumerate(source):
        check(len(set(s))==11 and set(s)<=set(A) and y not in A)
        check(all(NEG[ADD[y][a]] not in set(A)-set(s) for a in set(A)-set(s)))
        w=shift-word(y)+sum(map(words.__getitem__,s))
        for x in set(A)-set(s):
            t=(w+words[x]).to_bytes(364,'little')
            h=sum(map(a,t[:308]))+sum(map(b,t[308:]))
            if h not in H:H[h]=(idx,x)
    for m in C['models']:
        s,y=source[m['row']]
        check(sorted(s+[64])==m['D'] and y==C['y'])
        check(sorted((set(A)-set(m['D']))|{y})==m['X'])
    nz=[i for i in range(len(keys)) if any(h>>(9*i)&511 for h in H)]
    return [keys[i] for i in nz],[[h>>(9*i)&511 for i in nz] for h in H],list(H.values())


def same_pair():
    u,v=C['models']
    y=C['y']
    sec=[(a,b) for a,b in combinations(sorted(A),2) if NEG[ADD[a][b]]==y]
    def support(D):
        D=set(D)
        for a,b in sec:D.remove(a if a in D else b)
        return sorted(min(i,NEG[i]) for i in [ADD[p][NEG[y]] for p in D])
    check(support(u['D'])==support(v['D'])==[41,45])
    check(len(set(u['D'])^set(v['D']))==8)
    def plain(D):
        return Counter(tuple(sorted(k[1:],reverse=True)) for k in labels(D,y))
    l,r=map(plain,(u['D'],v['D']))
    check({x for x in A if min(ADD[x][NEG[y]],NEG[ADD[x][NEG[y]]])==41}=={39})
    check({x for x in A if min(ADD[x][NEG[y]],NEG[ADD[x][NEG[y]]])==45}=={46,64})
    base={46,64,39}
    free=[s for s in sec if not set(s)&base]
    check(len(free)==9 and 39 not in set(sum(sec,())))
    X=[plain(base|set(t)) for t in product(*free)]
    check(l in X and r in X)
    print('Nosilca 41 in 45, postavitev',len(X),'različnih histogramov',len(set(tuple(sorted(h.items())) for h in X)))
    K=sorted(set(l)|set(r))
    J=[{i for i,h in enumerate(X) if 2*h[k]==l[k]+r[k]} for k in K]
    for n in range(1,5):
        for t in combinations(range(len(K)),n):
            if not set.intersection(*(J[i] for i in t)):
                check(n==2 and [(K[i],(l[K[i]]+r[K[i]])//2) for i in t]==[((34,34,33),23),((38,32,31),21)])
                print('Najkrajša ovira med pozitivnimi frekvencami v tej legi',[(K[i],(l[K[i]]+r[K[i]])//2) for i in t])
                return
    check(False)


def run():
    K,H,_=enumerate101()
    plain=[tuple(sorted(k[1:],reverse=True)) for k in K]
    L=sorted(set(plain))
    groups=[[i for i,l in enumerate(plain) if l==k] for k in L]
    def join(h):
        return bytes([sum(h[i] for i in g) for g in groups]+list(h))

    rows=[join(h) for h in H]
    R=set(rows)
    check(len(R)==len(H)==len({r[:len(L)] for r in R})==36253)
    check((len(L),len(K))==(59,71))
    check(all(sum(h)==364 for h in H))
    print('Različnih histogramov',len(R),'navadnih in označenih rubrik',len(L),len(K))
    for J,off in ((L,0),(K,len(L))):
        col=[int.from_bytes(bytes(r[off+i]>0 for r in rows),'little') for i in range(len(J))]
        pairs=sum(bool(a&b) for a,b in combinations(col,2))
        bad=sum(1 for a,b,c in combinations(col,3) if a&b and a&c and b&c and not (a&b&c))
        print(len(J),'rubrik, izvedljivih parov',pairs,'nezdružljivih trojic z vsemi pari',bad)
        check((pairs,bad)==((1705,277) if off==0 else (2479,495)))
        if not off:
            a,b,c=[col[L.index(l)] for l in ((39,36,26),(40,35,26),(44,35,22))]
            check(not (a&b&c))
            print('Število histogramov po parih',[(t&u).bit_count() for t,u in combinations((a,b,c),2)])

    endpoints=[]
    for m in C['models']:
        h=Counter(labels(m['D'],C['y']))
        check(set(h)<=set(K))
        r=join([h[k] for k in K])
        check(r in R)
        endpoints.append(r)
    p,q=endpoints
    check(p!=q and all((a+b)%2==0 for a,b in zip(p,q)))
    t=bytes((a+b)//2 for a,b in zip(p,q))
    check(t not in R)
    small=[(min(k),t[i]) for i,k in enumerate(L) if min(k)<=23]
    print('Sredina, majhne smeri',sum(n for v,n in small),
          'vsota minimumov',sum(n*v for v,n in small),
          'smeri z vsaj 42',sum(t[i] for i,k in enumerate(L) if max(k)>=42))

    # Bit 8*j pomeni, da j-ti model doseže natančno ciljno frekvenco.
    masks=[int.from_bytes(bytes(r[i]==k for r in rows),'little') for i,k in enumerate(t)]
    check(all(a&b&c for a,b,c in combinations(masks,3)))
    print('Vsaka trojica natančnih frekvenc dosežena',comb(len(t),3),'od',comb(len(t),3))
    ix=[L.index(tuple(k)) for *k,v in C['quad']]
    check([t[i] for i in ix]==[l[-1] for l in C['quad']] and len(set(ix))==4)
    distances=[sum((r[i]-t[i])**2 for i in ix) for r in rows]
    low=min(distances)
    check(low>0)
    print('Nedosežena četverica',C['quad'],'minimum vsote kvadratov',low)
    print('Število prič za vsake tri od štirih',
          [(a&b&c).bit_count() for a,b,c in combinations([masks[i] for i in ix],3)])

    # Dvojiško razvejitev je predlagala veja Sence, PR #280.
    u=L.index(tuple(C['split_x']))
    js=[L.index(tuple(j)) for j in C['split_z']]
    def pair(r):
        return r[u],sum(r[j] for j in js)
    vals=[pair(r) for r in rows]
    check(all(x<=34 or x+z>=36 for x,z in vals))
    check(min(z for x,z in vals if x==35)==1)
    check(pair(t)==(35,0))
    check(all(any(r[u]==35 and r[j]>0 and sum(r[k] for k in js if k!=j)==0
                  for r in rows) for j in js))
    print('Razcep x<=34 ali x+z>=36. Konca in sredina',pair(p),pair(q),pair(t))


if __name__=='__main__':
    run()
    same_pair()
