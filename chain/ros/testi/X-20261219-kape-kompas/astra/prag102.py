"""Morebitna 268-kapa ima rez z vsaj 103 točkami. Glej PRAG102.md."""
from collections import defaultdict
from concurrent.futures import ProcessPoolExecutor
from itertools import permutations, product
from pathlib import Path
import json
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from meja import cen, vh, profiles, check

T=(102,102,64)
P=profiles(268,102)
Q=(486,243)
PATH=Path(__file__).with_name('prag102.json')


def forms(d):
    F={(1,0,0)}
    for _ in range(d):
        F={tuple(y[i]+2*y[(i-j)%3] for i in range(3)) for y in F for j in range(3)}
    return {(b//2,c//2) for _,b,c in F}


def freeze(x):
    return tuple(map(freeze,x)) if type(x)==list else x


def read():
    raw=json.loads(PATH.read_text('ascii'))
    data={freeze(k):(n,h,w) for k,n,h,w in raw}
    check(len(raw)==len(data))
    for n,h,w in data.values():
        check(type(n)==type(h)==int and n>0 and h<0 and all(type(v)==int for v in w))
    return data


def order(data):
    # Vsak ključ mora biti upravičen v trenutku uporabe.
    seen=set()
    def use(*k):
        if k not in data:return False
        check(k not in seen)
        seen.add(k)
        return True
    check(use('force'))
    G={(e,f) for e in (0,1) for f in forms(7) if not use('general',e,f)}
    check(all(e==0 for e,f in G))
    active={f:set(range(5)) for e,f in G}
    check(use('rank',4))
    for f,allowed in active.items():
        allowed.remove(4)
        for i in range(4):
            if use('moment',i,f):allowed.remove(i)
        check(3 not in allowed)
    rest=set()
    for f,allowed in active.items():
        ids=tuple(sorted(allowed))
        for i in ids:
            if use('pair',i,f,ids):continue
            if i>=2:
                rest.add((i,f))
                continue
            for b,c in forms(6):
                if not use('small',i,f,ids,b,c):rest.add((i,f,b,c))
    check(rest=={(1,Q,0,243),(2,Q)})
    check(use('extra'))
    check({f for f in forms(6) if not use('full',2,*f)}=={(81,81)})
    # A in B lahko zamenjamo. Za C upoštevamo omejitev forme ranga dve.
    check({f for f in forms(5) if not use('part',0,*f)}=={(54,54)})
    opt={(0,0),(81,0),(0,81),(27,27)}
    check({f for f in opt if not use('part',2,*f)}=={(27,27)})
    check(use('end',(54,54),(54,54),(27,27)))
    check(seen==set(data))


def labels(p):
    z=cen(p)
    q=(268-z)%3
    return (*vh(p),z,(3*z-268)**2,int(q==1),int(q==2))


def global_checks(data):
    count=0
    for key,(n,h,w) in data.items():
        if key[0] not in ('force','general'):continue
        vals=[]
        for p in P:
            if key[0]=='force' and p==T:continue
            v,g,z,s,q1,q2=labels(p)
            a=[1093*v-268*(2187-268)//2,1093*g-268*(2187-268**2)]
            if key[0]=='general':
                _,e,(b,c)=key
                x=1093*s-268*(2187-268)+268**2-e*2187
                a.extend((1093*z-364*268-729*e,1093*q1-b,1093*q2-c,x,4374*(0 if e else 134)-x))
                check(min(w[-2:])>=0)
            check(len(a)==len(w))
            vals.append(sum(i*j for i,j in zip(a,w)))
        check(len(vals)==n and max(vals)==h)
        count+=1
    print('Globalni preizkusi',count,'profilov',len(P),flush=True)


def matrices(first):
    # Tretja vrstica je urejena na vse načine. Za vsako celico je meja 45.
    ys=[q for y in profiles(102,45) for q in ([y,y[::-1]] if y[0]>y[1]>y[2] else [y])]
    zs=[q for z in profiles(64,45) for q in set(permutations(z))]
    masks=[]
    for j in range(3):
        m=[0]*103
        for k,z in enumerate(zs):m[z[j]]|=1<<k
        for k in range(1,len(m)):m[k]|=m[k-1]
        masks.append(m)
    for x in first:
        for y in ys:
            # Z[k] tvori premico z X[i] in Y[-i-k].
            ix=(1<<len(zs))-1
            for k in range(3):
                cap=102-max(x[i]+y[(-i-k)%3] for i in range(3))
                ix&=masks[k][cap]
            while ix:
                lo=ix&-ix
                ix^=lo
                yield x,y,zs[lo.bit_length()-1]


def mark(x,y,z):
    # Maska zahtevanih tipov drugih smeri z istim profilom T.
    # Bit 1 pomeni tip 1, bit 2 tip 2. Tip 0 je vedno dopusten pri dveh ničlah.
    mask=0
    H=C=J=F=B=0
    for r in range(3):
        a,b,c=y[r],y[(r+1)%3],y[(r+2)%3]
        i,j,k=z[-r],z[1-r],z[2-r]
        p=(x[0]+a+i,x[1]+b+j,x[2]+c+k)
        v,h,t,s,f,g=table[p]
        H+=h;C+=t;J+=s;F+=f;B+=g
        if 64 in p:
            ls=[d%3 for u,d in zip(p,(a-i,b-j,c-k)) if u==102]
            check(len(ls)==2)
            if set(ls)=={0}:continue
            if 0 in ls:mask|=2
            elif sum(ls)==3:mask|=4
            else:mask|=8
    return mask,H,C,J,F,B


table={q:labels(p) for p in P for q in permutations(p)}
fixed=labels(T)


def plan():
    groups=defaultdict(list)
    for key,(_,_,w) in read().items():
        name=key[0]
        if name in ('force','general'):continue
        i=key[1] if name in ('rank','moment','pair','small') else 1 if name=='extra' else 2
        # Za vsak blok določimo obliko stolpcev in preverimo predznake.
        eq={'rank':12,'moment':10+int(i!=0),'pair':10+int(i!=0),
            'small':12+int(i!=0),'extra':12,'full':14,'part':16,'end':20}[name]
        ll=20 if name in ('rank','moment','pair','small') else 26 if name=='extra' else 31
        check(len(w)==eq+ll and min(w[eq:])>=0,(key,len(w),eq,ll))
        # Odštevanje ciljev kvadratnih form je konstanta v celotni veji.
        if name in ('moment','pair','small'):
            pairs=[key[2]]
            if name=='small':pairs.append(key[-2:])
            avail=0 if name=='moment' else sum(1<<j for j in key[3])
            block=(name,avail)
            start=eq-2*len(pairs)
        elif name in ('full','part'):
            pairs=[key[-2:]]
            block=(name,key[1])
            start=eq-2
        else:
            pairs=[]
            block=(name,0)
            start=eq
        shift=-sum(v*u for v,u in zip(w[start:eq],sum(pairs,())))
        items=[(j,k) for j,k in enumerate(w) if k]
        # Čista celoštevilska linearna oblika s stalnimi koeficienti.
        def linear(a,items=items,shift=shift):
            return shift+sum(k*a[j] for j,k in items)
        groups[i,block].append((key,linear))
    return groups


def run(first):
    groups=plan()
    out={k:[0,None] for group in groups.values() for k,_ in group}
    def apply(i,tag,a):
        for key,f in groups[i,tag]:
            val=f(a)
            row=out[key]
            row[0]+=1
            if row[1] is None or val>row[1]:row[1]=val
    for x,y,z in matrices(first):
        mask,H,C,J,F,B=mark(x,y,z)
        A=(x[1]-x[2])%3
        D=(y[1]-y[2])%3
        R=(z[1]-z[2])%3
        rows=(x,y,z)
        core=[]
        for r,n in zip(rows,T):
            v,h=vh(r)
            core.extend((728*v-n*(729-n),364*h-n*(729-n*n)))
        core.extend((364*H+fixed[1]-268*(2187-268**2),364*C+fixed[2]-364*268))
        L=[]
        for j,k in product(range(3),repeat=2):
            u=364*z[(j*A+k*D+R)%3]-121*64
            L.extend((u,243-u))
        s=364*J+fixed[3]-268*(2187-268)+268**2
        L.extend((s,4374*134-s))
        apply(4,('rank',0),core+[364*bool(u%3)-243 for u in (D,A,A+D,A+2*D)]+L)
        raw=[364*F+fixed[4],364*B+fixed[5]]
        for i in ((0,1,2,3) if A==D==0 else (1,) if not D else (2,) if A+D==3 else (3,) if A==D else ()):
            head=core+([364*bool(A)-243] if i else [])
            tail=head+raw
            apply(i,('moment',0),tail+L)
            if mask&8 or i==3:continue
            choices=((1,7) if i==0 else (2,7) if i==1 else ())
            for b in choices:
                if not (mask & ~b):
                    apply(i,('pair',b),tail+L)
                    u=(-rows[i][0])%3
                    apply(i,('small',b),tail+[364*(u==1),364*(u==2)]+L)
            if i==0 or (i==1 and ((-y[0])%3==1 or (mask & ~6))) or (i==2 and (mask & ~4)):continue
            # Omejitev na anihilator vsote točk prve vrstice.
            tangent=not A
            ext=L.copy()
            for r,n in zip(rows,T):
                f=728*vh(r)[0]*tangent-243*n+n*n
                ext.extend((f,486*(n//2)-f))
            eq=head+[raw[0]-486,raw[1]-243]
            if i==1:
                apply(1,('extra',0),eq+[364*((-y[0])%3==2)-243]+ext)
                continue
            for r,n in zip(rows,T):
                ext.append(364*vh(r)[1]*tangent+n**3-243*n)
            c=z[R]
            sc=364*(3*c-64)**2+64**2-64*(729-64)
            ext.extend((sc,32*1458-sc))
            eq.append(364*c-121*64)
            V=[]
            for q in ((-x[0])%3,(-y[0])%3,(64-c)%3):
                V.append([364*(q==1),364*(q==2)])
            apply(2,('full',2),eq+V[2]+ext)
            eq.extend(v-81 for v in V[2])
            for j in (0,2):
                apply(2,('part',j),eq+[v*tangent for v in V[j]]+ext)
            for vec,target in zip(V,(54,54,27)):
                eq.extend(v*tangent-target for v in vec)
            apply(2,('end',0),eq+ext)
    return out


def verify(workers=1):
    data=read()
    order(data)
    global_checks(data)
    X=profiles(102,45)
    check(workers>=1)
    chunks=[X[j::workers] for j in range(workers)]
    with ProcessPoolExecutor(max_workers=workers) as pool:
        out=list(pool.map(run,chunks))
    count=total=0
    for k,(n,h,w) in data.items():
        if k[0] in ('force','general'):continue
        a=sum(r[k][0] for r in out)
        b=max(r[k][1] for r in out if r[k][0])
        check((a,b)==(n,h),(k,a,b,n,h))
        count+=1
        total+=a
    print('Lokalnih cen',count,'matrik v osnovni veji',data['rank',4][0],'preizkusov',total)
    print('Vseh cen',len(data),'najvišja leva stran',max(h for n,h,w in data.values()))
    print('Pri največ 102 točkah na vsakem rezu v F3^7 je velikost največ',sum(T)-1)
    print('Zato v morebitni kapi z',sum(T),'točkami obstaja rez z vsaj',max(T)+1,'točkami.')
    return max(T)+1


if __name__=='__main__':verify(int(sys.argv[1]) if len(sys.argv)>1 else 1)
