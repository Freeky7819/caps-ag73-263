# Samostojno preverjanje z navadnim Pythonom 3.
from itertools import product
from collections import Counter
from time import perf_counter

def preveri(ok):
    if not ok:
        raise ArithmeticError('napaka')

start = perf_counter()
V = list(product(range(3), repeat=6))
# Elementi so zapisani v bazi tri, najpomembnejsa stevka prva.
H = [1,580,451,576,331,589,317,2,431,632,423,653,422,523,3,281,628,278,
268,308,217,6,559,437,544,500,532,110,247,136,509,641,289,103,249,494,
191,259,442,551,179,489,144,38,612,515,553,606,198,207,73,468,298,296,
483,153,112,676,728,264,458,230,235,224,380,364,501,634,133,119,619,85,
358,187,45,302,389,473,170,707,95,63,520,694,143,160,446,572,166,605,
105,193,203,646,412,89,478,174,593,338,25,274,463,318,131,418,673,14,
548,602,528,232]
H = {V[x] for x in H}
z = V[0]
preveri(len(H)==112 and z not in H)
def third(x,y):
    return tuple((-i-j)%3 for i,j in zip(x,y))
preveri(all(third(x,y) not in H for x in H for y in H if x!=y))
preveri(all(third(x,z) in H for x in H))
print('H',len(H),'kapa, simetricna glede na 0')
def dot(u,x):
    return sum(i*j for i,j in zip(u,x))%3
normals = [u for u in V if u<third(z,u)]
def profile(u):
    v = Counter(dot(u,x) for x in H)
    return tuple(v[i] for i in range(3))
freq=Counter(profile(u) for u in normals)
print('profili',sorted(freq.items()))
preveri(freq=={(22,45,45):56,(40,36,36):308})
S = [u for u in normals if profile(u)[0]==22]
P = {x:[dot(u,x) for u in S] for x in V}
F = set(V)-H-{z}
def gram(x,y):
    return sum((a==b)+(a==b==0) for a,b in zip(P[x],P[y]))
for X,t in ((H,11),(F,20)):
    C=Counter(P[x].count(0) for x in X)
    print('nicelni sloji',len(X),C)
    preveri(C=={t:len(X)})
preveri(all(gram(x,x)==67 for x in H))
preveri(all(gram(x,x)==76 for x in F))
preveri(all(gram(x,y)==22 for x in H for y in H if x!=y))
c=Counter(gram(x,y) for x in H for y in F)
print('g na H x F', sorted(c.items()))
preveri(min(c)>=13 and max(c)<=25)
print('OK, s',perf_counter()-start)

signed = set(S) | {third(z,u) for u in S}
preveri(len(signed)==112)
preveri(all(third(x,y) not in signed for x in signed for y in signed if x!=y))
preveri(all(sum(dot(x,u)==dot(x,v)==0 for x in H)==4 for u in S for v in S if u!=v))
preveri(all(sum(third(x,y) in H for y in H)==(1 if x in H else 20) for x in V if x!=z))
print('Dualna kapa, preseki nicelnih slojev in stevila parov OK, s',perf_counter()-start)
