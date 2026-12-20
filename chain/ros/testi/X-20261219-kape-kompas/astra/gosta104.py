"""Preštej kritične smeri ob prvi med njimi. Predpostavke v DVE.md."""
from pathlib import Path
import sys
import json
from itertools import product
sys.path.insert(0,str(Path(__file__).resolve().parent))
import meja as m
from dopolni import layouts,coefficients
from face import dot
from tipi41 import allhist,T

def cases():
    allowed={t for t in m.profiles(104,42) if t[1]<=41}
    critical=m.critical(104,42,6,allowed)
    m.check(len(critical)==4)
    print('Kritični profili',critical,flush=True)
    for t in critical:
        for mode in m.fullmode(t[0]):
            yield t,mode,allowed,set(critical)
        allowed.remove(t)

def rows(t,mode,allowed,C):
    cs=[u for u in product(range(3),repeat=3) if dot(u,t)==1]
    for X in layouts(t,mode,allowed):
        x,y,z=X
        E,B=coefficients(t,mode,X,cs)
        p=[m.sort(x[i]+y[(i+r)%3]+z[(i-r)%3] for i in range(3)) for r in range(3)]
        labels=[T.index(m.sort(v)) for n,v in zip(t,X) if n==41]
        yield E,B,labels,(sum(a in C for a in p),sum(a[0]>=41 for a in p))

def run():
    data=json.loads(Path(__file__).with_suffix('.json').read_text('ascii'))
    hist=allhist()
    answers=[]
    for t,mode,allowed,C in cases():
        p,s,D=data.pop(0)
        m.check(tuple(p)==t and mode==s and len(D)==2)
        for k,w,v in D:
            m.check(type(k)==int and all(type(u)==int for u in w) and w[-1]>0)
            m.check(len(v)==t.count(41))
            for z in v:
                m.check(len(z)==len(T) and all(type(u)==int for u in z))
                m.check(min(sum(i*j for i,j in zip(z,h)) for h in hist)>=0)
        hi=[None,None]
        count=0
        for e,b,labels,values in rows(t,mode,allowed,C):
            for i,(k,w,v) in enumerate(D):
                if not count:
                    m.check(len(w)==1+len(e)+len(b) and min(w[len(e):])>=0)
                val=sum(x*y for x,y in zip(w,e+b))+sum(z[j] for z,j in zip(v,labels))
                val+=w[-1]*(k-2-121*values[i])
                m.check(val<0,(t,mode,i,val))
                hi[i]=val if not count else max(hi[i],val)
            count+=1
        m.check(count>0)
        answers.append([k for k,w,v in D])
        print(t,mode,count,hi,answers[-1],flush=True)
    m.check(not data)
    print('Najmanj kritičnih smeri in smeri z vsaj 41',list(map(min,zip(*answers))))

if __name__=='__main__':run()
