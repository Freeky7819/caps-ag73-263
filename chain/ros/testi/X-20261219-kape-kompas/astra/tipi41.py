"""Histogrami 41-kap po izreku 6.3 [F]. Opis podatkov je v DOPOLNITEV.md."""
import sys
import base64
import hashlib
import zlib
from collections import Counter
from itertools import combinations
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
from stars import A,N,V,P,check
from face import orbit,DELTA,dot,vec
from meja import profiles,sort

ABC=[
'000203040c0e12131b1c202327282a2b2f475355666d779a9da2afb5b6b8bdc1c4c7d2d5dcdee1e6ea',
'3744474d5056595c656c7a7d8386898a8d909497999da0a5a6a8a9abacb4b5c9cacccdd2d3d5d6d9da',
'001e213f4855585c656e76787b7f8184888c8f93969c9fbdc2c5c8cacdd1d3d6d8dcdfe2e6e9ebeff2',
'01060b333656585c5d5e68696a6c6e737b858b91969d9eabaebdbec0c1cfd2d3d6d9dfe1e3e4e6eef1',
'010507080b0d10112d30393c4245494a4f5052545c5d6974a1a2a7abafbac1d0d1d5dcdde5e6ebecf1']
LABELS=[(18,18,5),(18,17,6),(18,16,7)]
TABLE=[(4,0,4),(2,7,2),(2,4,6),(1,1,8),(1,1,6),(0,8,3),(0,5,5),(0,4,5),(0,2,10)]
T=sorted(profiles(41,20))


def records():
    text=Path(__file__).with_name('podatki41.txt').read_bytes()
    data=zlib.decompress(base64.b64decode(text))
    check(len(data)==41*34349)
    check(hashlib.sha256(data).hexdigest()=='af193586323eafe6893e941acfb4279e0bf22d65f272de2636e8a44c7c5050c9')
    return data


def allhist():
    raw=records()
    dirs=[vec(i) for i in V if i<N[i]]
    # Dva števca na smer, v vsakem zadošča en bajt.
    weights=[sum(1<<(16*j+8*k) for j,d in enumerate(dirs)
                 if (k:=dot(d,vec(x)))<2) for x in V]
    lut={(i,j):T.index(sort([i,j,41-i-j])) for i in range(21) for j in range(21)
         if 1<=41-i-j<=20}
    histograms=set()
    def record(w):
        s=w.to_bytes(242,'little')
        h=[0]*len(T)
        for k in zip(s[::2],s[1::2]):h[lut[k]]+=1
        histograms.add(tuple(h))
        return h
    def add(X,complete=False):
        check(len(set(X))==len(X)==41)
        forbidden={N[A[i][j]] for i,j in combinations(X,2)}
        check(not forbidden.intersection(X))
        if complete:check(len(forbidden)==202)
        return record(sum(weights[v] for v in X))

    for i,X in enumerate([bytes.fromhex(z) for z in ABC]+[raw[j:j+41] for j in range(0,164,41)]):
        h=add(X,True)
        check(tuple(h[T.index(p)] for p in LABELS)==TABLE[i] and not h[T.index((20,20,1))])
    for j in range(164,len(raw),41):add(raw[j:j+41])
    for x in DELTA:add([v for v in DELTA if v!=x])
    total=sum(weights[v] for v in P)
    for D in combinations(P,4):
        record(total-sum(weights[v] for v in D))
    shapes=orbit()
    X=shapes[0]
    cnt=0
    for Y in shapes:
        remaining=set(range(81))-{N[A[x][y]] for x in X for y in Y}
        for z in sorted(remaining):
            add(list(X)+[81+y for y in Y]+[162+z])
            cnt+=1
    print('Pri (20,20,1)',cnt,'postavitev. Skupaj histogramov',len(histograms),flush=True)
    return sorted(histograms)

if __name__=='__main__':allhist()
