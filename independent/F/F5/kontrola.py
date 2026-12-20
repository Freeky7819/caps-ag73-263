"""Independent counts with integers. Run after nadzor and the seven scans."""
from pathlib import Path
from math import prod
from collections import Counter
import sys
from time import perf_counter
if not __debug__:raise RuntimeError('Assertions required')
r=Path('rezultati')
jobs=[('d10_13',10,13,'f5'),('d14',14,14,'hitro'),('d15',15,15,'hitro'),
      ('d16',16,16,'f5'),('d17',17,17,'hitro'),('d18',18,18,'hitro'),('d19_20',19,20,'f5')]
def agl(n):
    return 3**n*prod(3**n-3**i for i in range(n))
def lines(name):return (r/name).read_text(encoding='utf-8-sig').splitlines()
def empty(name):assert (r/name).stat().st_size==0,name
def read_inputs():
    heights=[len(s.split()) for s in lines('katalog.txt')]
    sizes=Counter(heights)
    assert sizes=={40:6326,41:258,42:30,43:4,44:1,45:1}
    print('CATALOG',sorted(sizes.items()),'used',sum(sizes[n] for n in range(41,46)))
    C=Counter();D=Counter();ids=set();cores={};marked=Counter()
    empty('nadzor.err');log=lines('nadzor.log')
    assert log[-1].startswith('OK ')
    for s in log[:-1]:
        k,*a=s.split()
        i,h,order,*v=map(int,a)
        if k=='C':
            assert len(v)==11 and i not in ids and h==heights[i-1] and h>=41
            assert order>0 and agl(5)%order==0
            ids.add(i)
            for d,c in enumerate(v,10):
                C[h,d]+=c*(agl(5)//order)
                marked[d]+=c
        else:
            assert k=='D' and i not in cores and 10<=h<=20 and len(v)==10
            assert order>0 and agl(4)%order==0
            cores[i]=(h,order,v[::2])
            for n,c in enumerate(v[1::2],41):D[n,h]+=363*c*(agl(4)//order)
    assert ids=={i+1 for i,h in enumerate(heights) if h>=41}
    assert set(cores)==set(range(1198))
    print("ORDER",agl(4),agl(5),"NADZOR_S",log[-1].split()[1])
    print("MASS h d from_5 from_4")
    for h in range(41,46):
        for d in range(10,21):
            print("MASS",h,d,C[h,d],D[h,d])
            assert C[h,d]==D[h,d]
    p=lines('priprava.log');empty('priprava.err')
    assert p[-1].startswith('done ')
    kinds={};flag={};tab={};total={}
    for s in p:
        a=s.split()
        if a[0]=='N':kinds[int(a[1])]=int(a[2])
        if a[0]=='FLAG':
            d=int(a[1]);flag[d]=int(a[2])
            if d>=10:assert int(a[4])==flag[d]==marked[d]
        if a[0].startswith('id='):
            row=dict(t.split('=') for t in a);i=int(row.pop('id'))
            assert i not in tab
            row.pop('t');tab[i]={t:int(k) for t,k in row.items()}
        if a[0].startswith('d='):total[int(a[0][2:])]=int(a[1][4:])
    assert kinds==sizes and set(flag)==set(range(21)) and sum(flag.values())==294*363
    assert set(tab)==set(cores)
    print('PREP_S',p[-1].split()[1],'FLAGS',sum(flag.values()),'SPANNING',sum(marked.values()))
    pairs={};byd=Counter();numbers=Counter();orient=Counter();orbits=Counter()
    with (r/'jedra10.txt').open('rb') as f:
        for s in f:
            assert s.startswith(b'D ')
            i,*v=map(int,s.split()[1:]);d=len(v)
            assert i not in pairs and len(set(v))==d==cores[i][0]==tab[i]['d']
            assert tab[i]['aut']==cores[i][1]
            rows=0;seen=0;pairs_i=0;prev=45;cnt=Counter();rep=Counter()
            while f.peek(1)[:1]==b'A':
                m=int(next(f).split()[1]);assert m>0 and cores[i][1]%m==0
                x=next(f).split();h=d+len(x)-1
                assert 41<=h<=prev;prev=h
                for _ in range(m-1):next(f)
                seen+=m;rows+=1;pairs_i+=seen
                cnt[h]+=m;rep[h]+=1
            assert rows==tab[i]['reps'] and seen==tab[i]['all'] and pairs_i==tab[i]['pairs']
            assert [cnt[h] for h in range(41,46)]==cores[i][2]
            assert all(tab[i].get('n%d'%h,0)==rep[h] for h in range(41,46))
            pairs[i]=(d,pairs_i);byd[d]+=pairs_i;numbers[d]+=1;orient[d]+=seen;orbits[d]+=rows
    assert set(pairs)==set(cores) and byd==total and sum(byd.values())==304802740
    print('TABLE d flags D_reps orbits rows pairs')
    for d in range(10,21):
        print('TABLE',d,flag[d],numbers[d],orbits[d],orient[d],byd[d])
    print('TOTAL',sum(marked.values()),sum(numbers.values()),sum(orbits.values()),sum(orient.values()),sum(byd.values()))
    return pairs
def check_scan(tag,lo,hi,exe,pairs):
    empty(tag+'.err');empty('odprti_'+tag+'.txt');z=lines(tag+'.log')
    assert z[0].startswith(f'RUN {tag} d {lo} {hi} mod 1 rem 0 threads ')
    expected={i:k for i,k in pairs.items() if lo<=k[0]<=hi}
    found={};sums={d:[0]*8 for d in range(lo,hi+1)}
    bysize=Counter();reports={};leaves={};final=None
    for s in z[1:-1]:
        a=s.split()
        if a[0]=='D':
            i,d,*v=map(int,a[1:11])
            assert len(v)==8 and i not in found and a[11:16:2]==['101','102','bad'] and a[16]=='0'
            assert v[0]>=v[1]>=v[2]>=v[5] and v[7]>=v[6]
            if exe=='hitro':assert v[3]==v[4]==0
            else:assert v[2]>=v[3]>=v[4]>=v[5]
            found[i]=(d,v[0])
            sums[d]=[x+y for x,y in zip(sums[d],v)]
            bysize[101]+=int(a[12]);bysize[102]+=int(a[14])
        elif a[0]=='PAIRS':
            d=int(a[1]);assert a[3]=='stats' and d not in reports
            reports[d]=list(map(int,a[4:]))
            assert int(a[2])==reports[d][0]
        elif a[0]=='STATS':final=list(map(int,a[1:]))
        else:
            assert a[0]=='LEAF'
            k,c=map(int,a[1:3])
            assert k not in leaves
            leaves[k]=c
            if k<=102:
                assert a[3]=='removed' and len(a)==21
                # Check the stronger conclusion actually used: no point removed.
                assert c==bysize[k]==int(a[4]) and set(a[5:])=={'0'}
            else:assert len(a)==3
    assert found==expected and sums==reports and final==list(map(sum,zip(*sums.values())))
    assert set(leaves)==set(range(101,113)) and sum(leaves.values())==final[6]
    assert z[-1].startswith('END '+tag+' pairs %d checked %d leaves %d covered %d bad 0 sec '%(final[0],final[0],final[6],final[6]))
    t=float(z[-1].split()[-1])
    print("SCAN",tag,"pairs",final[0],"nodes",final[7],"leaves",final[6],"101",leaves[101],"102",leaves[102],"larger",final[6]-sum(bysize.values()),"sec",t)
    return final,Counter(leaves),t,set(found)
def bridge(log,expected,tag):
    Z=log.read_text(encoding="utf-8-sig").splitlines()
    sums=[0]*8;hist=Counter();seen=set();leaves={};single=swap=None
    for s in Z[1:-1]:
        a=s.split()
        if a[0]=='D':
            i,d,c,*v=map(int,a[1:12])
            assert len(v)==8 and i not in seen and expected[i]==(d,v[0])
            assert a[12:14]==['bad','0']
            sums=[x+y for x,y in zip(sums,v)];seen.add(i);hist[d]+=v[0]
        elif a[0]=='PAIRS':assert hist[int(a[1])]==int(a[2])
        elif a[0]=='STATS':assert sums==list(map(int,a[1:]))
        elif a[0]=='LEAF':
            k,c=map(int,a[1:3]);assert k not in leaves
            leaves[k]=c
            if k==103:
                single=int(a[4]);swap=int(a[6])
                assert single+swap==c
        else:assert a[0]=='N' and int(a[5])==int(a[7])==leaves[103]
    assert set(leaves)==set(range(103,113)) and sum(leaves.values())==sums[6]
    assert set(expected)==seen
    assert Z[-1].startswith(f'END {tag} cores {len(seen)} pairs {sums[0]} leaves {sums[6]} bad 0 sec ')
    print('BRIDGE',tag,'pairs',sums[0],'leaves',sums[6],'single',single,'swap',swap,'larger',sums[6]-leaves[103],'sec',Z[-1].split()[-1])
def check_aux(pairs):
    empty('odprti_most.txt');empty('most.err')
    bridge(r/'most.log',{i:(h,n) for i,(h,n) in pairs.items() if h<=15},'most')
    old=Path('lema16')/r
    cat=[s for s in lines('katalog.txt') if len(s.split())>=41]
    assert cat==(old/'katalog.txt').read_text().splitlines()
    table={};marks=Counter()
    with (old/'jedra16.txt').open('rb') as f:
        for s in f:
            assert s.startswith(b'D ')
            i,*v=map(int,s.split()[1:]);d=len(v)
            assert i not in table and 16<=d<=20
            t=0;prev=45;total=0
            while f.peek(1)[:1]==b'A':
                m=int(next(f).split()[1]);assert m>0
                x=next(f).split();h=d+len(x)-1;assert 41<=h<=prev;prev=h
                for _ in range(m-1):next(f)
                t+=m;total+=t
            table[i]=d,total;marks[d]+=total
    assert len(table)==121 and sum(marks.values())==108042545
    assert (old/'odprti_103_103_41_16.txt').stat().st_size==0 and (old/'v_103_103_41_16.err').stat().st_size==0
    bridge(old/'v_103_103_41_16.log',table,'103_103_41_16')
def main():
    start=perf_counter();pairs=read_inputs()
    if '--vhodi' in sys.argv:return
    check_aux(pairs)
    total=Counter();hist=Counter();time=0;used=set()
    for j in jobs:
        if '--delno' in sys.argv and j[0]=='d18':continue
        row,counts,t,ids=check_scan(*j,pairs)
        assert used.isdisjoint(ids)
        used.update(ids);hist.update(counts);time+=t;total.update(dict(enumerate(row)))
    if '--delno' in sys.argv:print('PARTIAL, d=18 omitted');return
    assert used==set(pairs) and total[0]==304802740 and sum(hist.values())==total[6]
    print('HIST',sorted(hist.items()))
    print('ALL pairs',total[0],'nodes',total[7],'leaves',total[6],'101',hist[101],'102',hist[102],'larger',total[6]-hist[101]-hist[102],'secs',time)
    print('VERIFIED',perf_counter()-start)
if __name__=='__main__':main()

