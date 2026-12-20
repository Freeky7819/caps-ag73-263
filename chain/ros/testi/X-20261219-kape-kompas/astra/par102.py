'''Dve 45-kapi z največ šestimi izbrisi, cilj 102.'''
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from stars import *
def bits(m):
    while m:
        v=m&-m
        yield v.bit_length()-1
        m^=v

def info(x):
    return sum(1<<j for j in x),[sum(1<<A[z][N[j]] for j in x) for z in V]

@lru_cache(None)
def sources():
    return [(x,s,a,*info(x)) for x,s,a in prep()]
def split(rows,free,e):
    if free>=12:return True
    if len(rows)+free<12 or not e:return False
    if greedy(rows,free,12):return False
    rows.sort(key=len)
    for j,row in enumerate(rows):
        if len(rows)-j+free<12:break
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

def scan(chunk):
    stats=Counter()
    for m in chunk:
        f=matrix(m)
        same={f[i] for i in S}==set(S)
        for t in allchoices():
            y=tuple(f[i] for i in t)
            lookup=[0]*243
            for j,u in enumerate(y):lookup[u]=BIT[j+45]
            yp=[sum(YBITS[A[i][j]] for j in y) for i in V]
            iy,Ysub=info(y)
            for x,shifts,sub,Xmask,ix in sources():
                packed=sum(map(shifts.__getitem__,y))
                if same and key(x)==key([N[i] for i in y]):
                    stats['zrcalo']+=1
                    continue
                hi=((128+6)*U-packed)&FLAG
                mid=((128+3)*U-packed)&FLAG
                if mid.bit_count()<16:
                    # Vsaka odprta vsota z r>=4 potrebuje r izbrisov.
                    # Prištejemo zasluge vseh 2r krajišč v vseh stolpcih.
                    w=hi^mid
                    while w:
                        r=w&-w
                        w^=r
                        z=(r.bit_length()-1)//8
                        k=(packed>>(8*z))&255
                        credit=sum(map(yp.__getitem__,bits(Ysub[z]&Xmask)))
                        credit+=sum(map(shifts.__getitem__,bits(ix[z]&iy)))
                        if ((((134-k)*U+credit-packed)&FLAG).bit_count()<12+k):
                            hi^=r
                    if hi.bit_count()<16:
                        hi=mid
                if hi.bit_count()<12:
                    stats['malo']+=1
                    continue
                free=0
                rows=[]
                w=hi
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
    check(stats["malo"]+stats["zrcalo"]+stats["robovi"]==len(ms)*len(X)**2)
    print(stats)
    print('Za nezrcalni par in 0 <= e <= 6 največ 11+e lukenj.')

if __name__=='__main__':verify(int(sys.argv[1]) if len(sys.argv)>1 else 1)
