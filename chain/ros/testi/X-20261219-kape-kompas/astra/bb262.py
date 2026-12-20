"""Pri N=262 izločitev dveh bližnjih rezov v profilih s 100."""
from pathlib import Path
import sys
import json
from itertools import permutations
ROOT=Path(__file__).resolve().parent
sys.path.insert(0,str(ROOT))
from vrh263 import v,check,R,m,sieve
from izjema263 import profiles,extra

T=((100,99,63),(100,100,62))
EX=(108,96,58)


def prices(t,k,l,w):
    a,b,c=t
    ne=(15 if k=='M' else 9)+2*(l=='M')
    more=0 if l=='M' else (1 if b==99 else 2)
    check(all(type(q)==int for q in w) and all(q>=0 for q in w[ne+more+8*(k=='B'):]))
    lift=[]
    j=ne+more
    if k=='B':
        lift=w[j:j+10]
        w=w[:j]+w[j+10:]
    extra_y=w[ne:j]
    w=w[:ne]+w[j:]
    if l=='B0' and b==99:
        extra_y+=w[-2:]
        w=w[:-2]
    def addedY(y):
        if not extra_y:return 0
        u=min(y)
        terms=[364*max(0,22-u)-11*(113-b)+20,364*(u<=22)-56]
        if b==99:terms.append(56-364*(u<22))
        return v.dot(extra_y,terms)
    cost,coefs,flag=v.params(t,k,l,w,[])
    check(flag==(l=='M'))
    return cost,coefs,flag,lift,addedY


def branch(row):
    t,k,l,count,lifts,w=row
    t=tuple(t)
    a,b,c=t
    cost,coefs,flag,lift,addedY=prices(t,k,l,w)
    X,Y,Z=v.full_rows(t,k if k=='M' else 'A',l)
    if k=='B':X=profiles(a)
    else:X={x:[None] for x in X}
    bad=v.banned(t)-{EX}
    U=[[False]*113 for _ in range(113)]
    for p in m.profiles(262,112):
        if p in bad:continue
        for i,j,_ in permutations(p):U[i][j]=True
    choose=sieve(Z,int(k=='B'),True)
    num=cnt=0
    peak=None
    for sp in (0,1):
        ys=[(y,int(flag and min(y)<=22)) for y in Y]
        ys=[(y,sy,cost(1,y,sp,sy)+addedY(y)) for y,sy in ys]
        zs=[[(z,cost(2,z,sp,sy)) for z in Z] for sy in range(2)]
        for x,hs in X.items():
            if (x[0]<=23)!=sp:continue
            r,s,u=x
            add=max(v.dot(lift,extra(a,x,h)) for h in hs) if lift else 0
            cx=[cost(0,x,sp,sy)+add for sy in range(2)]
            d0,d1,d2=coefs(x,sp)
            for y,sy,py in ys:
                alive=choose(x,y,sp)
                if not alive:continue
                vv=zs[sy]
                p,q,h=y
                c0,c1,c2=d0*p+d1*h+d2*q,d0*h+d1*q+d2*p,d0*q+d1*p+d2*h
                base=cx[sy]+py
                rp,sq,rq,sh,rh,sp0=r+p,s+q,r+q,s+h,r+h,s+p
                while alive:
                    bit=alive&-alive
                    alive-=bit
                    z,pz=vv[bit.bit_length()-1]
                    l0,g,f=z
                    if not (U[rp+l0][sq+g] and U[rq+f][sh+l0] and U[rh+g][sp0+f]):continue
                    val=base+pz+c0*l0+c1*g+c2*f
                    num+=1
                    cnt+=len(hs)
                    if val>=0:raise ValueError((t,k,l,x,hs,y,z,val))
                    if peak is None or val>peak:peak=val
    check(num==count and cnt==lifts and num>0,(num,count,cnt,lifts))
    print(t,k,l,'mrež',num,'dvigov',cnt,'maksimum',peak,flush=True)
    return num,cnt,peak


def verify():
    data=json.loads((ROOT/'bb262.json').read_text('ascii'))
    jobs={(t,k,l) for t in T for k in ('M','B') for l in ('M','B0')
          if not (t[0]==t[1] and k=='B' and l=='M')}
    check(len(data)==len(jobs) and {(tuple(t),k,l) for t,k,l,*_ in data}==jobs)
    out=[branch(row) for row in data]
    print('Mrež',sum(q[0] for q in out),'dvigov',sum(q[1] for q in out),'maksimum',max(q[2] for q in out))
    print('Pri obeh profilih je ob vhodih BB262 vsaj eden večjih rezov oddaljen.')


if __name__=='__main__':
    verify()
