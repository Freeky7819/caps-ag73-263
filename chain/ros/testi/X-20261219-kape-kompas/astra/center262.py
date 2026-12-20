"""Sprememba kritičnega seznama pri 262 z enim opazovalcem, težiščem."""
import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
import meja as m
from meja import check

N=262
SKIP=(108,96,58)


def center(t):
    xs=[t[i] for i in range(3) if (t[(i+1)%3]-t[(i+2)%3])%3==0]
    check(len(xs)==1)
    return xs[0]


def verify():
    P=m.profiles(N,112)
    C=m.critical(N,112,7,P)
    u=10
    q=P[-1]
    check(q==(88,87,87))
    v,h=m.vh(q)
    c=center(q)
    V=N*(2187-N)//2-1093*v
    H=N*(2187-N*N)-1093*h
    L=364*N-1093*c
    check((V,H,L)==(251082,-17413920,-816))
    def score(p):
        a,b=m.vh(p)
        return (b-h-u*(center(p)-c))*V-(H-u*L)*(a-v)
    D=[p for p in P if m.vh(p)[0]>v and score(p)<=0]
    check(min(m.vh(p)[0] for p in P[:-1])>v and score(q)==0 and V>0)
    check(D==[p for p in C if p!=SKIP] and SKIP in C)
    print('Kritičnih prej',len(C),'po spremembi',len(D),'odpade',SKIP,'cena',score(SKIP))
    print('Najnižja strogo pozitivna cena',min(score(p) for p in P[:-1] if p not in D))
    return D


if __name__=='__main__':
    verify()
