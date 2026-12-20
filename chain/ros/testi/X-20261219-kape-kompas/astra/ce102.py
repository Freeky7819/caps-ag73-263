"""Pogojna implikacija od 64 stikov v 6D do meje v 7D. Glej CE102.md."""
from pathlib import Path
import sys
from concurrent.futures import ThreadPoolExecutor

HERE=Path(__file__).resolve().parent
SENCE=HERE.parent.parent/'X-20261220-kape-zunaj'
sys.path.insert(0,str(HERE))
import meja as m
from meja import check
import skupaj102, prva264, sidro, koren, dve101, naslednji, zadnjiFG, ista, odboj

def verify(workers=1):
    check(workers>=1)
    sys.path.insert(0,str(SENCE))
    import e264, h264
    sys.path.insert(0,str(HERE))
    print('Pogojni račun. Izločitve 64 stikov pri oddaljeni 102 so ločen geometrijski vhod.',flush=True)
    skupaj102.verify(HERE/'manj102.json')
    odboj.common45()
    odboj.common36()
    ista.multiplicities()
    def step(test,*args):
        print('Pregled',test.__name__,*args,flush=True)
        old=test.ProcessPoolExecutor
        try:
            if workers==1:test.ProcessPoolExecutor=ThreadPoolExecutor
            test.verify(*args,workers)
        finally:test.ProcessPoolExecutor=old
    n=sum(e264.E)
    check(n==sum(h264.H)==264)
    C=m.critical(n,112,7,m.profiles(n,112))
    high=[q for q in C if q[0]==102]
    low=[q for q in C if q[0]<102]
    check(high==[(102,b,n-102-b) for b in (102,101,100,99)])
    check(low==[e264.E,(101,100,63),(101,99,64),h264.H])
    check(e264.C==h264.C==C)
    step(prva264)
    step(sidro)
    step(koren)
    # Ob predpostavki o 64 stikih bi bila vsaka 102 blizu.
    # SIDRO zato izključi vse štiri zgornje profile kot prve.
    print('Po izločitvi oddaljene 102 ostane',low,flush=True)
    step(dve101)
    check(e264.E==low[0] and set(e264.B)<=set(C)-set(low))
    print('Pregled E po Sencah',flush=True)
    e264.run()
    step(naslednji,100)
    step(naslednji,99)
    step(zadnjiFG)
    check(h264.H==low[-1] and set(h264.B)==set(C[:-1]))
    print('Pregled H po Sencah',flush=True)
    h264.run()
    print('Ob izključitvi vseh 64 stikov v oddaljeni 102 in drugih vhodih CE102.md je a(7) <=',n-1)

if __name__=='__main__':verify(*map(int,sys.argv[1:]))
