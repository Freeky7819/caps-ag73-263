"""Pri vseh (101,101,62) sta obe 101 oddaljeni. Glej TRI264."""
from pathlib import Path
import sys
import json
from concurrent.futures import ProcessPoolExecutor
sys.path.insert(0,str(Path(__file__).resolve().parent))
import sidro
import prag101
from sidro import v,check,ista
from stiri264 import prior

T=(101,101,62)

def near(row,mode,bad):
    t,n0,n1,w,wx,f=row
    check(tuple(t)==T and wx==[] and mode in ('D','B','M'))
    n=2*int(mode!='D')
    # Podpora Y in pri B,M še energijski ceni za X,Z.
    ww=[0]*15+w[7:7+n]+[0]*8+w[31+n:]
    _,support,_,axis=sidro.matrix(T,mode,None,ww)
    core=w[:7]+w[7+n:25+n]+[0,0]+w[25+n:31+n]
    data=[t,'near','any','near',n0,core,f,'echo',n1,True]
    def guard(X):return support(X[1]) is not None and prior(X) is not None
    def add(X):
        price,sp=support(X[1])
        return price+axis(0,X[0],sp)+axis(2,X[2],sp)
    return v.calculate(data,bad,npoints=264,labels101=prag101.labels101,
                       echo=ista.echo,gridtest=guard,gridprice=add)

def job(args):
    k,mode,row,bad=args
    check(tuple(row[0])==T)
    if k=='B':return near(row,mode,bad)
    check(k=='M')
    return sidro.task(((T,mode,None,True,row),bad),prior)

def verify(workers):
    data=json.loads(Path(__file__).with_suffix('.json').read_text('ascii'))
    _,C=v.init(264)
    bad={t for t in C if t[0]>102}
    check(T in C and list(sidro.parts(T))==['D','B','M'])
    todo=[]
    for k in ('M','B'):
        for mode in sidro.parts(T):
            row=data.pop(0)
            todo.append((k,mode,row,bad))
    check(not data)
    out=[]
    with ProcessPoolExecutor(workers,initializer=v.m.regime,initargs=(False,True)) as pool:
        for (k,mode,_,_),r in zip(todo,pool.map(job,todo),strict=True):
            print(T,k,mode,*r,flush=True)
            out.append(r)
    print('Vej',len(out),'mrež',sum(t[0] for t in out),'dvigov',sum(t[-2] for t in out),'maksimum',max(t[-1] for t in out))
    print('Ob TRI264 sta v vsaki smeri (101,101,62) obe 101 oddaljeni.')

if __name__=='__main__':verify(int(sys.argv[1]) if len(sys.argv)>1 else 1)
