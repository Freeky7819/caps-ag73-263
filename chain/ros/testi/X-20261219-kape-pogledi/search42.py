from coexist import *
from marks42 import *
def addx(v,t,mode,which=-1):
    e,l,g,f=v
    kind="A" if t==0 else "B"
    keys,hs=xbank(kind,mode,which)
    enc={k:i for i,k in enumerate(keys)}
    H=np.array([list(r) for r in hs])
    labels=[]
    for x,y,z in raw(t,mode)[4][f]:
        p=orient(x,(z[1]-z[2])%3) if kind=="A" else rooted(x,(-y[1]+y[2]-z[1]+z[2])%3)
        labels.append(enc[p])
    return addbank(v,labels,H)

def opt(v):
    try:
        c,u=dual(v,crit)
    except ValueError:
        c,u=dual(v,[])
        if c<1:raise
    if c>365:
        _,w=dual(v,[])
        return (None,None),[pack(w)]
    b,w=dual(v,wide)
    return (c,b),[pack(u),pack(w)]
def bc(t,mode):
    E,L,G,sel=view(t,mode,set(U)-set(CR[:CR.index(U[t])]))
    X=raw(t,mode)[4][sel]
    z=np.array([bc_extra(U[t],x,mode) for x in X])
    v=E,np.column_stack([L,np.pad(z,((0,len(E)-len(X)),(0,0)))]),G,sel
    if t==1:v=addx(v,t,mode)
    return v
if __name__=="__main__":
    result=[]
    for t,mode in [(1,"delta"),(1,"full"),(11,"")]:
        v=bc(t,mode)
        val,w=opt(v)
        print("bc",t,mode,v[0].shape,val,flush=True)
        result.append([t,mode,w])
    (here/"rezultati/bc.json").write_text(json.dumps(result,separators=(',',':'))+"\n")
    possibility=[14,3,5,8,7,4]
    mask=selected(possibility)
    out=[]
    for j in possibility:
        v=addx(reduce_v(model("full",-1,j),mask),0,"full")
        val,w=opt(v)
        print("x",j,val,flush=True)
        out.append([j,w])
    (here/"rezultati/restrict.json").write_text(json.dumps(out,separators=(',',':'))+"\n")
