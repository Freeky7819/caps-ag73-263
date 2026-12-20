"""Dve 45-kapi z največ šestimi izbrisi. Zapis točk kot števila v bazi tri."""
from pathlib import Path
from math import prod
from collections import Counter
import sys
from concurrent.futures import ProcessPoolExecutor
from functools import lru_cache

def check(ok):
    if not ok:
        raise ValueError('napaka pri 45-kapah')

P0=(4,5,7,8,13,14,16,17,28,29,39,42,45,55,56,66,69,72,90,99,109,110,111,114,
    122,124,131,133,136,137,138,141,148,152,157,161,165,168,171,181,182,203,205,229,233)
V=range(243)
E=(1,3,9,27,81)
A=[bytes(sum(((x//t+y//t)%3)*t for t in E) for y in V) for x in V]
N=bytes(A[i][i] for i in V)
R=bytes(min(i,N[i]) for i in V)

def matrix(t):
    M=[0]
    for v in t:
        M+=[A[v][x] for x in M]+[A[N[v]][x] for x in M]
    check(len(set(M))==len(M))
    return M

def key(p):
    return min(sum(1<<A[N[x]][y] for y in p) for x in p)

def standard():
    check(len(set(P0))==45 and all(N[A[x][y]] not in P0 for x in P0 for y in P0 if x!=y))
    counts=Counter(A[x][N[y]] for x in P0 for y in P0)
    check(Counter(counts[i] for i in V)=={45:1,9:220,0:22})
    basis=[]
    for i in V:
        if not counts[i] and i==R[i] and i not in matrix(basis):basis.append(i)
    b=matrix(basis)
    p=tuple(b.index(i) for i in P0)
    s=tuple(j for j,i in enumerate(b) if not counts[i])
    check(set(E)<=set(s))
    h={N[x] for x in s}
    check(all(N[A[x][y]] not in h for x in h for y in h if x!=y))
    return p,s

P,S=standard()
AX=tuple(x for x in S if x==R[x])
@lru_cache(None)
def group():
    flag=bytes(i in S for i in V)
    def visit(arr):
        if len(arr)==243:
            yield arr
            return
        for v in S:
            if v in arr:continue
            plus=[A[v][x] for x in arr]
            if any(flag[y]!=flag[j] for j,y in enumerate(plus,len(arr))):continue
            minus=[A[N[v]][x] for x in arr]
            if any(flag[y]!=flag[j] for j,y in enumerate(minus,2*len(arr))):continue
            yield from visit(arr+plus+minus)
    actions=[]
    choices={}
    for arr in visit([0]):
        if arr[1]!=R[arr[1]]:continue
        actions.append(tuple(1<<R[i] for i in arr))
        for t in (arr,[N[i] for i in arr]):
            z=tuple(t[x] for x in P)
            choices.setdefault(key(z),z)
    check(len(choices)==22)
    check(len(actions)==7920)
    return actions,list(choices.values())

@lru_cache(None)
def allchoices():
    actions,X=group()
    return X

def orbit(m,actions):
    f=matrix(m)
    a,b,c,d,e,g,h,i,j,k,l=[R[f[x]] for x in AX]
    codes=[v[a]|v[b]|v[c]|v[d]|v[e]|v[g]|v[h]|v[i]|v[j]|v[k]|v[l] for v in actions]
    code=min(codes)
    stabilizer=codes.count(code)
    check(len(codes)%stabilizer==0)
    return code,len(codes)//stabilizer

def greedy(rows,free,limit=14):
    seen=0
    for row in rows:
        for edge in row:
            if not edge&seen:
                seen|=edge
                break
        else:
            free+=1
            if free>=limit:return False
    return True

def split(rows,free,e):
    """Iščemo vsaj 14 več lukenj kot izbrisov, z največ e nadaljnjimi izbrisi."""
    if free>=14:return True
    if len(rows)+free<14 or not e:return False
    if greedy(rows,free):return False
    rows.sort(key=len)
    for j,row in enumerate(rows):
        if len(rows)-j+free<14:break
        d=len(row)
        if d>e:break
        used=sum(row)
        nxt=[]
        bonus=free+1-d
        for r in rows[j+1:]:
            b=tuple(m for m in r if not used&m)
            if not b:bonus+=1
            elif len(b)<=e-d:nxt.append(b)
        if split(nxt,bonus,e-d):return True
    return False

# Vsota indikatorjev v bajtih nima prenosov.
U=sum(1<<(8*i) for i in V)
FLAG=128*U
YBITS=[1<<(8*i) for i in V]
BIT=[1<<i for i in range(90)]
@lru_cache(None)
def prep():
    X=allchoices()
    return [(x,[sum(YBITS[A[i][j]] for j in x) for i in V],
             [[A[z][N[j]] for j in x] for z in V]) for x in X]

def scan(chunk):
    stats=Counter()
    for m in chunk:
        f=matrix(m)
        same={f[i] for i in S}==set(S)
        for t in allchoices():
            y=tuple(f[i] for i in t)
            lookup=[0]*243
            for j,u in enumerate(y):lookup[u]=BIT[j+45]
            for x,shifts,sub in prep():
                packed=sum(map(shifts.__getitem__,y))
                w=((128+6)*U-packed)&FLAG
                if w.bit_count()<14:
                    stats['malo']+=1
                    continue
                if same and key(x)==key([N[i] for i in y]):
                    stats['zrcalo']+=1
                    continue
                free=0
                rows=[]
                while w:
                    r=w&-w
                    w-=r
                    z=(r.bit_length()-1)//8
                    if not (packed>>(8*z))&255:
                        free+=1
                    else:
                        rows.append(tuple(BIT[i]|lookup[v] for i,v in enumerate(sub[z]) if lookup[v]))
                if split(rows,free,6):raise ValueError((m,x,y,free,len(rows)))
                stats['robovi']+=1
    return stats

def verify(workers):
    ms=[tuple(map(int,l.split())) for l in Path(__file__).with_name('okviri.txt').read_text().splitlines()]
    actions,X=group()
    seen=set()
    total=0
    for m in ms:
        check(len(m)==5 and all(i in V for i in m))
        c,k=orbit(m,actions)
        check(c not in seen)
        seen.add(c)
        total+=k
    check(total*2*len(actions)==prod(243-i for i in E))
    print(len(ms),'okvirjev, masa',total,flush=True)
    stats=Counter()
    with ProcessPoolExecutor(workers) as pool:
        for r in pool.map(scan,(ms[i:i+48] for i in range(0,len(ms),48))):
            stats+=r
    check(sum(stats.values())==len(ms)*len(X)**2)
    print(stats)
    print('Za nezrcalni par in 0 <= e <= 6 je največ 13+e lukenj.')

if __name__=='__main__':verify(int(sys.argv[1]) if len(sys.argv)>1 else 1)
