exec(open("holes.py").read().split("A=read")[0])
A=read("g45")[0]
for B in read("fp8"):
    rows=[[] for i in range(243)]
    for i,x in enumerate(A):
        for j,y in enumerate(B):rows[l(x,y)].append((i,j))
    if rows.count([])>=8:continue
    short=[r for r in rows if 0<len(r)<=6]
    seen=set()
    best=[0]*7
    def dfs(a,b):
        if (a,b) in seen:return
        seen.add((a,b))
        d=len(a)+len(b)
        choices=[]
        holes=rows.count([])
        for r in short:
            t=[(x,y) for x,y in r if x not in a and y not in b]
            if not t:holes+=1
            elif len(t)<=6-d:choices.append(t)
        best[d]=max(best[d],holes)
        assert holes<8+d
        for t in choices:
            for z in range(1<<len(t)):
                if len(a)+z.bit_count()>3 or len(b)+len(t)-z.bit_count()>3:continue
                dfs(a|{x for i,(x,y) in enumerate(t) if z>>i&1},b|{y for i,(x,y) in enumerate(t) if not z>>i&1})
    dfs(frozenset(),frozenset())
    print('states',len(seen),'observed maxima',best)
