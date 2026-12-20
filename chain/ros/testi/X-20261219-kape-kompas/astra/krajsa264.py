"""Za 264 brez STO_ENA §4 v 7D in brez OD98 §§4–5. Glej KRAJSA264.md."""
from pathlib import Path
import json
import sys
from concurrent.futures import ProcessPoolExecutor

ROOT=Path(__file__).resolve().parent
sys.path.insert(0,str(ROOT))
import ista,vrh265,mnozica,forma102
from mnozica import K,v,check

def echo(X,extra):
    # ISTA brez posebnega pravila pri 101, kadar je manjši veliki sloj 40.
    x,y,z=X
    for i in (0,1):
        a,b=x[i],x[1-i]
        if a<37+extra:continue
        for A,B in ((y,z),(z,y)):
            for j,r in enumerate(A):
                if r<=23:continue
                u=B[(-i-j)%3]
                if u>23 or (a+r+u==101 and min(a,r)==40):continue
                e=ista.cost(a,r,u)
                if e is None or a<37+extra+e:continue
                d=90-b-r+extra+e
                if d<=9 and B[(i-1-j)%3]>d:return False
    return True

def read(key):
    return json.loads((ROOT/(key+'.json')).read_text('ascii'))

def table(key,changes):
    rows=read(key)
    if key=='mnozica':rows=rows['all']
    counts,changed=changes[key]
    used=set()
    for j,k,w,f in changed:
        check(j not in used and 0<=j<len(rows) and rows[j][7] in ('echo','four'))
        check(k in ('core+','hist+','near','sub+'))
        rows[j][3],rows[j][5],rows[j][6]=k,w,f
        used.add(j)
    check([j for j,n in counts]==[j for j,r in enumerate(rows) if r[7] in ('echo','four')])
    for j,n in counts:rows[j][8]=n
    return rows

def tasks():
    data=read('krajsa264')
    bad,C=v.init(265)
    P=v.m.profiles(265,112)
    big={q for q in C if q[0]>=103}
    both={q for q in P if q[1]>=103}
    check(both<=big and [q for q in C if q[0]==102]==K)
    for key in ('ista','mnozica','vrh265'):
        rows=table(key,data)
        bad=both.copy() if key=='ista' else big.copy()
        order=C if key=='ista' else K[1:] if key=='mnozica' else P
        j=0
        for t in order:
            if key=='ista' and t[0]<102:continue
            if key=='vrh265' and t[0]<=103:continue
            if t in bad:continue
            for k in v.modes(t):
                row=rows[j]
                check(tuple(row[0])==t and row[1]==k and row[2]=='any')
                check(row[7] in ('none','echo') or (row[7]=='four' and key=='vrh265' and t[0]==104))
                check(row[3]!='sub+' or key=='vrh265')
                yield key,j,row,bad.copy()
                j+=1
            if key!='mnozica':bad.add(t)
        check(j==len(rows))

def job(args):
    key,j,row,bad=args
    bonus=None
    if row[3]=='sub+':
        bonus=vrh265.restore(row[0][0],row[6])
        row[3],row[6]='core+',[]
    four=row[7]=='four'
    if four:row[7]='echo'
    return v.calculate(row,bad,npoints=265,echo=echo,addon=bonus,gridtest=vrh265.test if four else None)

def early(workers):
    v.m.regime(False,True)
    ista.multiplicities()
    items=list(tasks())
    def collect(ans):
        for (key,j,row,bad),r in zip(items,ans,strict=True):
            print(key,j,tuple(row[0]),row[1],*r,flush=True)
    if workers==1:collect(map(job,items))
    else:
        with ProcessPoolExecutor(workers,initializer=v.m.regime,initargs=(False,True)) as pool:
            collect(pool.map(job,items))
    print('Vej',len(items),'z omejitvijo 40 pri oddaljeni 101.',flush=True)

def late():
    v.m.regime(False,True)
    P=v.m.profiles(265,112)
    C=v.m.critical(265,112,7,P)
    high={q for q in C if q[0]>=103}
    T,U,V,W=K
    check([q for q in C if q[0]==102]==K)
    for letter,row in zip('MS',read('mnozica')['1'][-2:],strict=True):
        check(tuple(row[0])==W and row[1]==letter)
        print('W',letter,*mnozica.evaluate((row,high|set(K[:3]),1))[:2],flush=True)
    common=high|{q for q in P if q[0]>103}
    prices=read('forma102')
    for t,b in ((V,'M'),(U,'M'),(U,'B')):
        row,=[r for r in prices if r[:4]==[list(t),b,5,None]]
        print('Bližina',t,b,*forma102.job((row,common|{q for q in K if q>t}))[:2],flush=True)

def verify(workers):
    import kratek103,odboj,prag101,skupniUV,meja264
    check(workers>=1)
    kratek103.verify()
    odboj.common45()
    odboj.common36()
    prag101.verify(workers)
    early(workers)
    late()
    skupniUV.verify()
    size=meja264.verify_t()
    check(size==sum(K[0])==265)
    print('Ob vhodih v KRAJSA264.md je a(7) <=',size-1)

if __name__=='__main__':verify(int(sys.argv[1]) if len(sys.argv)>1 else 1)
