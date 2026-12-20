from neighbors import *
active=sorted(active)
from itertools import combinations_with_replacement
def trial():
    v=build(11,"",active)
    E,L,G,f=v
    n=int(f.sum())
    z=raw(11,"")[3][f]
    banks=raw(11,"")[6]
    lookup=np.array([[p in hist()[41][j] for p in banks[0]] for j in active])
    H=np.array([G[:,1]-15*E[:,0],G[:,11]-14*E[:,0],G[:,[1,11]].sum(axis=1)-47*E[:,0],G[:,crit].sum(axis=1)-63*E[:,0],G[:,wide].sum(axis=1)-64*E[:,0]])
    L=np.column_stack([L,H.T])
    memo=[]
    for i,j in combinations_with_replacement(range(len(active)),2):
        hit=lookup[i,z[:,0]]&lookup[j,z[:,1]]
        keep=np.r_[hit,np.arange(2*len(active))==i]
        keep[n+len(active)+j]=True
        t=(E[keep],L[keep],G[keep],None)
        try:
            val,w=dual(t,[])
        except ValueError:
            val,w=-1,None
        print("pair",active[i],active[j],round(val,3),flush=True)
        if val>1:
            memo.append([active[i],active[j],pack(w)])
    (here/"rezultati/pairsC.json").write_text(json.dumps(memo,separators=(',',':'))+"\n")
if __name__=="__main__":trial()
