"""Pri 262 in b=101 ostane samo 101 + 101, oba oddaljena. MESANI101.md."""
from pathlib import Path
import sys
import json
ROOT=Path(__file__).resolve().parent
sys.path.insert(0,str(ROOT))

from vrh263 import v,check,m,branch
import center262


def verify():
    C=center262.verify()
    blocked={p for p in C if p[0]>=106}
    blocked.update(p for p in m.profiles(262,112) if p[1]>=102)
    blocked.update(((105,101,56),(104,101,57)))
    check(len(blocked)==107)
    data=json.loads((ROOT/'mesani101.json').read_text('ascii'))
    jobs={((a,101,161-a),k) for a in range(101,104) for k in ('M','B')}
    check(len(jobs)==len(data) and {(tuple(r[0]),r[1]) for r in data}==jobs)
    out=[]
    for a in (103,102,101):
        t=(a,101,161-a)
        check(t in C and t not in blocked)
        for row in data:
            if tuple(row[0])!=t:continue
            check(row[2:4]==['D',2] and row[6:8]==[0,None])
            out.append(branch(row,blocked))
        if a>101:blocked.add(t)
    print('Vej',len(out),'mrež',sum(n for n,v0 in out),'maksimum',max(v0 for n,v0 in out))
    print('Ob VRH106 in BLIZU101 je pri prisotnem profilu s seznama in b=101 mogoč le',t,'z dvema oddaljenima rezoma.')


if __name__=='__main__':
    verify()
