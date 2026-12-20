"""Širši preizkus izključitve U. Samo celoštevilsko preverjanje."""
import sys
import json
from pathlib import Path
from math import comb
from functools import lru_cache

HOME = Path(__file__).resolve().parent
sys.path.insert(0,str(HOME))
from krog import check, profiles, vh, critical, T, R, sort

U = (102,101,62)

def big(x):
    a,b,_ = sort(x)
    return a<=42 and b<=40

def second(y):
    a,b,_ = sort(y)
    return b<=41 and (a<=42 or b<=39)

@lru_cache(None)
def rob(i,j):
    return set(range(1+min(45,103-i-j)))

def grids():
    P = profiles(265,112)
    bad = {p for p in critical(265,112,7,P) if p[0]>102} | {T}
    for x in profiles(102,42):
        if not big(x):
            continue
        for t in profiles(101,45):
            if not second(t):
                continue
            for y in ([t,t[::-1]] if t[0]>t[1]>t[2] else [t]):
                levels = [set.intersection(*(rob(x[i],y[(-i-j)%3]) for i in R)) for j in R]
                for a in levels[0]:
                    for b in levels[1]:
                        if 62-a-b not in levels[2]:
                            continue
                        z = (a,b,62-a-b)
                        views = [(x,y,z)]
                        for r in R:
                            K = sorted(((x[i],y[(i+r)%3],z[(i-r)%3]) for i in R),
                                       key=sum,reverse=True)
                            p = tuple(map(sum,K))
                            if p in bad:
                                break
                            if p==U:
                                if not big(K[0]) or not second(K[1]):
                                    break
                                views.append(K)
                        else:
                            yield views

def function(weights):
    check(len(weights)==67 and all(type(k)==int for k in weights))
    check(min(weights[7:])>=0 and weights[-1]>0)
    active = []
    for r in R:
        for i in R:
            j = 9+18*r+6*i
            w = weights[j:j+6]
            if any(w):
                active.append((r,i,w))

    @lru_cache(None)
    def moment(row,r):
        n = U[r]
        v,h = vh(row)
        return weights[2*r]*(364*v-n*(729-n)//2)+weights[2*r+1]*(364*h-n*(729-n*n))

    def price(rows):
        x,y,z = rows
        a,b,c = ((v[1]-v[2])%3 for v in rows)
        p = sum(moment(rows[r],r) for r in R)
        p += weights[6]*(364*sum(x[i]*y[j]*z[(-i-j)%3] for i in R for j in R)-121*102*101*62)
        p += weights[7]*(1-364*(max(x)>=41))+weights[8]*(1-364*(max(y)>=42))
        for r,i,w in active:
            g = ((b+c,-b,-c)[r]+i*a)%3
            s,n = rows[r][g],U[r]
            h = 364*s-121*n
            d = 1092*comb(s,2)-120*comb(n,2)-(n-1)*h
            f,k = (r+1)%3,(r+2)%3
            j = 364*sum(rows[f][l]*rows[k][(-g-l)%3] for l in R)-121*U[f]*U[k]
            p += w[0]*h+w[1]*(243-h)+w[2]*d+w[3]*((n//2)*(243-h)-d)
            p += w[4]*j+w[5]*(min(U[f],U[k])*(243-h)-j)
        p += weights[63]*(364*(a==0)-121)+weights[64]*364*(a!=0)
        return p+weights[65]*(728*(a==0)+1-1092*(a==0 and x[0]%3==1))
    return price

def run():
    n,w = json.loads((HOME/'rezultati'/'mali.json').read_text('ascii'))
    price = function(w)
    stats = [0]*5
    top = None
    for views in grids():
        m = len(views)
        g = 62*(265-62)+364*sum(265*v[2][2]-62**2 for v in views[1:])
        val = sum(map(price,views))+m*w[-1]*g
        check(val<0,(views,val))
        stats[m] += 1
        if top is None or val>top:
            top = val
    check(n==sum(stats)>0)
    print(stats[1:],n,top)

if __name__=='__main__':
    run()
