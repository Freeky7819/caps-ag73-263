"""Izloči tudi nekritične smeri nad 102 po prva266.py."""
import sys
import json
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
import prva266 as v
from meja import check

def verify(workers):
    N=266
    data=json.loads(Path(__file__).with_suffix('.json').read_text('ascii'))
    P=v.m.profiles(N,112)
    C=v.m.critical(N,112,7,P)
    bad={q for q in C if q[0]>=103}
    check(all(q in bad for q in P if q[1]>=103))
    todo=[]
    for p in P:
        if p[0]<=102:break
        if p in bad:continue
        for k in v.modes(p):
            row=data.pop(0)
            check(tuple(row[0])==p and row[1]==k and row[2]=='any' and row[7]=='none')
            todo.append((row,bad.copy()))
        bad.add(p)
    check(not data and all(p[0]<=102 or p in bad for p in P))
    v.execute(todo,workers)
    left=[p for p in P if p not in bad]
    check(left[:3]==[q for q in C if q[0]==102])
    check(left[0][0]==102)
    print('Ob vhodih v ODBOJ.md in prva266.py je največji rez pri',N,'enak',left[0][0])
if __name__=='__main__':verify(int(sys.argv[1]) if len(sys.argv)>1 else 1)
