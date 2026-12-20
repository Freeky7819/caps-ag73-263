"""Točke, določene s središčem X in vsotami X,Y,Z. Utemeljitev v SIDRO.md."""
from pathlib import Path
from functools import lru_cache
from concurrent.futures import ProcessPoolExecutor
from itertools import product, permutations
import sys
import json
sys.path.insert(0,str(Path(__file__).resolve().parent))
import prva264
from prva264 import check,ista,v,vrh265

R=range(3)

def dot(w,y):return sum(u*c for u,c in zip(w,y,strict=True))

def marks(t,weights):
    a,b,c=t
    # Cena ene točke je linearna v pripadnosti, številu sekant in mešanih parih.
    terms=[]
    i=0
    if weights:
        for g,l,f in product(R,repeat=3):
            q=(b*l-c*f)%3
            w=weights[i:i+6]
            i+=6
            tail=[]
            if q==0:
                tail=weights[i:i+7]
                i+=7
            if any(w) or any(tail):terms.append((g,l,f,(1-a*g-b*l-c*f)%3,q,w,tail))
    check(i==len(weights) and all(type(z)==int and z>=0 for z in weights))
    @lru_cache(None)
    def coeff(sp,h,r,s,d):
        A=[[0]*3 for _ in R]
        B=[[0]*3 for _ in R]
        C=[[0]*3 for _ in R]
        const=0
        for g,l,f,w0,q,w,tail in terms:
            k=(g*r+l*s+f*d+w0*h)%3
            n=t[q]
            m=min(t[(q+1)%3],t[(q+2)%3])
            # H, 243-H, T, floor(n/2)*(243-H)-T, J, m*(243-H)-J.
            A[q][k]+=w[0]-w[1]-(n//2)*w[3]-m*w[5]
            B[q][k]+=w[2]-w[3]
            C[q][k]+=w[4]-w[5]
            const+=243*(w[1]+(n//2)*w[3]+m*w[5])
            if q==0:
                z=364*(k==h)-121
                u=27*(20-364*sp*(k==h))+4*z
                full=2430+46*z-10*u
                const+=dot(tail,[z,243-z,u,243-u-z,full,243*(112-a)-full,(112-a)*(243-u)-full])
                A[0][k]-=tail[2]
                B[0][k]+=-tail[4]+tail[5]+tail[6]
        for j in R:
            const-=121*t[(j+1)%3]*t[(j+2)%3]*sum(C[j])
        # Za J se izdelajo koeficienti pri zaporednih parih vrstic x,y in y,z in z,x.
        @lru_cache(None)
        def row(j,x):
            n=t[j]
            price=0
            for k,p in enumerate(x):
                H=364*p-121*n
                T=1092*(p*(p-1)//2)-120*(n*(n-1)//2)-(n-1)*H
                price+=A[j][k]*H+B[j][k]*T
            u=C[(j+2)%3]
            p,q,r=[364*sum(x[i]*u[(-i-l)%3] for i in R) for l in R]
            return price+r*t[(j+1)%3],p-r,q-r
        return const,row
    def add(x,y,z,sp,h,r,s,d):
        if not terms:return 0
        const,row=coeff(sp,h,r,s,d)
        A,a0,a1=row(0,x)
        B,b0,b1=row(1,y)
        C,c0,c1=row(2,z)
        return const+A+B+C+a0*y[0]+a1*y[1]+b0*z[0]+b1*z[1]+c0*x[0]+c1*x[1]
    return add

@lru_cache(None)
def oneY(n):
    check(99<=n<=102)
    if n==102:return v.one()
    return {v.m.sort(tuple(q[j]-int(j==i) for j in R)) for q in oneY(n+1) for i in R}

def parts(t):
    a,b,c=t
    for j in ('D','B','M'):
        if j=='B' and b==98:continue
        d=224-a-b+int(j=='B')
        if j!='D' and (d<=16 or d<=21 and v.gaps()[d]<c):continue
        yield j

def rank(j):
    if j is None:return (),()
    check(j in (-1,0,1,2,3,4))
    if j==4:return (),(0,1,2,3)
    if j==-1:return (0,1),()
    return (j,),(int(j==0),)

def matrix(t,mode,j,w):
    a,b,c=t
    check(101<=a<=104 and 98<=b<=102 and mode in ('D','B','M','all'))
    delta=int(mode=='B')
    special=mode in ('M','B') and b>=99+2*delta
    zero,nz=rank(j)
    if j is not None:check(b%3 or c%3)
    rk=int(j==4)
    ng=int(mode=='D' and b>=99)+int(mode=='D' and b==102)
    ne=15+2*special+rk+len(nz)
    check(len(w)==ne+8+ng+2*special+2*len(nz)+2*rk and all(type(x)==int for x in w))
    check(min(w[ne:])>=0)
    core=w[:15]+w[ne:ne+8]
    eq=w[15:ne]
    non=w[ne+8:]
    @lru_cache(None)
    def support(y):
        r,s,u=v.m.sort(y)
        if mode=='M' and not v.m.fits6(y,'hill',False):return None
        if mode=='B' and (r,s,u) not in oneY(b):return None
        if mode=='D':
            if s>41 or b==102 and (r>42 or s>40) or b==101 and r>=43 and s>39:return None
        sy=special and u<=22+delta
        p=0
        if special:p=dot(eq[:2],[364*sy-56,364*sy*(22-u)-11*(112-b+delta)+20*delta])
        if mode=='D' and b==102:p+=non[0]*(1-364*(r>=41))
        if ng:p+=non[ng-1]*(1-364*(r>=42))
        return p,sy
    @lru_cache(None)
    def point(sp,h,r,s,d):
        if j is None:return 0
        g=(r-a*h)%3
        f=(c*s+b*d-2*b*c*h)%3
        proj=(g,f,(g+f)%3,(g-f)%3)
        if any(proj[i] for i in zero):return None
        e=[]
        l=[]
        both=(g==f==0)
        if rk:e.append(364*both-40)
        for i in nz:
            u=proj[i]==0
            e.append(364*u-121)
            l.extend((364*sp*u-11,20-364*sp*u))
        if rk:l.extend((364*sp*both-1,8-364*sp*both))
        return dot(eq[2*special:],e)+dot(non[ng+2*special:],l)
    @lru_cache(None)
    def axis(q,y,flag):
        if not special:return 0
        n=t[q]
        return non[ng+int(q==2)]*(2*n*n+54*n-364*flag*v.m.vh(y)[0])
    return core,support,point,axis

@lru_cache(None)
def ray(a,b,c):
    x,y,z=v.m.sort((a,b,c))
    n=x+y+z
    sure=n>=104 or n>=98 and y>=42
    near=sure or n==103 or n==102 and (x>=43 or y>=41) or n==101 and x>=43 and y>=40
    if not near:return 3
    return (0 if sure else 1) if z<=23 and a>23 else (4 if sure else 5) if z>23 else 3

def axes(X,h,sp):
    x,y,z=X
    for i,a in enumerate(x):
        if sp:
            if a<=33:continue
            for j,b in enumerate(y):
                e=ray(a,b,z[(-i-j)%3])
                if e>=4 and a>33+e-4:return False
        else:
            bound=25 if i==h else 33
            if a<=bound:continue
            for j,b in enumerate(y):
                e=ray(a,b,z[(-i-j)%3])
                if e<3 and a>bound+e:return False
    return True

def task(args,addition=None):
    record,bad=args
    t,mode,j,test,wit=record
    t=tuple(t)
    check(tuple(wit[0])==t and test in (False,True))
    _,n0,n1,ww,wx,wz=wit
    a,b,c=t
    core,support,point,axis=matrix(t,mode,j,ww)
    add=marks(t,wx)
    adjustment=vrh265.restore(a,wz) if wz else lambda x,i:0
    l,r,u,v0,ey,ez,pair0,pair1=core[15:]
    d=112-a
    offset=-121*b*c*l+(121*b*c+243*c)*r-(56*b*c-243*d*c)*u+56*b*c*v0
    offset+=ey*(2*b*b+54*b)+ez*(2*c*c+54*c)
    hits=[0,0]
    def extension(t,mode0,rows):
        byrow={}
        for x in rows[0]:
            sp=min(x)<=22
            mult=364*((l-r)+(27*sp-4)*(u-v0))
            opts=[(i,w+adjustment(x,i)) for i,w in v.choices(x,d,'core',{},core[9:15],[pair0,pair1])]
            check(opts)
            byrow[x]=sp,mult,opts,(x[1]-x[2])%3
        Y={h:(support(h),(h[1]-h[2])%3,-364*ey*v.m.vh(h)[0]) for y in rows[1] for h in permutations(y)}
        Z={h:((h[1]-h[2])%3,-364*ez*v.m.vh(h)[0]) for z in rows[2] for h in permutations(z)}
        def bonus(X):
            x,y,z=X
            sp,q,opts,r=byrow[x]
            hits[0]+=len(opts)
            sy,s,cy=Y[y]
            if sy is None or sp and not ista.echo(X,0):return None
            g,extra=sy
            if addition is not None:
                value=addition(X)
                if value is None:return None
                g+=value
            d,cz=Z[z]
            g+=axis(0,x,extra)+axis(2,z,extra)
            if sp:g+=cy+cz
            best=None
            for h,val in opts:
                if test and not axes(X,h,sp):continue
                k=point(sp,h,r,s,d)
                if k is None:continue
                hits[1]+=1
                val+=k+q*(y[0]*z[-h]+y[1]*z[(-h-1)%3]+y[2]*z[(-h-2)%3])
                val+=add(x,y,z,sp,h,r,s,d)
                if best is None or val>best:best=val
            return None if best is None else best+g
        return rows,bonus,0,offset
    n,h=v.m.grids(t,('hill','any','any'),6,'base',core[:9],bad,{},rule=v.rule102,
                  extension=extension,prune_empty=True)
    check(all(type(q)==int and q>0 for q in (n0,n1)) and hits==[n0,n1] and n>0 and h<0,(t,mode,j,hits,n0,n1,h))
    return n,n1,h

def expand(p):
    if p[0]==103 and p[1]<102:
        yield 'all',None
        return
    for y in parts(p):
        if p in ((104,99,61),(104,98,62)) and y=='D':
            for j in (4,0,1,2,3,-1):
                if p[1]==98 and j in (4,2):continue
                yield y,j
        else:yield y,None

def execute(todo,workers):
    out=[]
    with ProcessPoolExecutor(workers,initializer=v.m.regime,initargs=(False,True)) as pool:
        for (row,_),r in zip(todo,pool.map(task,todo),strict=True):
            print(tuple(row[0]),*row[1:4],*r,flush=True)
            out.append(r)
    print('Vej',len(out),'mrež',sum(t[0] for t in out),'dvigov',sum(t[1] for t in out),
          'maksimum',max(t[2] for t in out),flush=True)

def verify(workers):
    data=json.loads(Path(__file__).with_suffix('.json').read_text('ascii'))
    bad,C=v.init(264)
    bad.update(q for q in C if q[1]==103)
    todo=[]
    for p in prva264.other():
        check(p in C and p[1]<103)
        for y,j in expand(p):
            row=data.pop(0)
            check(tuple(row[0])==p and row[1:4]==[y,j,False])
            todo.append((row,bad|{q for q in C if q>p}))
    check(not data)
    execute(todo,workers)
    print('Če je v prvi kritični pri 264 največji sloj vsaj 103, ostane samo (104,98,62) z dvema vrstama jedra. Pri prvi s 102 je vsaka 102 oddaljena.')

if __name__=='__main__':verify(int(sys.argv[1]) if len(sys.argv)>1 else 1)
