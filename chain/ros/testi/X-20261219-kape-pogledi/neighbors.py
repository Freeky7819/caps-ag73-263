from search42 import *
active=[j for j,k,w in json.loads((here/"rezultati/Ca.json").read_text()) if k]
def kept(X,allow):
    for lines in others(X):
        if sorted3(map(sum,lines))==U[11]:
            if any(sum(q)==41 and sorted3(q) not in allow for q in lines):
                return False
    return True
def build(a,mode,H):
    x=raw(a,mode)[4]
    labels=[set(hist()[41][j]) for j in H]
    permitted=set.union(*labels)
    good=np.array([kept(X,permitted) and all(sum(p)!=41 or sorted3(p) in permitted for p in X) for X in x])
    if a==1:return reduce_v(bc(1,mode),good)
    e,l,g,f=view(a,"",set(U)-{U[0]})
    ext=np.array([bc_extra(U[a],t,"") for t in x[f]])
    v=(e,np.column_stack([l,np.pad(ext,((0,len(e)-sum(f)),(0,0)))]),g,f)
    out=reduce_v(v,good)
    z=good[f].sum()
    keep=np.r_[np.ones(z,bool),np.tile(np.isin(np.arange(44),H),2)]
    return out[0][keep],out[1][keep],out[2][keep],out[3]
if __name__=="__main__":
    out=[]
    for mode in ("full","delta"):
        v=build(1,mode,active)
        for obj in [crit,wide,[1],[11],[1,11],[12]]:
            val,w=dual(v,obj)
            print("active B",mode,obj[:4],val,flush=True)
            out.append([mode,obj,pack(w)])
    (here/"rezultati/active_b.json").write_text(json.dumps(out,separators=(',',':'))+"\n")
