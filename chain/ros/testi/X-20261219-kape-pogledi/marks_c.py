from ctag import *
from neighbors import *
def marked(i,j,zero):
    v=ctag(i,j,zero)
    valid=set().union(*(hist()[41][k] for k in active))
    good=np.ones(len(raw(11,"")[4]),bool)
    for k in np.flatnonzero(v[3]):
        good[k]=kept(raw(11,"")[4][k],valid)
    E,L,G,_=reduce_v(v,good) if not zero else v
    H=np.array([G[:,1]-15*E[:,0],G[:,11]-14*E[:,0],G[:,[1,11]].sum(axis=1)-47*E[:,0],G[:,crit].sum(axis=1)-63*E[:,0],G[:,wide].sum(axis=1)-64*E[:,0]])
    return E,np.column_stack([L,H.T]),G,_
def leftpairs():
    banned={(i,j) for i,j,w in json.loads((here/"rezultati/pairsC.json").read_text())}
    return [(i,j) for i in sorted(active) for j in sorted(active) if i<=j and (i,j) not in banned]
if __name__=="__main__":
    results=[]
    for i,j in leftpairs():
        for z in [True,False]:
            v=marked(i,j,z)
            val,w=dual(v,[])
            print("pair",i,j,z,val,flush=True)
            if val>1:
                results.append([i,j,z,pack(w)])
    (here/"rezultati/markedC.json").write_text(json.dumps(results,separators=(',',':'))+"\n")
