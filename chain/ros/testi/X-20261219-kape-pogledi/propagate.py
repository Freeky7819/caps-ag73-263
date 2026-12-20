from marks_c import *
def remaining():
    banned={tuple(r[:3]) for r in json.loads((here/"rezultati/markedC.json").read_text())}
    return [(i,j,z) for i,j in leftpairs() for z in [True,False] if (i,j,z) not in banned]

def good_c(X,options):
    H=hist()[41]
    for lines in others(X):
        if sorted3(map(sum,lines))!=U[11]:
            continue
        x,y,z=sorted(lines,key=sum,reverse=True)
        a,b=sorted3(x),sorted3(y)
        s=(x[2]-x[1]+y[2]-y[1]+z[1]-z[2])%3
        if not any((not zero or s==0) and ((a in H[i] and b in H[j]) or (b in H[i] and a in H[j]))
                   for i,j,zero in options):
            return False
    return True
def mask_for(t,mode,opts):
    return np.array([good_c(x,opts) for x in raw(t,mode)[4].tolist()])
if __name__=="__main__":
    opts=remaining()
    print("left",opts,flush=True)
    records=[]
    while opts:
        r=[]
        m=mask_for(11,"",opts)
        for i,j,z in opts:
            v=reduce_v(marked(i,j,z),m)
            val,w=opt(v)
            print("after",i,j,z,val,flush=True)
            if val[0] is not None:r.append((i,j,z))
            records.append([i,j,z,w])
        if r==opts:break
        opts=r
    if opts:
        for mode in ("full","delta"):
            v=reduce_v(bc(1,mode),mask_for(1,mode,opts))
            val,w=opt(v)
            print("after B",mode,val,flush=True)
            records.append([mode,w])
    (here/"rezultati/propagate.json").write_text(json.dumps(records,separators=(',',':'))+"\n")
