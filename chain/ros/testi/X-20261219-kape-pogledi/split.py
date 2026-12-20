from search42 import *

if __name__=="__main__":
    for a in [11,12]:
        for forbid in ([0,1],[0,1,12] if a==11 else [0,1,11]):
            v=view(a,"",set(U)-{U[i] for i in forbid})
            print("cd",a,forbid,opt(v)[0],flush=True)
    mask=selected([3,4,5,8,14])
    left=[]
    for j in [8,14,3,4,5]:
        for i in [2,0,1]:
            v=addx(reduce_v(model("full",i,j),mask),0,"full",i)
            val,w=opt(v)
            print("x",i,j,val,flush=True)
            left.append([i,j,w])
    (here/"rezultati/split.json").write_text(json.dumps(left,separators=(',',':'))+"\n")
