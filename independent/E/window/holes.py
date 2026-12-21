import sys
def l(a,b):
    if not (a or b):return 0
    return (-a%3-b%3)%3+3*l(a//3,b//3)
def read(file):
    return [list(map(int,x.split())) for x in open(file)]
A=read('g'+sys.argv[1])[0]
for B in read(sys.argv[2]):
    C=sorted(set(range(243))-{l(x,y) for x in A for y in B})
    X=A+[x+243 for x in B]+[x+486 for x in C]
    print('holes',len(C),C,'full cap',all(l(x,y) not in X for x in X for y in X if x<y),len(X))
