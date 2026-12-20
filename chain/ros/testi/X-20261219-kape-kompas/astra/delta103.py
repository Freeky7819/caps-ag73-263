"""Izključitev dveh rezov od 42 pri izjemi Delta, skupaj 103."""
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from face import faces,P0,DELTA,check,tables,bound,score,product
from meja import fits5

def poss(t,ds,y):
    x=[a-d for a,d in zip(t,ds)]
    # Pri tretjem sloju po vrsti opazujemo nivoje 0,-1,-2.
    z=[min(max(k for k in range(21) if x[j]+y[(i-j)%3]+k<=45
                   and fits5((x[j],y[(i-j)%3],k),''))
           for j in range(3)) for i in range(3)]
    return z,42+sum(x)+sum(z)-103

def main():
    for X in (P0,DELTA):
        for t in sorted({tuple(map(len,F)) for F in faces(X)}):
            need=set()
            for ds in product(range(4),repeat=3):
                if sum(ds)>(3 if X==P0 else 0):continue
                for y in [(20,16,6),(20,6,16)]:
                    z,ex=poss(t,ds,y)
                    if ex>=0:need.add((ds,tuple(z),ex))
            if not need:continue
            cnt=ref=bad=0
            limit=103-42-len(X)
            for F in faces(X):
                if tuple(map(len,F))!=t:continue
                for s in tables():
                    cnt+=1
                    if X==DELTA:
                        check(bound(F,s,True)<limit)
                        continue
                    if t[2]==9:
                        left=(1<<81)-1
                        for x in F[2]:left&=~s[x]
                        if left.bit_count()<min(z[2]-ex for ds,z,ex in need):continue
                    if bound(F,s,False)<limit:continue
                    ref+=1
                    r=[score(row,s,max(ds[i] for ds,z,ex in need)) for i,row in enumerate(F)]
                    if any(sum(max(0,z[i]-r[i][ds[i]]) for i in range(3))<=ex for ds,z,ex in need):
                        bad+=1
            print(t,len(need),cnt,ref,bad,flush=True)
            check(not bad)
    print('Ob izjemi Delta z 42 točkami je drugi sloj velik največ',42-1)
if __name__=='__main__':main()
