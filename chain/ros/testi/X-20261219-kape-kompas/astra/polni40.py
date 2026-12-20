"""Če ima 102-kapa smer P z obema 40-slojema v 45-kapah. Glej POLNI40.md."""
import sys
import json
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
import meja as m
from dopolni import layouts
from skupaj102 import observe
from stik40_astra import P, views, support
from forma102 import profiles
from meja import check

def possible(p):
    a,b,c=m.sort(p)
    return a<=15 or (a<=18 and c<=9)

def vector(A):
    a,b,c=A
    U=observe(P,A)
    e=U[:7]
    h=sum(max(map(sum,u))>=41 for u in views(A))
    d=sum(x[1]-x[2] for x in A)%3
    def mark(y):
        return m.entries(y,5,'full')[2:]
    def energy(x,y):
        n=sum(y)
        return n*n+54*n-121*int(min(x)<=9)*m.vh(y)[0]
    return (e[:2]+mark(a)+e[2:]+[121*int(d==0)-40]+mark(b)+U[7:25]+
            [energy(a,b),energy(a,c)]+U[25:]+[1-121*h,energy(b,a),energy(b,c)])

def verify():
    zero,nonzero=json.loads(Path(__file__).with_suffix('.json').read_text('ascii'))
    for W in (zero,nonzero):
        check(len(W)==len(dict(W)) and all(type(i)==type(w)==int and
              0<=i<115 and (i<12 or w>=0) for i,w in W))
    check(9 not in dict(zero))
    check(max(h[1]+2*h[2] for h in profiles(5))==162)
    bound=[None,None]
    n=[0,0]
    for A in layouts(P,'',support('all')):
        if not possible(A[0]) or not possible(A[1]):continue
        if sum(max(map(sum,u))>=41 for u in views(A))>1:continue
        C=vector(A)
        check(len(C)==115)
        for k,W in enumerate((zero,nonzero)):
            if not k and C[9]!=81:continue
            score=sum(w*C[i] for i,w in W)
            check(score<0,(A,score))
            n[k]+=1
            bound[k]=score if bound[k] is None else max(score,bound[k])
    check(min(n)>0)
    for k in (0,1):print(['S=0','S≠0'][k],'mrež',n[k],'največja cena',bound[k])
    print('Pod pogoji v POLNI40.md se v smeri P do 45 dopolni največ',1,'od dveh slojev velikosti 40.')
if __name__=='__main__':verify()
