"""En cenovni vektor za Carbonovo izključitev pri NC104."""
import sys
import json
from itertools import product
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
import meja
from meja import cen,check
from prag43 import matrices,geometry,dot,fixed
from dopolni import coefficients
from zid import support


def start():
    meja.regime(False)
    geometry()
    return set(support())-{(45,39,20),(45,38,21),(45,37,22),(44,40,20),(44,39,21)}


def options(allowed,t):
    check(t in allowed)
    terms=[u for u in product(range(3),repeat=3) if dot(u,t)==1]
    for X in matrices(t,allowed):
        x,y,z=X
        if max(y+z)>16:continue
        for r in range(3):
            lines=[(x[i],y[(i+r)%3],z[(i-r)%3]) for i in range(3)]
            if max(map(sum,lines))>=44 and any(sum(q)<44 and max(q)>16 for q in lines):break
        else:
            E,L=coefficients(t,'full',X,terms)
            E.append(121*cen(x)-40*t[0])
            _,I,_,_,U=fixed(t,X)
            L.extend(U)
            for i,h in enumerate(I):
                r6=U[6*i]+U[6*i+2]
                L.append(34*(81-h)-r6)
            yield E,L


if __name__=='__main__':
    W=json.loads(Path(__file__).with_suffix('.json').read_text('ascii'))
    vals=[]
    allowed=start()
    t=max(q for q in allowed if q[0]==44)
    check(t==(44,38,22))
    for E,L in options(allowed,t):
        check(len(W)==len(E)+len(L) and all(type(x)==int for x in W) and min(W[len(E):])>=0)
        vals.append(sum(x*w for x,w in zip(E+L,W)))
    check(max(vals)<0)
    allowed.remove(t)
    print('Matrik',len(vals),'maksimum',max(vals))
    print('Ob vhodih SEKANTE.md je drugi rez pri NC104 ob 44 največ',max(b for a,b,c in allowed if a==44))
