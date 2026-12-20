"""Orbitno štetje za nesingularne simetrične forme. Brez numeričnih knjižnic."""
from geometry import (V,E,enc,ADD,NEG,PAIRS,check,gram,image,symmetries,
                      orth_size,inverse,prod)
from itertools import product

def trits(b):
    return tuple(V[b[i]][i] for i in range(6))+tuple(V[b[i]][j] for i,j in PAIRS)

def code(b):
    n=0
    for v in trits(b):
        n=3*n+v
    return n

def decode(n):
    check(0<=n<3**21)
    a=[[0]*6 for i in range(6)]
    for i,j in reversed([(i,i) for i in range(6)]+PAIRS):
        n,v=divmod(n,3)
        a[i][j]=a[j][i]=v
    return tuple(map(enc,a))

def root(b):
    """Vrni t z b=t t^T po ortogonalizaciji. Dvojici norm 2 združi."""
    act=image(b)
    from geometry import DOT
    rows=list(E)
    one,two=[],[]
    def val(v):
        return DOT[act[v]][v]
    while rows:
        pivot=next((x for x in rows if val(x)),None)
        if pivot is None:
            # Pri samih ničelnih normah vzemi par z neničelnim mešanim členom.
            pair=next(((x,y) for x in rows for y in rows if DOT[act[x]][y]),None)
            check(pair is not None, "degenerirana forma")
            x,y=pair
            pivot=ADD[x][y]
            rows[rows.index(x)]=pivot
        rows.remove(pivot)
        n=val(pivot)
        (one if n==1 else two).append(pivot)
        sub=(0,NEG[pivot],pivot)
        rows=[ADD[y][sub[n*DOT[act[pivot]][y]%3]] for y in rows]
    check(not len(two)%2)
    for x,y in zip(two[::2],two[1::2]):
        one.extend([ADD[x][y],ADD[x][NEG[y]]])
    t=inverse(tuple(one))
    check(gram(t)==b)
    return t

def tables(frames,perms,signs):
    # Za vse okvirje h hkrati izračunaj zgornji trikotnik h b h^T.
    # Koeficiente zmanjšaj mod 3, zloži po enega v bajt.
    rows=[]
    for h in frames:
        for i,j in [(i,i) for i in range(6)]+PAIRS:
            u,v=V[h[i]],V[h[j]]
            rows.append([x*y%3 for x,y in zip(u,v)]+
                        [(u[a]*v[c]+u[c]*v[a])%3 for a,c in PAIRS])
    check(len(rows)==42*21)
    cols=[int.from_bytes(bytes(c),'little') for c in zip(*rows)]
    blocks=[]
    for i in range(0,21,7):
        blocks.append([sum(x*y for x,y in zip(v,cols[i:i+7]))
                       for v in product(range(3),repeat=7)])
    rem=bytes(i%3 for i in range(256))
    flips=[sum((s[i]!=s[j])<<r for r,(i,j) in enumerate(PAIRS))
           for s in signs if s[-1]==1]
    trans=[]
    for p in perms:
        bits=[PAIRS.index(tuple(sorted((p[i],p[j])))) for i,j in PAIRS]
        trans.append(bits)
    diag={}
    for d in product(range(3),repeat=6):
        opt=max(tuple(k*d[i]%3 for i in p) for p in perms for k in (1,2))
        options=[(bits,k) for bits,p in zip(trans,perms) for k in (1,2)
                 if tuple(k*d[i]%3 for i in p)==opt]
        diag[bytes(d)]=(bytes(opt),options)
    return blocks,rem,diag,flips

def stabilizer(n,tab):
    # največji zapis po leksikografskem vrstnem redu (diagonala, nosilec, dvojke)
    blocks,rem,diag,flips=tab
    a,i=divmod(n,2187)
    k,j=divmod(a,2187)
    w=blocks[0][k]+blocks[1][j]+blocks[2][i]
    rows=w.to_bytes(42*21,'little').translate(rem)
    d=rows[:6]
    m=sum((x!=0)<<l for l,x in enumerate(rows[6:21]))
    s=sum((x==2)<<l for l,x in enumerate(rows[6:21]))
    count=0
    for start in range(0,len(rows),21):
        u,choices=diag[rows[start:start+6]]
        if u>d:
            return 0
        if u<d:
            continue
        off=rows[start+6:start+21]
        for bits,k in choices:
            mask=sum(bool(off[x])<<l for l,x in enumerate(bits))
            if mask>m:
                return 0
            if mask==m:
                two=sum((off[x]!=0 and off[x]!=k)<<l for l,x in enumerate(bits))
                for f in flips:
                    z=two^(f&m)
                    if z>s:
                        return 0
                    count+=int(z==s)
    return count*2

def certify(ns):
    tab=tables(*symmetries())
    check(ns==sorted(set(ns)))
    total=0
    for n in ns:
        b=decode(n)
        root(b)
        s=stabilizer(n,tab)
        check(s>0 and (2*80640)%s==0, "nekánonična forma")
        total+=2*80640//s
    gl=prod(729-3**i for i in range(6))
    check(total*orth_size()==gl, "nepopoln seznam orbit")
    return total

if __name__=='__main__':
    from pathlib import Path
    ns=list(map(int,Path(__file__).with_name('oblike.txt').read_text().split()))
    print(len(ns),certify(ns))
