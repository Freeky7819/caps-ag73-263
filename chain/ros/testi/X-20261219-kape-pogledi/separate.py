from propagate import *
from bc_joint import join_dual
def candidate():
    opts=remaining()
    vs=[reduce_v(marked(*c),mask_for(11,"",opts)) for c in opts]
    proofs=[]
    for mode in ("full","delta"):
        y=reduce_v(bc(1,mode),mask_for(1,mode,opts))
        for c,v in zip(opts,vs):
            val,w=join_dual(y,v,[])
            print(mode,c,val,max(map(abs,w[2])),flush=True)
            proofs.append([mode,c,w])
    (here/"rezultati/final.json").write_text(json.dumps(proofs,separators=(',',':'))+"\n")
if __name__=="__main__":candidate()
