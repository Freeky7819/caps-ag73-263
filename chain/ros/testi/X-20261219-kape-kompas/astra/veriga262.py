"""Skupni celoštevilski korak. Pogoji in posnetki vhodov v VERIGA262.md."""
from pathlib import Path
import json
import sys
ROOT=Path(__file__).resolve().parent
sys.path.insert(0,str(ROOT))

import trije263 as v
from trije263 import m,check
import presek98
import vrh263
import obE263
import izjema263


def read(name):
    return json.loads((ROOT/name).read_text('ascii'))


def near_e():
    jobs={(k,l) for k in ('M','B') for l in ('D','B0','M') if (k,l)!=('B','M')}
    data=[r for r in read('blizuEF263.json') if tuple(r[0])==v.E]
    check(len(data)==len(jobs) and {(k,l) for _,k,l,h,*_ in data if h==103}==jobs)
    out=[v.branch(r) for r in data]
    print('Bližnje veje E',len(out),'mrež',sum(n for n,_ in out),'maksimum',max(q for _,q in out),flush=True)


def noncritical(P,C,excluded):
    # Samo vrstice, ki jih zahteva skupna cena E,F,G.
    req={t for t in P if t not in C and excluded(t)}
    check(len(req)==37 and all(t[0]>=104 for t in req))
    data=[r for r in read('nekrit263.json') if tuple(r[0]) in req]
    check(len(data)==len(req) and {tuple(r[0]) for r in data}==req)
    bad=v.banned(v.E)
    out=[]
    for r in data:
        check(r[1:3]==['M','A'] and r[7] is None)
        out.append(vrh263.branch(r,bad))
    print('Nujni nekritični profili',len(out),'mrež',sum(n for n,_ in out),'maksimum',max(q for _,q in out),flush=True)


def verify(peer,workers=1):
    sys.path.insert(0,str(peer.resolve()))
    import overi_i as ii,overi_h as hh,prva_e as joint
    for mod in (ii,hh,joint):
        check(Path(mod.__file__).resolve().parent==peer.resolve())
    N=263
    P=m.profiles(N,112)
    C=set(m.critical(N,112,7,P))
    check(C==ii.critical(N) and len(C)==123)
    low={t for t in C if t[0]<102}
    check(joint.TYPES==(v.E,v.F,v.G))
    check(joint.LIMIT==102 and joint.COMB==[1,0,0] and joint.LOW==69)
    check(low=={*joint.TYPES,hh.H,ii.I} and hh.H<min(joint.TYPES) and ii.I<hh.H)
    check(v.banned(v.E)==C-low)
    print('Pri',N,'točkah je kritičnih',len(C),'profilov.',flush=True)
    presek98.verify(workers)
    vrh263.verify()
    near_e()
    obE263.verify()
    izjema263.verify()
    noncritical(P,C,joint.excluded)
    print('Vsaj ena med E,F,G. Števec E sme biti tudi nič.',flush=True)
    joint.main()
    print('Ostaneta H in I.',flush=True)
    hh.main()
    ii.main()
    print('Izključeni so vsi prvi kritični profili pri',N)
    print('Ob vhodih VERIGA262.md je a(7) <=',N-1)


if __name__=='__main__':
    if len(sys.argv) not in (2,3):
        raise SystemExit('Uporaba python -I -S -B -X utf8 veriga262.py MAPA_SENC [ŠTEVILO_PROCESOV]')
    verify(Path(sys.argv[1]),int(sys.argv[2]) if len(sys.argv)==3 else 1)
