from search42 import *
def narrow_mask(pairs):
    H=hist()
    good={(p,q) for i,j in pairs for p in H[42][i] for q in H[41][j]}
    return np.array([all((sorted3(W[0]),sorted3(W[1])) in good for W in variants(X)) for X in raw(0,"full")[4]])
if __name__=="__main__":
    pairs=[(1,14),(2,8)]
    mask=narrow_mask(pairs)
    final=[]
    for i,j in pairs:
        v=addx(reduce_v(model("full",i,j),mask),0,"full",i)
        val,w=opt(v)
        print("narrow",i,j,val,len(w),flush=True)
        final.append([i,j,w])
    (here/"rezultati/narrow.json").write_text(json.dumps(final,separators=(',',':'))+"\n")
