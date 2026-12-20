from find_flags import *
def selected(allowed):
    first=panel(42,"full",-1)
    H=hist()[41]
    support={(p,q) for j in allowed for h in first for p in h for q in H[j]}
    return np.array([all((sorted3(X1[0]),sorted3(X1[1])) in support for X1 in variants(X)) for X in raw(0,"full")[4]])
def reduce_v(v,mask):
    e,l,g,f=v
    s=np.r_[mask[f],np.ones(len(e)-sum(f),bool)]
    return e[s],l[s],g[s],f&mask

if __name__=="__main__":
    good=selected(list(range(43)))
    print("full matrix pass",good.sum())
    outputs=[]
    for j in [14,3,36,35,40,5,8,2,13,0,15,6,7,10,1,4]+[k for k in range(16,43) if k not in (36,35,40)]:
        v=reduce_v(model("full",-1,j),good)
        try:
            lo,u=dual(v,crit)
        except ValueError:
            lo,u=dual(v,[])
            if lo<1:raise
        if lo>365:
            _,u=dual(v,[])
            print("exclude",j,flush=True)
            out=[pack(u)]
        else:
            hi,w=dual(v,wide)
            print("lower",j,lo,hi,flush=True)
            out=[pack(u),pack(w)]
        outputs.append([j,out])
        (here/"rezultati/coexist.json").write_text(json.dumps(outputs,separators=(',',':'))+"\n")
