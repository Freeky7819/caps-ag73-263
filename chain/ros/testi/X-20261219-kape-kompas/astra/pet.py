"""Resolucijski dokaz o petnajstih enojnih smereh. Glej POVEZAVE.md."""
from itertools import combinations as C,count
from pathlib import Path
import lzma


def model(n,d,k=5):
    U=range(n)
    t=count(1)
    E={p:next(t) for p in C(U,2)}
    T={p:next(t) for p in C(U,3)}
    P={p:next(t) for p in E}
    def e(i,j):return E[tuple(sorted((i,j)))]
    # Največja vrstica in ureditev pod zamenjavo vsakega para.
    for i in range(1,n):yield [e(0,i) if i<=d else -e(0,i)]
    for i,j in E:
        a=[]
        for l in U:
            if l==i or l==j:continue
            u,v=e(i,l),e(j,l)
            yield [-u,-v,P[i,j]]
            yield a+[u,-v]
            m=next(t)
            yield a+[u,m]
            yield a+[-v,m]
            a=[-m]
        ts=[T[tuple(sorted((i,j,l)))] for l in U if l!=i and l!=j]
        for x,y in C(ts,2):yield [-x,-y]
    for i in U:
        for B in C([e(i,j) for j in U if j!=i],d+1):yield [-v for v in B]
    for p,r in T.items():
        edges=[e(*b) for b in C(p,2)]
        yield [-x for x in edges]
        for x in edges:yield [-r,-x]
        for u,v in C([P[b] for b in C(p,2)],2):
            yield [-r,-u,-v]
    for B in C(U,k):yield [E[p] for p in C(B,2)]+[T[p] for p in C(B,3)]


def check(b):
    if not b:raise ValueError("Neveljaven resolucijski certifikat")


def numbers(data):
    x=shift=0
    for v in data:
        x|=(v&127)<<shift
        if v<128:
            yield x
            x=shift=0
        else:
            shift+=7
            check(shift<=28)
    check(shift==0)


def proof(d):
    # Datoteke so zaporedni odseki istega toka, razrezani pred stiskanjem.
    root=Path(__file__).parent
    blocks=sorted(root.glob('sled%d[0-9].xz'%d))
    check(blocks)
    return b''.join(lzma.decompress(p.read_bytes()) for p in blocks)


def clauses(data):
    it=numbers(data)
    for life in it:
        c=[]
        l=0
        while (v:=next(it)):
            l+=v
            check(2<=l<=4061)
            c.append(l)
        yield life,c


def plain(d,data,limit=None):
    # Neposredna enotska propagacija. Indeks 2*x je x, 2*x+1 je negacija.
    watch=[[] for _ in range(4062)]
    units=[]
    def add(c,expires):
        if len(c)==1:units.append(c[0]^1)
        elif c:
            pair=(c,expires)
            watch[c[0]].append(pair)
            watch[c[1]].append(pair)

    def conflict(goal,step):
        # q vsebuje literale, ki jih moramo postaviti na neresnično.
        q=units+goal
        a=[0]*4062
        for l in q:
            if a[l]==1:return True
            a[l]=-1
            a[l^1]=1
        for l in q:
            w=watch[l]
            i=0
            while i<len(w):
                pair=w[i]
                c,expires=pair
                if expires<step:
                    w[i]=w[-1]
                    w.pop()
                    continue
                u=c[0]
                if a[u]==1:i+=1;continue
                if u==l:
                    u=c[1]
                    if a[u]==1:i+=1;continue
                    c[0],c[1]=u,l
                for j in range(2,len(c)):
                    v=c[j]
                    if a[v]!=-1:
                        c[j],c[1]=l,v
                        watch[v].append(pair)
                        w[i]=w[-1]
                        w.pop()
                        break
                else:
                    if a[u]==-1:return True
                    a[u]=1
                    a[u^1]=-1
                    q.append(u^1)
                    i+=1
        return False

    for clause in model(15,d):
        add([2*abs(j)+(j<0) for j in clause],1<<60)
    i=0
    empty=False
    for i,(life,c) in enumerate(clauses(data),1):
        check(not empty and conflict(c,i))
        empty=not c
        add(c,i+life)
        if limit and i>=limit:return None
    check(empty)
    return i


def guided(d,data,hints):
    # Hitrejša neobvezna kontrola. Namig pove le, katere že znane
    # klavzule naj razrešimo. Vsako resolucijo preizkusimo.
    db=[None]
    for c in model(15,d):
        a=b=0
        for x in c:
            if x>0:a|=1<<x
            else:b|=1<<(-x)
        check(not a&b)
        db.append((a,b))
    expires=[1<<60]*len(db)
    it=numbers(hints)
    count=0
    empty=False
    for step,(life,c) in enumerate(clauses(data),1):
        check(not empty)
        n=next(it)
        check(1<=n<=10000)
        end=len(db)
        count+=n-1
        a=b=0
        for k in range(n):
            v=next(it)
            i=end-(v>>1) if v&1 else v>>1
            if not 0<i<end:raise ValueError('neveljaven sklic')
            if expires[i]<end:raise ValueError("potekel namig")
            x,y=db[i]
            if k==0:a,b=x,y;continue
            a|=x
            b|=y
            both=a&b
            if both.bit_count()!=1:raise ValueError('neveljavna resolucija')
            a^=both
            b^=both
        pos=neg=0
        for x in c:
            if x&1:neg|=1<<(x>>1)
            else:pos|=1<<(x>>1)
        check(not (a&~pos or b&~neg or pos&neg))
        db.append((pos,neg))
        expires.append(end+life if len(c)>1 else 1<<60)
        empty=not c
    check(empty and next(it,None) is None)
    print('Resolucij',count,flush=True)
    return step


def verify(accelerator=None):
    total=0
    for d in range(5):
        data=proof(d)
        if accelerator is None:
            rows=plain(d,data)
        else:
            rows=guided(d,data,accelerator(d,data))
        print('Največja stopnja',d,'preverjenih členov',rows,flush=True)
        total+=rows
    print('Skupaj',total,'členov. Na 15 ogliščih je mogoče izbrati vsaj 5 smeri.')
    # Projektivni izrek o 49-kapah in lemi iz PRESEK.md ter FAZA.md.
    target=49
    r=target-5
    n=2*r+15
    check(n==103 and 2*r+5>=84 and n-57>=r)
    check(4*(r+n-57)>3*112)
    print('Pri',n,'točkah je v vsakem središču sekant do',r-1,'ali vsaj',n-57)
    for m in (n,n+1):
        print('Oddaljena kapa',m,'največ sekant',r-1,'fazna vsota vsaj',243*(m-2*(r-1)))
        u=m-2*(r-1)
        check(2*(r-1)+5>=84 and r-1+5==target-1)
        print('Pri',r-1,'sekantah je enojnih',u,'in popolnih projektivnih 48-kap vsaj',u-15+1)
    print('Obstoj oddaljene 103-kape ostaja odprt.')
    return r-1


if __name__=='__main__':verify()
