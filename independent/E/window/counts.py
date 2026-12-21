from collections import Counter,defaultdict
d=defaultdict(Counter)
for l in open('arms'):
 x=list(map(int,l.split()))
 k,t=x[:2];r=x[t+2]
 d[k][r]+=1;d[k][40-t-r]+=1
g={}
for l in open('arms.log',encoding='utf-8-sig'):
 if not l.startswith('id'):continue
 a=l.split();g[int(a[1])]=(int(a[3]),int(a[5]))
for line in open('grids'):
 a,b,c,e=map(int,line.split()[1:])
 x=[d[i][b]*d[i][c]*u for i,(t,u) in g.items() if t==a]
 print(line.strip(),sum(x),max(x))
