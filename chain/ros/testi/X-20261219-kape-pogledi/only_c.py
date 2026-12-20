from search42 import *
def caseC():
    out=[]
    X=raw(11,"")[4]
    ext=np.array([bc_extra(U[11],x,"") for x in X])
    for j in range(44):
        e,l,g,f=view(11,"",set(U)-set(CR[:2]),[j,-1])
        v=e,np.column_stack([l,np.pad(ext[f],((0,len(e)-sum(f)),(0,0)))]),g,f
        try:
            lo,u=dual(v,crit)
        except ValueError:
            lo,u=dual(v,[])
            if lo<1:raise
        if lo>365:
            _,u=dual(v,[])
            print("exclude",j,flush=True)
            out.append([j,0,pack(u)])
        else:
            print("bound",j,lo,flush=True)
            out.append([j,1,pack(u)])
    (here/"rezultati/C.json").write_text(json.dumps(out,separators=(',',':'))+"\n")
if __name__=="__main__":caseC()
