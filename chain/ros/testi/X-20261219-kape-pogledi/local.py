"""Exact rational witnesses for the four final local relaxations."""
from search_pair import witness
from propagate import *

def produce():
    opts=remaining()
    views=[reduce_v(bc(1,mode),mask_for(1,mode,opts)) for mode in ("full","delta")]
    views.extend(reduce_v(marked(*c),mask_for(11,"",opts)) for c in opts)
    out=[]
    for v in views:
        den,q=witness(v)
        print(v[0].shape,len(q),den,flush=True)
        out.append([den,q])
    (here/"rezultati/local.json").write_text(json.dumps(out,separators=(',',':'))+"\n")

if __name__=="__main__":
    produce()
