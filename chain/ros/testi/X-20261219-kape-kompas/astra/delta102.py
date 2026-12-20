"""Izločitev (45,42,15) z izjemnim srednjim slojem Δ."""
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from face import faces,P0,DELTA,check,tables,product
from meja import fits5

def poss(t,y):
    # Nivoje tretje vrstice gledamo v vrstnem redu 0,−1,−2.
    return tuple(min(max(k for k in range(21) if t[j]+y[(i-j)%3]+k<=45
                   and fits5((t[j],y[(i-j)%3],k),''))
           for j in range(3)) for i in range(3))

def run():
    check(any(tuple(map(len,F))==(20,16,6) for F in faces(DELTA)))
    cap=0
    count=0
    for F in faces(P0):
        t=tuple(map(len,F))
        bounds={poss(t,y) for y in [(20,16,6),(20,6,16)]}
        if max(map(sum,bounds))<15:
            cap=max(cap,max(map(sum,bounds)))
            continue
        for s in tables():
            holes=[]
            for row in F:
                mask=(1<<81)-1
                for x in row:mask&=~s[x]
                holes.append(mask.bit_count())
            cap=max(cap,max(sum(min(k,h) for k,h in zip(z,holes)) for z in bounds))
            count+=1
    print('Ob 45 in Δ, pregledanih leg',count,'tretji sloj do',cap)
    check(cap<15)

if __name__=='__main__':run()
