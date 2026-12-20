"""Cene pri 22 izbrisih. Pregled dejanskih leg opravi dalje.py."""
from math import comb
from geometry import check

def costs():
    for a,p in ((11,50),(12,40)):
        b=22-a
        q=100-p
        budget=5*(p*comb(a,3)+q*comb(b,3))
        cost=[min(p*comb(i,3)+q*comb(m-i,3)
                  for i in range(max(0,m-b),min(m,a)+1)) for m in range(13)]
        check(cost[12]==2000 and budget<=82500)
        check(all(v>=400*m-3000 for m,v in enumerate(cost[:12])))
        check(min(cost[10:])>=1000 and cost[9]>=640 and cost[8]>=400)
        if a==12:check(budget<41*cost[12])
        else:
            # 41 dragih vsot bi pustilo v 110 parih izbrisanih točk
            # prostora za največ 30 manjkajočih incidenc.
            cap=5*comb(11,3)*2
            left=cap-41*40
            check(left==10)
            delta={i:comb(i,3)+comb(12-i,3)-40 for i in range(1,12)}
            check({i:v for i,v in delta.items() if v<=left}=={5:5,6:0,7:5})
            rem=(11-2)*5%4
            unaffected=2*comb(11,2)-(left//5)*(comb(5,2)+comb(7,2))
            check(rem*unaffected>3*left)
    # L poceni, vsaka vrnitev točke pusti največ 22 poceni lukenj.
    feasible=[L for L in range(24,65)
              if 400*22*(L-22)-3000*L+2000*(64-L)<=82500]
    check(max(feasible)==38 and 1000*38+2000*26-82500==7500)
