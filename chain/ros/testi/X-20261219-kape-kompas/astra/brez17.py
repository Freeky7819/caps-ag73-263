"""Alternativa pri oddaljeni 102 z neničelno vsoto. Glej BREZ17.md."""
import sys
import json
from pathlib import Path
from collections import Counter
sys.path.insert(0,str(Path(__file__).resolve().parent))
import skupaj102 as a
from skupaj102 import m,check,profiles,P,Q

def verify():
    a.base(json.loads(Path(__file__).with_name('stik40.json').read_text('ascii'))[0])
    table,rows=json.loads(Path(__file__).with_suffix('.json').read_text('ascii'))
    needed=set(map(tuple,table))
    check(len(needed)==len(table)>0)
    check(all(len(t)==5 and all(type(x)==int for x in t) and t[0] in range(3) and t[1]>=16 for t in needed))
    check(not any((0,17,15,j,16) in needed for j in (14,15)))
    known=profiles(5)
    check(max(h[1]+2*h[2] for h in known)==162)
    check([h for h,W in rows]==known)
    for h,W in rows:
        check(len(W)==len(dict(W)) and all(type(i)==type(w)==int and
            0<=i<224 and (i<19 or w>0) for i,w in W))
    n=out=0
    peak=[None]*len(known)
    used=set()
    for t,F,H,O,r in a.all_grids():
        n+=1
        skip=needed.intersection(a.labels(F,H,O))
        if skip:
            used.update(skip)
            continue
        out+=1
        X=a.total(P,F,H,O,r)
        Y=a.total(Q,F,H,O,r)
        p,q=H.count(P),H.count(Q)
        hist=Counter(-u[0]%3 for u in H if (u[0]-u[1])%3==0)
        s=sum(hist.values())
        check(s in (1,4) and (not q or s==1))
        C=X[:7]+[2*p*(121*int(s==4)-40)]+Y[:7]+[0]*4+X[7:]+Y[7:]
        check(len(C)==224)
        for i,(h,W) in enumerate(rows):
            C[15:19]=[k*(121*hist[j]-h[j]) for k in (p,q) for j in (0,1)]
            score=sum(w*C[j] for j,w in W)
            check(score<0,(h,F,score))
            if peak[i] is None or score>peak[i]:peak[i]=score
    check(n>out>0 and used==needed)
    for h,b in zip(known,peak,strict=True):print(h,'maksimum',b)
    print('Mrež',n,'izven izbora',out,'izračunov',out*len(rows),'največja cena',max(peak))
    print('Ob vhodih v BREZ17.md je nujna ena od',len(needed),'mrež.')
if __name__=='__main__':verify()
