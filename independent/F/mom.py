for n in range(99,113):
    m=729-n
    q,r=divmod(n*(n-1)//2,m)
    e=(729*n-n*n)//2
    t=(n**3-729*n)//2
    z=(729*(n+4*((m-r)*q*q+r*(q+1)**2))-n**4)//2
    print(n,e,t,t/e,z,z/e,(t/e)**2,q,r)
