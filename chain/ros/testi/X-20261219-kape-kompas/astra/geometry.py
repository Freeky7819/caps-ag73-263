"""F3^6. Vektorji so vrstice, oznaka je šestmestno število v bazi tri."""
from itertools import product, permutations, combinations
from math import prod

V = list(product(range(3), repeat=6))
E = tuple(3**i for i in reversed(range(6)))
ALL = range(len(V))
def check(b, msg="neveljaven certifikat"):
    if not b:
        raise ValueError(msg)

def enc(row):
    x = 0
    for v in row:
        x = 3*x + v%3
    return x

def neg(x):
    return enc(-i for i in V[x])

def dot(x,y):
    return sum(i*j for i,j in zip(V[x],V[y]))%3

NEG = [neg(i) for i in ALL]
P = [i for i in ALL if i < NEG[i]]
rep = [min(i,NEG[i]) for i in ALL]
ADD = [tuple(enc(a+b for a,b in zip(u,v)) for v in V) for u in V]
DOT = [bytes(dot(x,y) for y in ALL) for x in ALL]
SING = tuple(i for i in P if not DOT[i][i])
PAIRS = list(combinations(range(6),2))

def image(t):
    # i = 3^j + a smaller index
    out = [0]
    for v in reversed(t):
        plus,minus = ADD[v],ADD[NEG[v]]
        out += [plus[x] for x in out]+[minus[x] for x in out]
    return out

def transpose(t):
    return tuple(map(enc,zip(*(V[i] for i in t))))

def gram(t):
    return tuple(enc(DOT[i][j] for j in t) for i in t)

def inverse(t):
    inv = [0]*729
    for i,j in enumerate(image(t)):
        inv[j] = i
    u = tuple(inv[i] for i in E)
    check(tuple(image(t)[i] for i in u)==E, "singularna preslikava")
    return u

def hill():
    # 236 točk iz testa 03, varianta z desetimi nosilci
    tr = set("123 124 135 146 156 236 245 256 345 346".split())
    A,B,C = set(),set(),set()
    for x,v in enumerate(V):
        s = ''.join(str(i+1) for i,t in enumerate(v) if t)
        if len(s)==1:
            C.add(x)
        if len(s)==3:
            (A if s in tr else B).add(x)
        if len(s)==6 and v.count(2)%2==0:
            A.add(x)
            B.add(x)
    for X in A,B,C:
        check(all(NEG[ADD[x][y]] not in X for x,y in combinations(X,2)))
    check(not any(NEG[ADD[x][y]] in C for x in A for y in B))
    check((len(A),len(B),len(C))==(112,112,12))
    check({NEG[x] for x in A}==A)
    for v in P:
        check(sum(not DOT[v][x] for x in A)==(22 if v in A else 40))
    return frozenset(x for x in P if x in A)

M = hill()
check(M.issubset(SING) and len(M)==56)

def symmetries():
    """Levi odseki po monomskih matrikah, z neodvisno kontrolo zaprtosti."""
    perms = []
    for p in permutations(range(6)):
        a = image(tuple(E[i] for i in p))
        if {rep[a[i]] for i in M}==M:
            perms.append(p)
    signs = [s for s in product((1,2),repeat=6) if prod(s)%3==1]
    mono = [tuple(E[j]*s[i] for i,j in enumerate(p)) for p in perms for s in signs]
    check(len(mono)==1920)
    # Dodatna generatorja iz iskanja z odboji in podobnostjo.
    F = ('110000','120000','000022','000021','002200','002100')
    G = ('210012','120012','002111','001211','111100','221100')
    gens = mono + [tuple(int(x,3) for x in t) for t in (F,G)]
    actions = [image(t) for t in gens]
    for t,a in zip(gens,actions):
        check(gram(t) in (E,tuple(2*i for i in E)))
        check({rep[a[i]] for i in M}==M)
    def key(t):
        return tuple(sorted(rep[x] for x in t))
    frames = [E]
    found = {key(E)}
    for t in frames:
        for a in actions:
            u = tuple(a[x] for x in t)
            if key(u) not in found:
                found.add(key(u))
                frames.append(u)
    group = set()
    for t in frames:
        a = image(t)
        group.update(tuple(a[i] for i in h) for h in mono)
    check(len(group)==len(frames)*len(mono)==80640)
    # Preveri točne odseke, saj neurejeni predznačeni okvir sam ni dokaz.
    check(all(tuple(a[i] for i in t) in group for a in actions for t in frames))
    check(sum(gram(t)==E for t in group)==40320)
    return frames,perms,signs

def orth_size():
    # Po izbiri prve enotske vrstice ostane ista naloga v eni dimenziji manj.
    return prod(sum(sum(i*i for i in v)%3==1
                    for v in product(range(3),repeat=d)) for d in range(1,7))

def copies():
    """Na standardni kvadriki poišči dovolj slik M z odboji."""
    # koordinatne transpozicije, sprememba predznaka in odboj z normo 1
    generators = [E[:i]+(E[i+1],E[i])+E[i+2:] for i in range(5)]
    generators.append((2*E[0],)+E[1:])
    w=enc((1,1,1,1,0,0))
    generators.append(tuple(ADD[i][w] if DOT[i][w] else i for i in E))
    orbit = [M]
    seen = {M}
    actions = []
    for g in generators:
        check(gram(g)==E)
        actions.append([rep[j] for j in image(g)])
    for X in orbit:
        for a in actions:
            Y=frozenset(a[i] for i in X)
            if Y not in seen:
                orbit.append(Y)
                seen.add(Y)
    check(len(orbit)*40320==orth_size())
    return orbit
