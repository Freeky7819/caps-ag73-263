"""Morebitna 268-kapa vsebuje oddaljen rez z vsaj 103 točkami.
Predhodne leme, dokaz in ukazi so v NUJNI103.md.
"""
import sys
import json
from concurrent.futures import ProcessPoolExecutor
from functools import lru_cache
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
import meja as m
from meja import check
from naboj import ones

PATH=Path(__file__).with_name('nujni103.json')


@lru_cache(None)
def rule(d,x,y):
    check(d==6)
    def fits(z):
        a,b,c=m.sort((x,y,z))
        n=a+b+c
        if n<103:return True
        if n==103:return c<=23 or (a<=41 and b<=37)
        return n<=112 and m.fits6((a,b,c),'hill',False)
    return [z for z in range(46) if fits(z)]


def lifted(t,weights,counter):
    # Za vsak profil x upoštevamo vse dvige v polno Hillovo kapo.
    from itertools import permutations
    from math import comb
    a,b,c=t
    check(106<=a<=108 and len(weights)==6 and all(type(q)==int for q in weights))
    u,v,l,r,s,h=weights
    check(min(l,r,s,h)>=0)
    def extension(t,modes,rows):
        table={}
        for x in rows[0]:
            choices=[]
            for full in [(45,45,22),(40,36,36)]:
                for p in set(permutations(full)):
                    d=[i-j for i,j in zip(p,x)]
                    if min(d)<0:continue
                    center=p.index(22) if 22 in p else p.index(40)
                    val=sum(w*(364*sum(comb(f,k) for f in d)-scale*comb(112-a,k))
                            for k,scale,w in [(2,121,u),(3,40,v)])
                    val+=-121*b*c*l+(121*b*c+243*c)*r
                    val+=-(56*b*c-243*(112-a)*c)*s+56*b*c*h
                    mult=364*((l-r)+(27 if 22 in p else -4)*(s-h))
                    choices.append((center,val,mult))
            check(choices)
            table[x]=choices
        def bonus(X):
            x,y,z=X
            choices=table[x]
            counter[0]+=len(choices)
            return max(val+k*(y[0]*z[-i]+y[1]*z[(-i-1)%3]+y[2]*z[(-i-2)%3])
                       for i,val,k in choices)
        return rows,bonus,0,0
    return extension


def local(row):
    t,mode,kind,count,peak,w,*rest=row
    t=tuple(t)
    check(mode in ('hill','one') and kind in ('del','extra','lift'))
    check(type(peak)==type(count)==int and peak<0 and count>0)
    # t je največji profil po leksikografskem vrstnem redu.
    bad={p for p in m.profiles(268,112) if p>t or p[1]>=103}
    extension=None
    prices={}
    if mode=='one':
        check(t[0]==103 and kind=='extra')
        labels,H=ones()
        check(set(labels)<=set(m.layer(6,103,'one',True)))
        def extension(t,modes,rows):
            rows[0]=labels
            return rows,None,0,0
        if rest:
            f,=rest
            check(len(f)==len(labels) and all(type(u)==int for u in f))
            prices[103,'one']=dict(zip(labels,f))
            check(all(sum(h[p]*u for p,u in zip(labels,f))<=0 for h in H))
    else:check(not rest)
    counter=[0]
    if kind=='lift':
        check(mode=='hill')
        extension=lifted(t,w[9:11]+w[-4:],counter)
        w=w[:9]+w[11:-4]
        kind='extra'
    n,h=m.grids(t,(mode,'any','any'),6,kind,w,bad,prices,rule=rule,extension=extension)
    check((counter[0] or n)==count and h==peak,(t,mode,n,h,count,peak))
    return n,h,count


def verify(workers):
    from razmik import limits
    gap=limits()
    P=m.profiles(268,112)
    for a,b,c in P:
        if b<103:continue
        d=224-a-b+int(a==103)+int(b==103)
        check(0<=d<=20 and (27 if d<=16 else gap[d])<c)
    print('Po mejah za pare odpade',sum(b>=103 for a,b,c in P),'profilov.',flush=True)
    jobs=json.loads(PATH.read_text('ascii'))
    needed={(p,mode) for p in P if p[0]>=103 and p[1]<=102
            for mode in (('hill','one') if p[0]==103 else ('hill',))}
    check(len(jobs)==len(needed) and {(tuple(r[0]),r[1]) for r in jobs}==needed)
    with ProcessPoolExecutor(workers,initializer=m.regime,initargs=(False,True)) as pool:
        out=list(pool.map(local,jobs))
    print('Največjih profilov',len({p for p,mode in needed}),'vej',len(out))
    print('Matrik',sum(n for n,h,j in out),'z dvigi',sum(j for n,h,j in out),'največja leva stran',max(h for n,h,j in out))
    import prag102
    lower=prag102.verify(workers)
    check(lower==103)
    print('Vsaka 268-kapa ima oddaljen rez z vsaj',lower,'točkami.')
    print('Po dopolnitvi 105 je ta rez velik 103 ali 104.')
    print('Če velja P103, potem pogojno a(7) <=',sum(prag102.T)-1)


if __name__=='__main__':verify(int(sys.argv[1]) if len(sys.argv)>1 else 1)
