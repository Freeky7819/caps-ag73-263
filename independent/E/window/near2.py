from collections import Counter
exec(open('holes.py').read().split('A=read')[0])
A=read("g45")[0]
f=read("fp")[0]
print('shift',Counter(l(x,y) for x in A for y in f).most_common(1))
seen=set()
c=Counter()
for ln in open("check2"):
    k,u,v,h,*b=map(int,ln.split())
    if tuple(b) in seen:continue
    seen.add(tuple(b))
    m=Counter(l(x,y) for x in A for y in b)
    z,t=m.most_common(1)[0]
    B=[l(z,x) for x in A]
    C=set(range(243))-{l(x,y) for x in A for y in B}
    holes=set(range(243))-{l(x,y) for x in A if x!=u and x!=v for y in b}
    c[(t,len(C),len(holes),len(holes-C))]+=1
print(c)
