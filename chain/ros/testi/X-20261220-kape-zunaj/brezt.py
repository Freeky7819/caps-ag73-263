"""Izključitev T pri 265 točkah. Podrobnosti v BREZT.md."""
import json
import sys
from itertools import product
from pathlib import Path
from math import comb

HOME = Path(__file__).resolve().parent
sys.path.insert(0,str(HOME))
from krog import mreze, vh, check, R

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

def run():
    forme()
    data = json.loads((HOME/'rezultati'/'brezt.json').read_text('ascii'))
    keys = 'ia ib ea eb na nb za zb oad oda odd o0_0 o81_54 o81_81'.split()
    check(set(keys)==set(data))
    sparse = {}
    counts = dict.fromkeys(keys,0)
    maxima = {}
    for top,_,views in mreze():
        if top>103:
            continue
        weak = all(any(props(row)[0]==0 for row in view[:2]) for view in views[1:])
        x,y,z = views[0]
        for X,Y in [(x,y),(y,x)]:
            for name,e,l in vetve(X,Y,z,weak):
                if name not in sparse:
                    w = data[name][1]
                    check(len(w)==len(e)+len(l) and all(type(i)==int for i in w))
                    check(min(w[len(e):])>=0)
                    sparse[name] = [(i,v) for i,v in enumerate(w) if v]
                vec = e+l
                val = sum(v*vec[i] for i,v in sparse[name])
                check(val<0,(name,val,X,Y,z))
                maxima[name] = max(maxima.get(name,val),val)
                counts[name] += 1
    for name in keys:
        check(counts[name]==data[name][0]>0)
        print(name,counts[name],maxima[name])
    print(sum(counts.values()),max(maxima.values()))

if __name__=='__main__':
    run()
