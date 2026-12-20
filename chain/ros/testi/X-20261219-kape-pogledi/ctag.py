from search42 import *
@lru_cache(None)
def cdata():
    X=raw(11,"")[4]
    ext=np.array([bc_extra(U[11],x,"") for x in X])
    v=(-X[:,0,1]+X[:,0,2]-X[:,1,1]+X[:,1,2]+X[:,2,1]-X[:,2,2])%3
    return X,ext,v
def ctag(i,j,zero):
    X,ext,s=cdata()
    e,l,g,f=view(11,"",set(U)-{U[0]},[i,j])
    v=e,np.column_stack([l,np.pad(ext[f],((0,len(e)-sum(f)),(0,0)))]),g,f
    if zero:return reduce_v(v,s==0)
    for k,h in enumerate([i,j]):
        if h<0:continue
        labels,H,_=yhists(h)
        lut={t:i for i,t in enumerate(labels)}
        tags=[lut[column(x[k],r)] for x,r in zip(X[f],s[f])]
        v=addbank(v,tags,H)
    return v
if __name__=="__main__":
    v=ctag(-1,-1,True)
    print("C zero",dual(v,crit)[0],flush=True)
    for j in [14,3,8,7,5,4,15,2,13,1,6,10]:
        v=ctag(j,-1,False)
        print("Ctag",j,dual(v,crit)[0],flush=True)
