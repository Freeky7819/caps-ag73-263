from collections import Counter
import sys
exec(open('holes.py').read().split('A=read')[0])
def holes(a,b):return set(range(81))-{l(x,y) for x in a for y in b}
def ext(a):return set(range(243))-{l(x,y) for x in a for y in a}
def analyze(x):
 t,u,v,w,z=({a%81 for a in x if a//81==i} for i in [0,1,2,3,6])
 def expand(a,b):
  f=ext(t|{x+81 for x in a}|{x+162 for x in b})
  return a|{i%81 for i in f if i//81==1},b|{i%81 for i in f if i//81==2}
 for j in range(2):
  p=[holes(v,z),holes(u,z),holes(v,w),holes(u,w)]
  a=[t,u,v,w,p[0],p[1],z,p[2],p[3]]
  b={x+i*81 for i,c in enumerate(a) for x in c}
  print(list(map(len,a)),len(b),Counter(tuple(sorted((x//81,y//81,l(x,y)//81))) for x in b for y in b if x<y<l(x,y) and l(x,y) in b))
  u,v=expand(u,v);w,z=expand(w,z)
for k in sys.argv[1:]:
 a=next(x for x in open('hard3') if x.startswith(k+' ') and int(x.split()[1])>500)
 analyze(list(map(int,a.split()[2:])))
