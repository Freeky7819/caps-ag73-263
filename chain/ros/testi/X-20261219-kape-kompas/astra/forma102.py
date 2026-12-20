"""Kvadratna forma pri oddaljeni 102. Glej FORMA102.md."""
import sys
import json
from pathlib import Path
from itertools import product
from functools import lru_cache
from concurrent.futures import ProcessPoolExecutor
sys.path.insert(0,str(Path(__file__).resolve().parent))
import vrh265
from mnozica import K,v,check,one101

@lru_cache(None)
def profiles(d):
    # Diagonalizacija forme nad F3 in neposredno štetje od projektivnih smeri.
    out=[]
    for rank in range(d+1):
        for sign in ([1,-1] if rank else [1]):
            h=[0,0,0]
            for a in product(range(3),repeat=d):
                if not any(a):continue
                q=sum(x*x for x in a[:rank])
                if sign<0:q-=2*a[rank-1]**2
                h[q%3]+=1
            check(all(n%2==0 for n in h))
            out.append([n//2 for n in h])
    return out

def cases():
    for j in (-1,0):
        for h in profiles(6):yield K[0],'T',j,h
    for j in (2,3,4):yield K[0],'T',j,None
    for name in 'MB':yield K[1],name,5,None
    for j,d in ((6,6),(7,5)):
        for h in profiles(d):yield K[1],'D',j,h
    for name in 'MBD':yield K[2],name,5,None

def job(args):
    row,bad=args
    t,branch,j,h,count,limit,w=row
    t=tuple(t)
    b=t[1]
    check(all(type(q)==int for q in w+[count,limit]) and 0<=limit<1092)
    check(j!=5 or limit==0)
    zero={-1:(0,1,2,3),0:(0,),2:(2,),3:(3,),4:(),5:(),6:(0,),7:()}[j]
    nz=tuple(i for i in range(4) if j<=4 and i not in zero) if j!=7 else (0,)
    special=branch=='M' or (branch=='B' and b==101)
    delta=int(branch=='B')
    n=2*int(special)+len(nz)+2*int(h is not None)
    a0,w0=w[7:7+n],w[7+n:]
    check(len(w0)==22+2*(branch=='T')+2*special+(branch=='D')+int(limit>0))
    check(min(w0)>=0)
    penalty=w0[-1] if limit else 0
    check(penalty>0 or not limit)
    def extension(t,mode,rows):
        rows[0]=[x for x in v.D if x[1]<=40]
        if branch=='T':rows[1]=rows[0].copy()
        if branch=='M':rows[1]=[y for y in rows[1] if v.m.fits6(y,'hill',False)]
        if branch=='B':
            support=one101()
            if b==100:
                support={v.m.sort(tuple(r[k]-int(k==i) for k in range(3))) for r in support for i in range(3)}
            rows[1]=[y for y in rows[1] if y in support]
        if branch=='D':
            rows[1]=[y for y in rows[1] if y[1]<=41 and (b==100 or y[0]<=42 or y[1]<=39)]
        rows,points,glob,c0=v.extend(w0[:20])(t,mode,rows)
        @lru_cache(None)
        def pair(x,y):
            r=(x[1]-x[2])%3
            # Druge vsote uporabljamo izključno pri T.
            s=(y[1]-y[2])%3 if b==102 else 0
            values=(r,s,(r+s)%3,(r-s)%3)
            if any(values[i] for i in zero):return None
            support=[]
            sp=special and min(y)<=22+delta
            if special:
                support.extend((364*sp-56,364*sp*(22-min(y))-(11*(112-b+delta)-20*delta)))
            support.extend(364*(values[i]==0)-121 for i in nz)
            if h is not None:
                support.extend(364*int(r==0 and -x[0]%3==i)-h[i] for i in (0,1))
            cost=sum(u*q for u,q in zip(support,a0,strict=True))
            cost+=w0[20]*(1-364*(x[0]>=42))+w0[21]*(1-364*(x[0]>=41))
            if branch in ('T','D'):cost+=w0[22]*(1-364*(max(y)>=42))
            if branch=='T':cost+=w0[23]*(1-364*(max(y)>=41))
            if special:
                cost+=w0[22]*(2*102**2+54*102-364*sp*v.m.vh(x)[0])
                cost+=w0[23]*(2*t[2]**2+54*t[2])
            return cost,sp
        def bonus(X):
            x,y,z=X
            q=pair(x,y)
            if q is None or not vrh265.test(X):return None
            cost,sp=q
            if sp:cost-=364*w0[23]*v.m.vh(z)[0]
            return points(X)+cost
        return rows,bonus,glob,c0
    n,mx=v.m.grids(t,('any',)*3,6,'base',w[:7],bad,{},rule=v.rule102,
                   extension=extension,earlier=K[:3],penalty=penalty,limit=limit,prune_empty=True)
    check(n==count and n>0 and mx<0,(t,j,branch,n,count,mx))
    return n,mx,None if not penalty else limit+2+(-mx-1)//penalty

def verify(workers):
    data=json.loads(Path(__file__).with_suffix('.json').read_text('ascii'))
    P=v.m.profiles(265,112)
    C=v.m.critical(265,112,7,P)
    check([q for q in C if q[0]==102]==K)
    bad={q for q in C if q[0]>=103}|{q for q in P if q[0]>103}
    todo=[]
    for (t,name,j,h),row in zip(cases(),data,strict=True):
        check(row[:4]==[list(t),name,j,h])
        todo.append((row,bad.union(q for q in K if q>t)))
    out=[]
    limits={t:[] for t in K[:3]}
    with ProcessPoolExecutor(workers,initializer=v.m.regime,initargs=(False,True)) as pool:
        for (row,_),r in zip(todo,pool.map(job,todo),strict=True):
            t=tuple(row[0])
            print(t,*row[1:4],*r,flush=True)
            out.append(r)
            if r[2] is not None:limits[t].append(r[2])
    print('Vej',len(out),'mrež',sum(t[0] for t in out),'maksimum',max(t[1] for t in out))
    check(not limits[K[2]] and limits[K[0]] and limits[K[1]])
    for t,bounds in limits.items():
        if bounds:print('Prva',t,'smeri iz T,U,V vsaj',min(bounds))
    k=min(r for seq in limits.values() for r in seq)
    print('Ob vhodih FORMA102 je prva T ali U, oba velika sloja sta oddaljena.')
    print('Smeri iz T,U,V vsaj',k,'različnih oddaljenih 101-podkap vsaj',102*k)

if __name__=='__main__':verify(int(sys.argv[1]) if len(sys.argv)>1 else 1)
