"""Tri meje za sedem razsežnosti. Vhodne izreke navaja MEJA.md."""
import sys
import json
from concurrent.futures import ProcessPoolExecutor
from itertools import permutations, product, chain
from functools import lru_cache
from math import comb
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
from collections import Counter

def check(ok,why='napaka v certifikatu'):
    if not ok:
        raise ValueError(why)

def sort(x):
    return tuple(sorted(x,reverse=True))

def profiles(n,m):
    return [(a,b,n-a-b) for a in range(m,(n+2)//3-1,-1)
            for b in range(min(a,n-a),(n-a+1)//2-1,-1) if b<=n-a]

def vh(p):
    a,b,c=p
    return (a*a+b*b+c*c-a*b-b*c-a*c,(2*a-b-c)*(2*b-a-c)*(2*c-a-b))

def critical(n,m,d,allowed):
    L=(3**d-1)//2
    P=[p for p in profiles(n,m) if p in allowed]
    v,h=vh(P[-1])
    check(P[-1][0]-P[-1][2]<=1)
    V=n*(3**d-n)//2-L*v
    H=n*(3**d-n*n)-L*h
    check(V>0)
    return [p for p in P if vh(p)[0]>v and (vh(p)[1]-h)*V<=(vh(p)[0]-v)*H]

DELTA={(20,16,6):3,(16,15,11):24,(18,18,6):4,(16,14,12):36,
       (18,17,7):18,(15,15,12):3,(18,12,12):6,(14,14,14):27}

CLASSIC=False
REPEAT=False

def regime(classic,repeat=False):
    global CLASSIC,REPEAT
    REPEAT=repeat
    CLASSIC=classic
    permitted.cache_clear()

def options(n):
    if CLASSIC:
        if n>=107:return ('hill',)
        if n>=105:return ('nc','hill')
        return ('any',)
    if n>=106:return ('hill',)
    if n>=104:return ('nc','hill')
    return ('any',)

def fits6(x,mode,strict):
    a,b,c=sort(x)
    if mode=='one':
        check(a+b+c==103)
        return b<=41 and (12<=c<=23 or (c>=26 and a<=41 and b<=37))
    if mode=='hill':return c<=22 or (a<=40 and b<=36)
    if mode=='nc':return b<=41 and (not strict or a<43 or b<41)
    check(mode=='any')
    return True

def fits5(x,mode):
    a,b,c=sort(x)
    n=a+b+c
    if n<41:return True
    if n==41:return (a,b,c) not in ((20,19,2),(20,18,3),(19,19,3),(19,18,4))
    if mode=='delta':return (a,b,c) in DELTA
    return a<=15 or (a<=18 and c<=9) or (n==42 and mode!='full' and (a,b,c) in DELTA)

@lru_cache(None)
def layer(d,n,mode,strict=False):
    return [x for x in profiles(n,45 if d==6 else 20)
            if (fits6(x,mode,strict) if d==6 else fits5(x,mode))]

def fullmode(n):
    return ('full','delta') if n==42 else ('full',) if n>42 else ('',)

def cen(x):
    a,b,c=x
    return a if (b-c)%3==0 else b if (a-c)%3==0 else c

def entries(x,d,mode):
    n=sum(x)
    v,h=vh(x)
    L=(3**d-1)//2
    res=[L*v-n*(3**d-n)//2,L*h-n*(3**d-n*n)]
    if mode=='one':
        res.extend([364*int(min(x)<=23)-56,364*(22-min(x) if min(x)<=23 else 0)-90])
    if mode=='hill':
        res.extend([364*int(min(x)<=22)-56,364*max(0,22-min(x))-11*(112-n)])
    if mode=='full':
        res.extend([121*int(min(x)<=9)-55,121*max(0,9-min(x))-11*(45-n)])
    if mode=='delta':
        res.extend(121*int(sort(x)==p)-k for p,k in DELTA.items())
    return res

def deleted(x,k):
    opts=[sum(comb(u-v,k) for u,v in zip(p,x)) for t in ((45,45,22),(40,36,36))
          for p in set(permutations(t)) if all(u>=v for u,v in zip(p,x))]
    return min(opts),max(opts)

def coefficients(t,modes,rows,d,kind,w,prices):
    # Vsota je X + Y + Z + mešani člen + tri vrednosti na prečnih profilih.
    a,b,c=t
    L=(3**d-1)//2
    check(all(type(i)==int for i in w))
    w=iter(w)
    weights=[[next(w) for _ in entries(r[0],d,m)] for r,m in zip(rows,modes)]
    cross=next(w)
    constant=-(L-1)*a*b*c*cross
    cross*=3*L
    extra=kind in ('extra','del')
    center=[0,0,0]
    global_center=special=ordinary=0
    limits=[]
    energies=[0,0,0]
    def bound(lo,hi):
        nonlocal constant
        p,q=next(w),next(w)
        check(min(p,q)>=0,'negativna utež omejitve')
        constant+=q*hi-p*lo
        return L*(p-q)
    if extra:
        check(d==6 and (modes[0]=='hill' or (modes[0]=='one' and kind=='extra')))
        for i,n in enumerate(t):
            if n%3:center[i]=bound(121*n,121*n+243)
        if sum(t)%3:
            u=364*sum(t)-cen(t)
            global_center=bound(u,u+729)
        if kind=='del':
            for k,scale in ((2,121),(3,40)):
                base=comb(112-a,k)
                total=scale*base
                if all(lo==hi for lo,hi in (deleted(x,k) for x in rows[0])):
                    limits.append((k,bound(total,total),0))
                else:
                    limits.append((k,bound(0,total),bound(total,364*base)))
        for j,n in enumerate((b,c),1):
            energies[j]=bound(0,2*n*n+54*n)
        cap=min(b,c)
        special=bound(20*b*c-9*(112-a+int(modes[0]=="one"))*cap,20*b*c+36*cap)
        if a>=109:
            ordinary=bound(121*b*c,121*b*c+243*cap)
            u=bound(56*b*c-243*(112-a)*cap,56*b*c)
            special+=27*u
            ordinary-=4*u
    check(next(w,None) is None)
    def score(i,x,sp):
        val=sum(v*k for v,k in zip(entries(x,d,modes[i]),weights[i]))
        if i==0:
            val+=constant
            for k,p,q in limits:
                lo,hi=deleted(x,k)
                val+=lo*p+hi*q
        if d==6 and (t[i],modes[i]) in prices:
            val-=prices[t[i],modes[i]][sort(x)]
        return val+center[i]*cen(x)+sp*energies[i]*vh(x)[0]
    return score,cross,special,ordinary,global_center

@lru_cache(None)
def permitted(d,x,y):
    # Vrni vse možne tretje velikosti v prečni trojici.
    out=[]
    for z in range(1+(45 if d==6 else 20)):
        u=x+y+z
        if d==6:
            ok=u<=112 and any(fits6((x,y,z),m,False) for m in options(u))
        else:
            ok=u<=45 and fits5((x,y,z),'')
        if ok:out.append(z)
    return out

def grids(t,modes,d,kind,w,bad,prices,anchor_price=None,detail=None,earlier=(),penalty=0,limit=0,rule=None,charge=None,extension=None,prune_empty=False):
    strict=not (CLASSIC or REPEAT) and d==6 and max(t)<=105
    rows=[layer(d,a,m,strict) for a,m in zip(t,modes)]
    if detail:
        from sest import additions
        w,bonus,rows[1]=additions(t,rows[1],w,*detail)
    if extension:
        check(d==6 and not detail)
        rows,bonus,cg,c0=extension(t,modes,rows)
    score,cross,spec,ordinary,g=coefficients(t,modes,rows,d,kind,w,prices)
    if extension:g+=cg
    X,Y,Z=rows
    Y=[p for y in Y for p in ((y,y[::-1]) if y[0]>y[1]>y[2] else (y,))]
    Z=[p for z in Z for p in sorted(set(permutations(z)))]
    # Za fiksna x in y preverimo vseh devet testov hkrati z bitnimi množicami.
    m=45 if d==6 else 20
    bits=[[0]*(m+1) for _ in range(3)]
    for j,z in enumerate(Z):
        for i,v in enumerate(z):bits[i][v]|=1<<j
    allowed=rule or permitted
    mask=[[[sum(bits[k][v] for v in allowed(d,x,y)) for y in range(m+1)]
           for x in range(m+1)] for k in range(3)]
    lim=112 if d==6 else 45
    table=[[None]*(lim+1) for _ in range(lim+1)]
    for p in profiles(sum(t),lim):
        if p in bad:continue
        if d==5:
            if p not in anchor_price:continue
            val=121*anchor_price[p]
        else:
            val=g*cen(p)-364*penalty*int(p in earlier)
        for i,j,_ in permutations(p):
            table[i][j]=val
    # Številčni položaji v maski so indeksi urejenih vrstic Z.
    best=None
    valid=0
    extra=anchor_price[t] if d==5 else 0
    extra+=limit*penalty
    if extension:extra+=c0
    for sp in (False,True):
        xs=[x for x in X if (d==6 and min(x)<=22+int(modes[0]=="one"))==sp]
        if not xs:continue
        ys=[(y,score(1,y,sp)) for y in Y]
        zs=[(*z,score(2,z,sp)) for z in Z]
        for x in xs:
            r,s,u=x
            sx=score(0,x,sp)+extra
            for (p,q,h),sy in ys:
                # Za indeks tretje vrstice k velja i+j=-k.
                bits0,bits1,bits2=mask
                v=(bits0[r][p]&bits0[s][h]&bits0[u][q]&
                   bits1[r][h]&bits1[s][q]&bits1[u][p]&
                   bits2[r][q]&bits2[s][p]&bits2[u][h])
                if not v:continue
                k0,k1,k2=cross*(r*p+s*h+u*q),cross*(r*h+s*q+u*p),cross*(r*q+s*p+u*h)
                if ordinary or (sp and spec):
                    # Osrednji nivo je pri posebnem x zadnji, sicer prvi (a>=109).
                    if sp:
                        k0+=(ordinary+spec)*q
                        k1+=(ordinary+spec)*p
                        k2+=(ordinary+spec)*h
                    else:
                        k0+=ordinary*p
                        k1+=ordinary*h
                        k2+=ordinary*q
                val0=sx+sy
                rp,sq,rq,sh,rh,sp0=r+p,s+q,r+q,s+h,r+h,s+p
                while v:
                    bit=v&-v
                    v-=bit
                    l,j,k,zs0=zs[bit.bit_length()-1]
                    a0=table[rp+l][sq+j]
                    if a0 is None:continue
                    a1=table[rq+k][sh+l]
                    if a1 is None:continue
                    a2=table[rh+j][sp0+k]
                    if a2 is None:continue
                    val=val0+zs0+k0*l+k1*j+k2*k+a0+a1+a2
                    if charge and penalty:
                        hits=(charge(r,p,l,s,q,j,u,h,k)+charge(r,q,k,s,h,l,u,p,j)
                              +charge(r,h,j,s,p,k,u,q,l))
                        val-=364*penalty*hits
                    if detail or (extension and bonus):
                        inc=bonus((x,(p,q,h),(l,j,k)))
                        # Samo za izrecni geometrijski filter vseh dvigov središča.
                        if prune_empty and inc is None:continue
                        val+=inc
                    if val>=0:
                        raise ValueError((t,modes,x,(p,q,h),(l,j,k),val))
                    valid+=1
                    if best is None or val>best:best=val
    return valid,best

def interior(t,modes,data):
    tables={}
    branches={(n,m,tuple(p),u,v):w for n,m,p,u,v,w in data['inner']}
    count=0
    for n,m,values in data['funcs']:
        check((n,m) in zip(t,modes) and m=='nc' and n in ((105,106) if CLASSIC else (104,105)))
        P=layer(6,n,m,not (CLASSIC or REPEAT))
        check(len(P)==len(values) and all(type(u)==int for u in values))
        prices=dict(zip(P,values))
        tables[n,m]=prices
        absent=set()
        for p in critical(n,45,6,prices):
            check(p[2]<42)
            for u,v in product(fullmode(p[0]),fullmode(p[1])):
                w=[364*i for i in branches.pop((n,m,p,u,v))]
                cnt,_=grids(p,(u,v,''),5,'base',w,absent,{},prices)
                count+=cnt
            absent.add(p)
    check(not branches)
    return tables,count

LIMIT=7
SECOND=16

def many(n,P,C):
    # Podporna premica skozi najbolj uravnotežen in najbolj skrajen nekritični profil.
    v0,h0=vh((91,91,90))
    v1,h1=vh((103,103,66))
    def score(v,h):
        return (h1-h0)*v-(v1-v0)*h
    check(all(score(vh(p)[0]-v0,vh(p)[1]-h0)<=0 for p in P if p not in C))
    den=max(score(vh(p)[0]-v0,vh(p)[1]-h0) for p in C)
    V=n*(2187-n)//2-1093*v0
    H=n*(2187-n*n)-1093*h0
    check(den>0 and score(V,H)>0)
    return (score(V,H)+den-1)//den

def solve(job):
    t,previous,chunk=job[:3]
    second=len(job)==4
    L=[]
    for modes,kind,w in chunk:
        modes=tuple(modes)
        p=t
        if w=='pair':
            check(modes[:2]==('hill','hill') and p[0]+p[1]>=214 and p[2]>12)
            L.append((p,modes,'pair',0,0,None))
            continue
        if kind=='swap':
            p=(p[1],p[0],p[2])
            modes=(modes[1],modes[0],modes[2])
            kind='del'
        check(kind in ('base','del','extra','inner'))
        price,sub={},0
        if kind=='inner':
            price,sub=interior(p,modes,w)
            w=w['top']
        penalty=0
        earlier=set()
        if not (CLASSIC or REPEAT) and t[0]<=105:
            earlier={r for r in previous if r[0]<=105}
            if second:
                earlier={r for r in earlier if 104 in r}
            if kind=='inner' or t==(104,103,65):
                penalty=w[-1]
                check(type(penalty)==int and penalty>=0)
                w=w[:-1]
        hits,top=grids(p,modes,6,kind,w,previous-earlier,price,earlier=earlier,penalty=penalty,limit=SECOND if second else LIMIT)
        L.append((p,modes,kind,hits,sub,top))
    return L

def jobs(cert,n):
    allp=set(profiles(n,112))
    previous=set()
    work=[]
    for p,chunk in cert:
        p=tuple(p)
        check(p in allp and p not in previous)
        keys=set(product(*(options(i) for i in p)))
        if p[0]==p[1]:
            keys={m for m in keys if m[0]<=m[1]}
        check(len(chunk)==len(keys) and {tuple(c[0]) for c in chunk}==keys)
        work.append((p,previous.copy(),chunk))
        previous.add(p)
    check(set(critical(n,112,7,allp))<=previous)
    return work

def six():
    data=json.loads(Path(__file__).with_name('sest.json').read_text(encoding='ascii'))
    ws={(tuple(p),u,v):w for p,u,v,w in data}
    allowed=layer(6,107,'nc',False)
    absent=set()
    count=0
    prices=dict.fromkeys(allowed,0)
    for p in critical(107,45,6,allowed):
        for u,v in product(fullmode(p[0]),fullmode(p[1])):
            h,_=grids(p,(u,v,''),5,'base',ws.pop((p,u,v)),absent,{},prices)
            count+=h
        absent.add(p)
    check(not ws)
    print('Dopolnitev 107, matrik',count,flush=True)

def verify(workers,classic=False,repeat=False):
    check(not (classic and repeat))
    regime(classic,repeat)
    if CLASSIC:six()
    if REPEAT:
        from sest import verify106
        verify106(sys.modules[__name__])
    data=json.loads(Path(__file__).with_name('klasika.json' if CLASSIC else 'ponovitev.json' if REPEAT else 'meja.json').read_text(encoding='ascii'))
    n=sum(data[0][0])
    check(n==(274 if CLASSIC else 273 if REPEAT else 272))
    work=jobs(data,n)
    # Posamezna naloga uporablja le profile pred njo v certifikatu.
    if not (CLASSIC or REPEAT):
        first={p for p in profiles(n,112) if max(p)>105}
        k=len(first)
        check({p for p,_,_ in work[:k]}==first)
        check(all(kind!='inner' for _,_,chunk in work[:k] for m,kind,w in chunk))
        check(all(set(p[:2]) & {104,105} and p[0]<=105 for p,_,_ in work[k:]))
        possible=set(profiles(n,105))
        critical_set=set(critical(n,105,7,possible))
        check({p for p,_,_ in work[k:]}==critical_set)
        count=many(n,possible,critical_set)
        first_profile=work[k][0]
        check(first_profile==(105,105,62))
        more=many(n,possible-{first_profile},critical_set-{first_profile})
        alt=json.loads(Path(__file__).with_name('price.json').read_text(encoding='ascii'))
        check([p for p,_ in alt]==[p for p,_ in data[k:]])
        extra=jobs(data[:k]+alt,n)[k:]
        work.extend((*task,True) for task in extra)
        check(all((p[0] in (104,105) and p[1]<=105 and p[2]<104)
                  for p in critical_set))
        obs=min(c+(a if a>43 else 0) for a,b,c in profiles(105,45) if a>=43 and b==41)

    results=[]
    with ProcessPoolExecutor(workers,initializer=regime,initargs=(classic,repeat)) as pool:
        for i,z in enumerate(pool.map(solve,work)):
            results.extend(z)
            if not (CLASSIC or REPEAT) and i+1==k:
                print("Brez H3 je pri velikosti",n,"izključenih",k,"profilov.")
                print("Vsi rezi so med",n-2*105,"in",105,flush=True)
            if (i+1)%25==0:print('Pregledanih profilov',i+1,flush=True)
    print('Število profilov',len(data),'vej',len(results))
    print('Zunanje matrike',sum(l[3] for l in results),'notranje matrike',sum(l[4] for l in results))
    print('Največja zunanja leva stran',max(l[5] for l in results if l[5] is not None))
    if not (CLASSIC or REPEAT):
        print('Pri velikosti',n,'je kritičnih smeri vsaj',count)
        print('Najmanj',min(count,LIMIT+1),'različnih smeri vsebuje pričo proti H3.')
        directions=min(count,LIMIT+1)
        check(directions>0 and obs>0)
        print('Če ni takega 105-reza, je potrebnih vsaj',min(more,SECOND+1),'smeri.')
        print('Različnih 104-kap, ki kršijo H3, je vsaj',min(more,SECOND+1,obs+directions-1))
        print('Pri samostojnem klicu je H3 vhod. Izpeljava je v spomin.py in LICE.md.')
    print('Ob vhodnih izrekih v MEJA.md in predhodnih geometrijskih pregledih je a(7) <=',n-1)
    return n-1

if __name__=='__main__':
    args=sys.argv[1:]
    verify(next((int(x) for x in args if x.isdigit()),1),'--klasika' in args,'--ponovi' in args)
