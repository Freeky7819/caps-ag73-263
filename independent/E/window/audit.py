from collections import Counter
import itertools as it
import re
from math import comb
from pathlib import Path
def lines(f):return Path(f).read_text(encoding="utf-8-sig").splitlines()
def third(x,y):
    if not (x or y):return 0
    return (-(x%3+y%3))%3+3*third(x//3,y//3)
L=[[third(i,j) for j in range(243)] for i in range(243)]
def ext(v):
    assert len(set(v))==len(v)
    assert all(L[x][y] not in v for x,y in it.combinations(v,2))
    return set(range(243))-{L[x][y] for x in v for y in v}
for k in [40,42,43]:
    profiles=set()
    for r in range(21):
        for s in range(r+1):
            t=k-r-s
            if 0<=t<=s and r>t:
                y=[3*i-k for i in [r,s,t]]
                if (243-k)*sum(i**3 for i in y)+(k*k-243)*sum(i*i for i in y)<=0:profiles.add((r,s,t))
    print("k",k,"profiles",sorted(profiles))
    required={(r,s,t,j) for r,s,t in profiles if t>=2 for j in range(len(lines("f"+str(r))))}
    log=lines("out%d.log"%k)
    got={tuple(map(int,re.match(r"(\d+) (\d+) (\d+) id (\d+)",x).groups())) for x in log if " id " in x}
    assert got==required,(got-required,required-got)
    c=Counter()
    for v in lines("g%d"%k):
        a=list(map(int,v.split()))
        assert len(a)==k
        e=ext(a);c[len(e)]+=1
        if k>=42 and e:ext(a+sorted(e))
    print("runs",len(got),"extension counts",c,"last",log[-1])
for v in lines("extra40"):
    a=list(map(int,v.split()));assert len(a)==40;ext(a)
print("extra",len(lines("extra40")))
original=[l.split() for l in lines("grids")]
assert len(original)==64
total=Counter();elapsed=0
for log,lo,hi in [('opt',1,1),('cache',2,4),('switch',5,12),('mid',13,30),('last',31,59),('qq',60,64)]:
    rows=[line.split() for line in lines(log+'.log') if " raw " in line and lo<=int(line.split()[0])<=hi]
    assert [int(r[0]) for r in rows]==list(range(lo,hi+1))
    for r in rows:
        k=int(r[0]);typ,a,b,c,d=original[k-1]
        assert r[1]==typ and (r[2:6]==[a,b,c,d] or (typ=='PP' and r[2:6] in [[d,c,b,a],[b,a,d,c]]))
        assert int(r[r.index("accepted")+1])==0 and int(r[r.index("timeout")+1])==0
        total[typ]+=int(r[7]);elapsed+=float(r[r.index("sec")+1])
    print(log,lo,hi,'OK')
print(total,sum(total.values()),"grid seconds",elapsed)

