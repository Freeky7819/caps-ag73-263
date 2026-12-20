"""Zaključek za 264 ob vhodih v MEJA264.md. U iz MAJHNI, T po Sencah."""
import json
import sys
from itertools import product
from pathlib import Path
from math import comb

HOME=Path(__file__).resolve().parent
sys.path.insert(0,str(HOME))
from meja import check,vh
import majhni
from mnozica import K,v
import vrh265
from nujni102 import oznake103
R=range(3)

# Od tod do verify_t so štiri funkcije Senc, PR 267, a0ab52e2, brezt.py.
# Izvor in razlaga v MEJA264.md. Cene T so v meja264.json.
def forme():
    for d in (5,6):
        m = 3**(d-1)
        for k in product(R,repeat=d):
            c = [1,0,0]
            for a in k:
                c = [c[i]+2*c[(i-a)%3] for i in R]
            p,q = c[2]//2,c[1]//2
            check(2*p+q<=2*m)
            check(p<=2*m//3 or (p==m and k.count(2)==1 and k.count(0)==d-1))

def props(x):
    a = (x[1]-x[2])%3
    return a,364*(a==0 and x[0]%3==1),364*(a==0 and x[0]%3==2)

def base(x,y,z,a,b):
    e,l = [],[1-364*(max(x)>=41),1-364*(max(y)>=41)]
    for r,n in zip((x,y,z),(102,102,61)):
        v,h = vh(r)
        e.extend((364*v-n*(729-n)//2,364*h-n*(729-n*n)))
    cross = [sum(x[i]*y[(-g-i)%3] for i in R) for g in R]
    e.append(364*sum(cross[i]*z[i] for i in R)-121*102*102*61)
    obs = []
    for g,s in enumerate(z):
        h = 364*s-121*61
        r = 1092*comb(s,2)-120*comb(61,2)-60*h
        j = 364*cross[g]-121*102**2
        obs.append((h,243-h,r,30*(243-h)-r,j,102*(243-h)-j))
    for i in R:
        for j in R:
            l.extend(obs[(z[1]-z[2]+i*a+j*b)%3])
    return e,l

def vetve(x,y,z,weak):
    a,p,q = props(x)
    b,u,w = props(y)
    e,l = base(x,y,z,a,b)
    B = 364*(a==0)*vh(x)[0]-7191
    D = 364*(b==0)*vh(y)[0]-7191
    f = e+[364*(a==0)-121,364*(b==0)-121]
    for name,test,extra in (
        ('i',True,[364*(a==b==0)-40,364*(a==b!=0)-81]),
        ('e',a==b,[]),('n',(a+b)%3==0,[])):
        if test:
            g = l+[243*51-B,243*51-D]
            if q==w==0:
                yield name+'a',f+extra,g+[162-p-u]
            yield name+'b',f+extra,g+[135-p-u,324-2*(p+u)-q-w]
    if not weak or a!=0:
        return
    G = 364*(p==0)*vh(x)[0]-7191
    H = 364*(u==0)*vh(y)[0]-7191
    if b==0:
        if q==w==0:
            yield 'za',e+[p-243,u-243],l+[H,243*51-H,G,243*51-G]
        yield 'zb',e,l+[405-p-u,972-2*(p+u)-q-w]
    for k,j in product('ad',repeat=2):
        if (k=='a' and q) or (j=='a' and w):
            continue
        ee,ll = e.copy(),l.copy()
        if k=='a':
            ee.append(p-243)
            ll.extend([G,243*51-G])
        else:
            ll.extend([162-p,486-2*p-q])
        if j=='a':
            ee.append(u-81)
        else:
            ll.extend([54-u,162-2*u-w])
        ee.append(364*(b==0)-121)
        ll.extend([D,243*51-D])
        if k==j=='a':
            for i,h in [(0,0),(81,54),(81,81)]:
                yield f'o{i}_{h}',ee+[(b==0)*p-i,(p>0)*u-h],ll
        else:
            yield 'o'+k+j,ee,ll

def verify_t():
    # Drugo naštevanje prek lokalnega meja.grids. Zamenjanih vrstic tu
    # ne združujemo. Tudi pri prečnih 102 in 103 uporabimo naš rule102.
    forme()
    data=json.loads(Path(__file__).with_suffix('.json').read_text('ascii'))
    keys='ia ib ea eb na nb za zb oad oda odd o0_0 o81_54 o81_81'.split()
    check(set(data)==set(keys))
    check(all(v.m.fits6(p,'one',False) for p in oznake103()))
    T=K[0]
    P=v.m.profiles(265,112)
    C=v.m.critical(265,112,7,P)
    bad={q for q in C if q[0]>=103}|{q for q in P if q[0]>103}
    counts=dict.fromkeys(keys,0)
    maxima={}
    sparse={}
    def ext(t,mode,rows):
        rows[0]=[x for x in v.D if x[1]<=40]
        rows[1]=rows[0].copy()
        def bonus(X):
            x,y,z=X
            # Vsaka T ima po prvih šestih vejah vsaj eno ničelno vsoto.
            weak=True
            for j in R:
                a=x[0]+y[j]+z[-j]
                b=x[1]+y[(1+j)%3]+z[(1-j)%3]
                c=265-a-b
                if max(a,b,c)!=102 or min(a,b,c)>64:continue
                both=True
                for i,n in enumerate((a,b,c)):
                    if n!=102:continue
                    p=x[i],y[(i+j)%3],z[(i-j)%3]
                    if not vrh265.allowed(*p):return None
                    if props(p)[0]==0:both=False
                if min(a,b,c)==61 and both:weak=False
            best=None
            for name,e,l in vetve(x,y,z,weak):
                if name not in sparse:
                    w=data[name]
                    check(len(w)==len(e)+len(l) and all(type(i)==int for i in w))
                    check(min(w[len(e):])>=0)
                    sparse[name]=[(i,z) for i,z in enumerate(w) if z]
                vec=e+l
                val=sum(q*vec[i] for i,q in sparse[name])
                check(val<0,(name,val,X))
                maxima[name]=max(maxima.get(name,val),val)
                counts[name]+=1
                best=val if best is None else max(best,val)
            check(best is not None)
            return best
        return rows,bonus,0,0
    n,mx=v.m.grids(T,('any',)*3,6,'base',[0]*7,bad,{},rule=v.rule102,
                   extension=ext,prune_empty=True)
    for name in keys:
        check(counts[name]>0)
        print(name,counts[name],maxima[name])
    check(n>0 and mx==max(maxima.values())<0)
    print('T po Sencah, mrež',n,'ovrednotenj',sum(counts.values()),'maksimum',mx)
    return sum(T)

def verify():
    majhni.verify()
    size=verify_t()
    check(size==sum(majhni.U)==265)
    print('Ob vhodih v MEJA264.md je a(7) <=',size-1)

if __name__=='__main__':verify()
