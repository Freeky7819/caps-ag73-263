"""Pri 262 izloči vrh 106 na prilagojenem seznamu. Glej VRH106.md."""
from pathlib import Path
import sys
import json
ROOT=Path(__file__).resolve().parent
sys.path.insert(0,str(ROOT))

from vrh107 import check,P,price,gap,pair,quadbound,earlier,center262


def verify():
    C=center262.verify()
    check(quadbound(6)==486)
    data=json.loads((ROOT/'vrh106.json').read_text('ascii'))
    allpairs={t for t in P if t[1]>=102}
    check(len(allpairs)==66)
    extra={t for t in P if pair(t)}|{(103,103,56)}
    check(extra<=allpairs)
    top=(106,98,58)
    aux=[(105,101,56),(104,101,57)]
    check(len(data['aux'])==2)
    jobs=set()
    for t in C:
        a,b,c=t
        if a!=106 or b>=102:continue
        check(97<=b<=101 and (b==97 or gap(224-a-b+(b>=99),c)))
        for tag in range(-1,5):jobs.add((t,tag))
    rows=data['prices']
    check(len(rows)==len(jobs) and {(tuple(r[0]),r[2]) for r in rows if r[3]=='all'}==jobs)
    def wave(phase):
        out=[]
        for r in rows:
            t=tuple(r[0])
            if (t[1]<=98)!=phase:continue
            bad={p for p in C if p>t}|extra
            if (t[1]==98 and r[2]==4) or (t[1]==97 and r[2]!=-1):
                bad|=allpairs|set(aux)
            out.append(price(r,bad))
        return out
    out=wave(False)
    bad={t for t in C if t>top}|allpairs
    for t,row in zip(aux,data['aux'],strict=True):
        check(t in C and t<top and tuple(row[0])==t and row[1:4]==['M','D',2])
        check(row[6:8]==[0,None] and gap(224-t[0]-t[1]+1,t[2]))
        out.append(earlier.branch(row,bad))
        bad.add(t)
    out+=wave(True)
    print('Vrh 106, profilov',sum(p[0]==106 for p in C),'pomožnih',len(aux),
          'vej',len(out),'mrež',sum(n for n,pk in out),'maksimum',max(pk for n,pk in out))
    left=[p for p in C if p[0]<106 and p not in allpairs|set(aux)]
    print('Ob VRH107 in DVE102 je še možnih',len(left),'prvih profilov')
    print(left)
    print('Največji prvi člen na seznamu',max(p[0] for p in left))


if __name__=='__main__':
    verify()
