"""Dodatek s predpostavko iz PR #263. Glej DVE.md."""
from pathlib import Path
import sys
import json
sys.path.insert(0,str(Path(__file__).resolve().parent))
from sam104 import base,verify,check

def run():
    data=json.loads(Path(__file__).with_suffix('.json').read_text('ascii'))
    remaining=set(range(29,40))
    for p,r,w in data:
        t=tuple(p)
        check(t[0]==45 and t[1] in remaining and sum(t)==103 and r is False)
        verify(t,((E,L) for X,E,L in base(t,r) if max(X[1]+X[2])<=16),w)
        remaining.remove(t[1])
    print('Oddaljena 103 ob 45 in vhodu #263, drugi sloj ostane v',sorted(remaining))
    print('Največ',max(remaining))

if __name__=='__main__':run()
