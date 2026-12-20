"""Pri prvi E sta obe 101 oddaljeni. Pri prvi F je X oddaljen, Y ni vsebovan."""
from pathlib import Path
import sys
import json
ROOT=Path(__file__).resolve().parent
sys.path.insert(0,str(ROOT))
import trije263 as v


def verify():
    data=json.loads((ROOT/'blizuEF263.json').read_text('ascii'))
    jobs={(t,k,l,103) for t in (v.E,v.F) for k in ('M','B')
          for l in ('D','B0','M') if not (t==v.E and k=='B' and l=='M')}
    jobs.add((v.F,'D','M',103))
    v.check(len(data)==len(jobs) and {(tuple(t),k,l,h) for t,k,l,h,*_ in data}==jobs)
    out=[v.branch(row) for row in data]
    print('Vej',len(data),'mrež',sum(n for n,v0 in out),'maksimum',max(v0 for n,v0 in out))
    print('Pri prvi E sta obe 101 oddaljeni. Pri prvi F je 101 oddaljena, 100 ni vsebovana.')


if __name__=='__main__':
    verify()
