from itertools import combinations_with_replacement
for n in (45,44,43,42,41,40,39,38,37):
    print(n, (n*n-243)/(243-n))
    for a in range((n+2)//3,21):
        p=[]
        for b in range((n-a+1)//2,a+1):
            c=n-a-b
            e=a*a+b*b+c*c-a*b-b*c-a*c
            t=(3*a-n)*(3*b-n)*(3*c-n)//2
            if (243-n)*(-t) >= (n*n-243)*e and e:
                p.append((b,c, round(-t/e,4)))
        if p: print(a,p)

