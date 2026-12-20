from itertools import combinations_with_replacement
for n in (112,105,104,103,102,101):
    print(n, (n*n-729)/(729-n))
    for a in range((n+2)//3,46):
        p=[]
        for b in range((n-a+1)//2,a+1):
            c=n-a-b
            e=a*a+b*b+c*c-a*b-b*c-a*c
            t=(3*a-n)*(3*b-n)*(3*c-n)//2
            if (729-n)*(-t) >= (n*n-729)*e and e:
                p.append((b,c, round(-t/e,4)))
        if p: print(a,p)
