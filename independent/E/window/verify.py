from collections import Counter
exec(open('holes.py').read().split('A=read')[0])
A=read('g45')[0]
def check(a,b):
    f=Counter(l(i,j) for i in a for j in b)
    h=[i for i in range(243) if not f[i]]
    X=a+[i+243 for i in b]+[i+486 for i in h]
    print('multiplicities',sorted(Counter(f.values()).items()),'holes',h)
    bad=next(([i,j,l(i,j)] for i in X for j in X if i<j and l(i,j) in X),None)
    print('size',len(X),'forbidden',bad)
    if bad is None and len(X)==112:
        print('112',X)
        return True
    return False
for file in ['fp8','fp11','ff']:
    for b in read(file):
        if file=='ff':
            assert not check(read('g42')[0],b)
        elif not check(A,b):
            assert file=='fp8'
            # refine the coarse bound by allowing every choice of deleted points
            f=[[(i,j) for i in range(45) for j in range(45) if l(A[i],b[j])==k] for k in range(243)]
            for s in range(4):
                for t in range(4):
                    m=sum(len(row)<=s+t for row in f)
                    print('deletions',s,t,'candidate holes',m,'required',8+s+t)
                    if m>=8+s+t:print('needs refinement')
        else:assert min(Counter(l(i,j) for i in A for j in b).values())>7

