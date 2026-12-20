"""Celoštevilsko štetje incidenc. Vse smeri štejemo enkrat."""
import time
def profiles(n):
    for a in range((n+2)//3,46):
        for b in range((n-a+1)//2,a+1):
            c=n-a-b
            e=a*a+b*b+c*c-a*b-b*c-a*c
            z=(3*a-n)*(3*b-n)*(n-3*c)//2
            yield a,b,c,e,z

def dp(n,t,d,score):
    types={}
    for a,b,c,e,z in profiles(n):
        g=score(a,b,c,e,z)
        if g<=0:continue
        assert a>=t
        k=1+int(b>=t)
        l=a+(k-1)*b
        types[k,l]=max(types.get((k,l),(0,0,0)),(g,a,b))
    # If m>0 then s >= t*m and s^2/n <= s+(d-1)m(m-1).
    # In particular the following loop is bounded when t^2 > n(d-1).
    assert t*t>n*(d-1)
    Q={(0,0,0):0}
    for (k,l),(g,a,b) in sorted(types.items(),key=lambda z:z[1],reverse=True):
        for (m,s,w),v in list(Q.items()):
            while True:
                m+=k;s+=l;w+=k*(k-1);v+=g
                j,r=divmod(s,n)
                if n*j*(j-1)+2*j*r > (d-1)*(m*(m-1)-w):break
                key=(m,s,w)
                if Q.get(key,-1)<v:Q[key]=v
    return max(Q.values()),len(Q),len(types)

def test(n,t,d):
    E=n*(729-n)//2;Z=n*(n*n-729)//2
    R=max((z*1000000//e for a,b,c,e,z in profiles(n) if a<t and e))
    k=3*(t-1)-n
    assert k*1000000==R
    g=lambda a,b,c,e,z:z-k*e
    G=Z-k*E
    if G<=0:return None
    ub,states,groups=dp(n,t,d,g)
    return (n,t,d,E,Z,k,G,ub,G-ub,states,groups)
if __name__=='__main__':
    print('n threshold d sum_e sum_z k G ub gap states groups sec')
    for n in range(109,103,-1):
        for t in range(44,40,-1):
            for d in range(18,15,-1):
                if t*t <= (d-1)*n:continue
                t0=time.perf_counter()
                row=test(n,t,d)
                if row:print(*row,'%.6f'%(time.perf_counter()-t0),flush=True)
