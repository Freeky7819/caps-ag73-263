"""Neodvisno preberi shranjene tabele. Preveri objekte in obseg, ne ponavlja DFS."""
from pathlib import Path
from collections import Counter
import re,sys,time
import numpy as np
start=time.perf_counter()
p=Path('rezultati')
def lines(n):return (p/n).read_text(encoding='utf-8-sig').splitlines()
def caps(n):return [list(map(int,t.split())) for t in lines(n)]
for n in (4,5):
    q=3**n
    digits=np.array([[(x//3**i)%3 for i in range(n)] for x in range(q)],int)
    dot=digits@digits.T%3
    d=np.flatnonzero([i<sum(((-v)%3)*3**j for j,v in enumerate(digits[i])) for i in range(q)])
    F=dot[d]
    table=((-digits[:,None,:]-digits[None,:,:])%3)@(3**np.arange(n))
    objs=caps('stiri.txt' if n==4 else 'katalog.txt')
    counts=Counter(map(len,objs))
    print('dim',n,'count',sorted(counts.items()))
    if n==4:assert counts=={15:1756,16:748,17:143,18:20,19:1,20:1}
    if n==5:assert counts=={40:6326,41:258,42:30,43:4,44:1,45:1}
    spectra={h:set() for h in counts};complete=Counter()
    for v in objs:
        k=len(v);assert len(set(v))==k and 0<=min(v)<=max(v)<q
        sub=table[np.ix_(v,v)]
        assert (np.isin(sub,v)==np.eye(k,dtype=bool)).all()
        if len(set(sub.flat))==q:complete[k]+=1
        z=np.sort(np.stack([(F[:,v]==i).sum(axis=1) for i in (0,1,2)]),axis=0)[::-1]
        a,b,c=z
        assert int((a*a+b*b+c*c-a*b-b*c-a*c).sum())==k*(q-k)//2
        assert int(((3*a-k)*(3*b-k)*(k-3*c)).sum())==k*(k*k-q)
        spectra[k].add(tuple(sorted((a*100+b).tolist())))
    print('complete',sorted(complete.items()))
    if n==5:
        for h,ss in sorted(spectra.items()):
            assert ss==set(map(tuple,caps('s%d.txt'%h)))
            print(h,'spectra',len(ss))
for l,r in [(2,165),(165,913)]:
    z=lines('pet_40_%d_%d.log'%(l,r))
    assert sorted(int(t.split()[0].split('=')[1]) for t in z if t.startswith('id='))==list(range(l,r))
    print(z[0],z[-1])
# Verify pair counts directly from orbit sizes in jedra16.txt.
caps4=caps('stiri.txt')
pair=Counter();total=Counter();mix=Counter();small=Counter();d=0
with (p/'jedra16.txt').open('rb') as f:
    for s in f:
        assert s.startswith(b'D ')
        row=s.split()
        D=list(map(int,row[2:]));d=len(D)
        assert D==caps4[int(row[1])]
        rich=alln=0
        pending=0
        while f.peek(1)[:1]==b'A':
            k=int(next(f).split()[1]);first=next(f).split()
            for _ in range(k-1):next(f)
            h=d+len(first)-1;assert 40<=h<=45
            alln+=k;total[d]+=alln
            if h>=41:
                rich+=k;pair[d]+=rich
            else:
                mix[d]+=rich
                if 17<=d<=19 and 16<=int(first[0])<=d:pending+=1
        small[d]+=pending*(alln-rich)
for title,c in [('all',total),('>=41',pair),('mixed',mix),('maximum40',small)]:print(title,sorted(c.items()),sum(c.values()))
assert sum(pair.values())==108042545
assert sum(small.values())+sum(mix.values())==6426093440
for name in ['spoj104','spoj103','spoj102_41']:
    z=lines(name+'.log')
    assert z[-1].startswith('total 108042545 ')
    assert (p/(name+'.txt')).stat().st_size==0
    print(name,z[0],z[-1],'unresolved=0')
print('OK',time.perf_counter()-start)
