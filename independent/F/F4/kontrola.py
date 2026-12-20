"""Cross-check labelled masses, profiles, all orbit lengths and search logs.
Run with 'python kontrola.py vstup' to check inputs alone."""
from pathlib import Path
from collections import Counter,defaultdict
from hashlib import sha256
from time import perf_counter
from math import prod
import sys
if not __debug__:raise RuntimeError('Assertions required')
r=Path('rezultati')
jobs=[(109,109,43,17),(108,108,42,17),(107,107,42,17),(106,106,42,16),
      (105,106,41,16),(104,104,41,16),(103,103,41,16)]
def lines(name):return (r/name).read_text(encoding="utf-8-sig").splitlines()
def objects(name):return [tuple(map(int,s.split())) for s in lines(name)]
def agl(k):return 3**k*prod(3**k-3**j for j in range(k))
def check_mass():
    caps=objects("katalog.txt")
    assert Counter(map(len,caps))=={40:6326,41:258,42:30,43:4,44:1,45:1}
    A=Counter();B=Counter();D={};ids=set()
    z=lines('nadzor.log')
    assert z[-1].startswith('OK ') and (r/'nadzor.err').stat().st_size==0
    for s in z[:-1]:
        t,*data=s.split()
        i,h,order,*a=map(int,data)
        assert 0<order
        if t=='C':
            assert len(a)==5 and i not in ids and h==len(caps[i-1])
            ids.add(i)
            assert agl(5)%order==0
            for d,c in enumerate(a,16):A[h,d]+=c*(agl(5)//order)
        else:
            assert t=='D' and i not in D and len(a)==10 and agl(4)%order==0
            D[i]=(h,a[::2])
            for n,c in enumerate(a[1::2],41):B[n,h]+=363*c*(agl(4)//order)
    assert ids=={i for i,x in enumerate(caps,1) if len(x)>=41}
    print('AGL4',agl(4),'AGL5',agl(5),'classes',len(ids),'cores',len(D),'time_nadzor',z[-1].split()[1])
    print('size d count_from_5 count_from_4')
    for h in range(41,46):
        for d in range(16,21):
            print(h,d,A[h,d],B[h,d]);assert A[h,d]==B[h,d]
    assert len(D)==121
    return caps,D
def spectra(caps):
    dig=[tuple((v//3**j)%3 for j in range(5)) for v in range(243)]
    normals=[x for x in dig if next((a for a in x if a),0)==1]
    F=[[sum(a*b for a,b in zip(u,x))%3 for x in dig] for u in normals]
    assert len(F)==121
    data=defaultdict(set)
    for X in caps:
        keys=[];h=len(X);E=Z=0
        for row in F:
            L=[row[i] for i in X];p=L.count(0);q=L.count(1)
            a,b,c=sorted([p,q,h-p-q],reverse=True)
            assert a<=20
            keys.append(100*a+b)
            E+=a*a+b*b+c*c-a*b-b*c-a*c
            Z+=(3*a-h)*(3*b-h)*(h-3*c)
        assert (2*E,Z)==(h*(243-h),h*(h*h-243))
        data[h].add(tuple(sorted(keys)))
    for h,S in sorted(data.items()):
        assert sorted(S)==sorted(objects('s%d.txt'%h))
        print('spectra',h,len(S))
def orbits(D):
    four=objects('stiri.txt');assert len(four)==2669
    pairs={t:{} for t in (41,42,43)}
    seen=set()
    with (r/'jedra16.txt').open('rb') as f:
        for s in f:
            assert s.startswith(b'D ')
            i,*v=map(int,s.split()[1:]);d=len(v)
            assert tuple(v)==four[i] and i not in seen;seen.add(i)
            m=0;n=[0]*5;prev=45;count=0;total=0
            while f.peek(1)[:1]==b'A':
                k=int(next(f).split()[1]);assert k>0
                x=next(f).split()
                for _ in range(k-1):next(f)
                h=d+len(x)-1;assert 40<=h<=prev;prev=h
                if h==40:continue
                n[h-41]+=k
                m+=k;total+=m;count+=1
                for t in pairs:
                    if h>=t:pairs[t][i]=(d,count,total)
            if m:assert D[i]==(d,n)
            else:assert i not in D
    assert set(D)==set(pairs[41]) and max(seen)==2668
    for t,X in pairs.items():
        by_d=Counter()
        for d,c,p in X.values():by_d[d]+=p
        print("orbits",t,sorted(by_d.items()),'pairs',sum(by_d.values()))
    return pairs
def check_log(job,pairs):
    goal,high,t,cut=job
    tag='_'.join(map(str,job));L=lines('v_'+tag+'.log')
    assert (r/('v_'+tag+'.err')).stat().st_size==0
    assert (r/('odprti_'+tag+'.txt')).stat().st_size==0
    assert L[0].startswith('RUN '+tag+' ')
    exp={i:data for i,data in pairs[t].items() if data[0]>=cut}
    seen={};dcounts=Counter();reported={};hist={};counts={};sums=[0]*8
    for line in L[1:-1]:
        a=line.split()
        if a[0]=='D':
            i,d,j,*nums=map(int,a[1:12])
            assert i not in seen and a[12:14]==['bad','0']
            assert len(nums)==8
            seen[i]=(d,j,nums[0]);dcounts[d]+=nums[0]
            sums=[x+y for x,y in zip(sums,nums)]
        elif a[0]=='PAIRS':reported[int(a[1])]=int(a[2])
        elif a[0]=='STATS':assert sums==list(map(int,a[1:]))
        elif a[0]=='LEAF':
            assert a[3::2]==["added","swap"]
            k,c,one,swap=map(int,[a[1],a[2],a[4],a[6]]);assert k not in hist
            assert k==103 or swap==0
            assert (one+swap)==(c if k<=high else 0)
            hist[k]=(c,one,swap)
        else:
            assert a[0]=='N'
            k,w,c,ok=map(int,a[1::2])
            assert c==ok==hist[k][0] and w==sum(v[0] for l,v in hist.items() if l>k)
            counts[k]=w
    assert seen==exp and reported=={d:dcounts[d] for d in range(cut,21)}
    assert set(hist)==set(range(goal,113)) and set(counts)==set(range(goal,high+1))
    assert sum(c for c,_,_ in hist.values())==sums[6]
    assert L[-1].startswith(f'END {tag} cores {len(exp)} pairs {sums[0]} leaves {sums[6]} bad 0 sec ')
    print('verified',tag,'sec',L[-1].split()[-1],'pairs',sums[0],'leaves',sums[6],
          'equal/add/swap/larger',[(k,*hist[k],counts[k]) for k in sorted(counts,reverse=True)])
def main():
    start=perf_counter()
    caps,D=check_mass()
    spectra(caps)
    pairs=orbits(D)
    if 'vstup' not in sys.argv:
        for j in jobs:check_log(j,pairs)
        assert lines('potrdilo.log')[-1].startswith('ALL EXACT 13 25 ')
    print('OK',perf_counter()-start)
if __name__=='__main__':main()

