"""Pri vseh U je tudi 101 oddaljena. Najprej TRI264."""
from pathlib import Path
import sys
import json
sys.path.insert(0,str(Path(__file__).resolve().parent))
import sidro
import prag101
from sidro import v,check,ista,vrh265

def near(row,bad):
    t,n0,n1,w,wx,f=row
    check(tuple(t)==(101,102,61) and wx==[] and len(w)==33)
    check(all(type(q)==int and q>=0 for q in w[-2:]))
    core=w[:25]+[0,0]+w[25:-2]
    data=[t,'near','any','near',n0,core,f,'echo',n1,True]
    def support(X):
        return vrh265.allowed(*X[1])
    def count(X):
        r=max(X[1])
        return w[-2]*(1-364*(r>=42))+w[-1]*(1-364*(r>=41))
    return v.calculate(data,bad,npoints=264,labels101=prag101.labels101,
                       echo=ista.echo,gridtest=support,gridprice=count)

def verify():
    m,b=json.loads(Path(__file__).with_suffix('.json').read_text('ascii'))
    _,C=v.init(264)
    bad={t for t in C if t[0]>102}
    t=(101,102,61)
    check(v.m.sort(t) in C and tuple(m[0])==t)
    a=sidro.task(((t,'D',None,True,m),bad))
    print(t,'M',*a,flush=True)
    b=near(b,bad)
    print(t,'B',*b,flush=True)
    print('Mrež',a[0]+b[0],'dvigov',a[1]+b[2],'maksimum',max(a[-1],b[-1]))
    print('Ob TRI264 sta v vsaki smeri (102,101,61) oddaljena oba velika sloja.')

if __name__=='__main__':verify()
