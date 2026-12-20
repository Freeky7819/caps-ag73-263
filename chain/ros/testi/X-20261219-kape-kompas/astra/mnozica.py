"""Število kritičnih smeri pri 265. Glej MNOZICA.md."""
import sys
import json
from pathlib import Path
from concurrent.futures import ProcessPoolExecutor
sys.path.insert(0,str(Path(__file__).resolve().parent))
import ista
from ista import check,v
from nujni101 import one101

K=[(102,b,163-b) for b in (102,101,100,99)]
cases=('T','MDB','MS','MS')

def evaluate(args):
    row,bad,cap=args
    t,branch,limit,count,w=row
    t=tuple(t)
    check(all(type(q)==int for q in w+[count,limit]) and min(w[7:])>=0)
    check(0<=limit<1092 and (limit==0)==(t==K[-1]))
    checks=[(0,42,1),(0,41,cap)]
    if branch=='T':checks.extend([(1,42,1),(1,41,cap)])
    if branch=='D':checks.append((1,42,1))
    check(len(w)==27+len(checks)+int(limit>0))
    p=w[-1] if limit else 0
    check(p>0 or not limit)
    def extension(t,mode,rows):
        rows[0]=[x for x in v.D if x[1]<=40]
        if branch=='T':rows[1]=rows[0].copy()
        if branch=='M':rows[1]=[y for y in rows[1] if v.m.fits6(y,'hill',False)]
        if branch=='B':rows[1]=[y for y in rows[1] if y in one101()]
        if branch in ('S','D'):rows[1]=[y for y in rows[1] if y[1]<=41]
        rows,points,glob,c0=v.extend(w[7:27])(t,mode,rows)
        a,b={},{}
        for j,d in enumerate((a,b)):
            for x in rows[j]:
                d[x[0]]=sum(w[27+h]*(l-364*int(x[0]>=s))
                              for h,(i,s,l) in enumerate(checks) if i==j)
        def bonus(X):
            return points(X)+a[X[0][0]]+b[max(X[1])]
        return rows,bonus,glob,c0
    n,h=v.m.grids(t,('any',)*3,6,'base',w[:7],bad,{},rule=v.rule102,
                  extension=extension,earlier=K,penalty=p,limit=limit)
    check(n==count and n>0 and h<0,(t,branch,n,count,h))
    return n,h,None if not p else limit+2+(-h-1)//p

def verify(workers):
    data=json.loads(Path(__file__).with_suffix('.json').read_text('ascii'))
    bad,C=v.init(265)
    bad.update(q for q in C if q[0]>=103)
    check([q for q in C if q[0]==102]==K)
    check(all(q in bad for q in v.m.profiles(265,112) if q[1]>=103))
    # Za U,V,W tudi ob prisotnosti poljubnega večjega profila iz K.
    todo=[]
    for t in K[1:]:
        for k in v.modes(t):
            row=data['all'].pop(0)
            check(tuple(row[0])==t and row[1]==k and row[2]=='any' and row[7]=='echo')
            todo.append((row,bad.copy()))
    check(not data['all'])
    ista.execute(todo,workers)
    bounds=[]
    for cap in (3,1):
        todo=[]
        for t,letters in zip(K,cases,strict=True):
            for letter in letters:
                row=data[str(cap)].pop(0)
                check(tuple(row[0])==t and row[1]==letter)
                todo.append((row,bad.union(q for q in K if q>t),cap))
        check(not data[str(cap)])
        out=[]
        with ProcessPoolExecutor(workers,initializer=v.m.regime,initargs=(False,True)) as pool:
            for (row,_,_),r in zip(todo,pool.map(evaluate,todo),strict=True):
                print(tuple(row[0]),row[1],cap,*r,flush=True)
                out.append(r)
        lower=min(r[2] for r in out if r[2] is not None)
        bounds.append(lower)
        print('DVE41, dovoljeno število slojev 41+',cap,'mrež',sum(r[0] for r in out),
              'maksimum',max(r[1] for r in out),'kritičnih smeri z oddaljeno 102 vsaj',
              lower,'in različnih oddaljenih 101-podkap vsaj',102*lower,flush=True)
    check(bounds[0]<=bounds[1])

if __name__=='__main__':verify(int(sys.argv[1]) if len(sys.argv)>1 else 1)
