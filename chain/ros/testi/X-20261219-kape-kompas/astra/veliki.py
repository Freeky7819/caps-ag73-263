"""Koliko smeri ima petrazsežen rez z vsaj 41 točkami?"""
from pathlib import Path
import sys
import json
from math import comb
from itertools import product
sys.path.insert(0,str(Path(__file__).resolve().parent))
from prag102 import forms
from meja import profiles,vh,cen,check


def row(t,n,e,f,l,h,k):
    z=cen(t)
    v,g=vh(t)
    r=364*comb(z,2)-40*comb(n,2)-81*(n-1)*e
    return [364*v-n*(729-n)//2,364*g-n*(729-n*n),364*z-121*n-243*e,
            364*int((n-z)%3==1)-f[0],364*int((n-z)%3==2)-f[1],
            r-81*l,81*h-r,k-1-364*int(max(t)>=41)]


def verify():
    cert=json.loads(Path(__file__).with_suffix('.json').read_text('ascii'))
    targets={(103,45)}|{(104,m) for m in range(41,46)}
    for n,m,k,L in cert:
        targets.remove((n,m))
        need={(e,f,r) for e in (0,1) for f in forms(6) for r in range((1-e)*(n//2)+1)}
        high=[]
        for e,p,l,h,W in L:
            f=tuple(p)
            check(len(W)==8 and all(type(x)==int for x in W) and min(W[5:])>=0)
            for r in range(l,h+1):need.remove((e,f,r))
            high.append(max(sum(x*w for x,w in zip(row(t,n,e,f,l,h,k),W)) for t in profiles(n,m)))
        check(not need and max(high)<0 and type(k)==int)
        print(n,'ob maksimumu do',m,'vej',len(L),'maksimum',max(high),'smeri z rezom velikosti vsaj 41 je najmanj',k)
    check(not targets)


if __name__=='__main__':verify()
