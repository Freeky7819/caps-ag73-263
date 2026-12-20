"""Pretvorba številske priloge [F]. Ne zaganja Jave ali formul iz preglednic."""
import hashlib
import io
import re
import tarfile
import zipfile
import xml.etree.ElementTree as ET
from functools import lru_cache
from itertools import permutations
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from stars import check

def table(blob):
    with zipfile.ZipFile(io.BytesIO(blob)) as book:
        def xml(path):
            return ET.fromstring(book.read('xl/'+path+'.xml'))
        strings=[''.join(v.itertext()) for v in xml('sharedStrings')]
        refs={e.get('Id'):e.get('Target') for e in ET.fromstring(book.read('xl/_rels/workbook.xml.rels'))}
        data={}
        for sheet in xml('workbook').findall('.//{*}sheet'):
            name=sheet.get('name').removeprefix('Sheet')
            ref=next(v for k,v in sheet.attrib.items() if k.endswith('}id'))
            for row in xml(refs[ref][:-4]).iterfind('.//{*}row'):
                cells={c.get('r')[0]:c.findtext('{*}v') for c in row.findall('{*}c')}
                if cells.get('B'):
                    idx=(name,cells['A'])
                    check(idx not in data)
                    data[idx]=strings[int(cells['B'])]
    return data


@lru_cache(None)
def move(kind,r,m,t,u):
    result=[]
    for i in range(27):
        a,b,c=i//9,i//3%3,i%3
        if kind=='8cu':
            p=list(permutations((a,b,c)))[r]
            a,b,c=(v*(-1 if m&k else 1) for v,k in zip(p,(4,2,1)))
        elif kind=='8sc':
            for _ in range(r):a,b,c=-c,-b,a
            if m:a,c=c,a
        else:
            check(kind in ('8sa','9General'))
            for _ in range(t):a,b=a-b+1,b+1
            for _ in range(u):a,c=a-c+1,c+1
            for _ in range(r):a,b,c=-a,b+c,c-b
            if m:c=-c
        result.append((a%3)*9+(b%3)*3+c%3)
    check(len(set(result))==27)
    return result


def diagrams(s):
    # F,G,H,I. Stolpci tečejo v bazi tri, vrstice enako.
    shapes={'+':(5,2,5),'x':(2,7,2),'|':(5,7,5),'-':(7,2,7),'.':(7,5,7),'o':(7,7,7)}
    for start in (66,284,142,155):
        page=[]
        for i in range(3 if start==66 else 9):
            row=s[start-1+i+i//3]
            if start==284:row=row.split('\t')[-1]
            row=''.join(row.split())
            if start==66:
                page.extend(''.join(format(shapes[c][j],'03b') for c in row) for j in range(3))
            else:
                check(set(row)=={'*','.'} or set(row)=={'*'})
                page.append(row.replace('*','1').replace('.','0'))
        check(len(page)==9 and all(len(r)==27 for r in page))
        yield bytes(j for j,v in enumerate(''.join(page)) if v=='0')


def read(raw):
    with tarfile.open(fileobj=io.BytesIO(raw)) as z:
        def file(key):
            matches=[t for t in z if t.isfile() and key in t.name]
            check(len(matches)==1)
            return z.extractfile(matches[0]).read()
        books={k:table(file('_'+k+'_ListOfCaps.xlsx')) for k in ('8sc','8cu','8sa','9asifsa')}
        java=file('9General_ExclPtCounts.java').decode('latin1')
        @lru_cache(None)
        def face(kind,profile,key):
            if kind!='9General':
                raw=books[kind][profile,key]
            elif ':' in key:
                raw=books['9asifsa'][profile,key.split(':')[1]]
            else:
                check((profile,key) in [('918','981F'),('918','981I'),('972','981I')])
                section=java.split('case "'+profile+'":',1)[1]
                expr=section.split('if(code.equals("'+key+'"))',1)[1]
                body=re.match(r'\s*return\s*((?:"[012,;:]+"\s*\+?\s*)+);',expr)
                raw=''.join(re.findall('"([^"]+)"',body[1]))
            result=[]
            for j,g in zip((2,0,1),raw.split(':'),strict=True):
                pts=[int(p.replace(',',''),3) for p in g.split(';') if p]
                check(all(x//27==j for x in pts))
                result.append({x%27 for x in pts})
            return result
        data=list(diagrams(file('Dim5_41_CapsFoundArguments.txt').decode('latin1').splitlines()))
        for part,count in [('180617',18523),('180716',15822)]:
            k=0
            kind=head=None
            for line in file('Dim5_41_'+part).decode('latin1').splitlines():
                if line.startswith('SetDim5Cap43_'):kind=line.split('_')[1]
                if line.startswith('3-flat point count:'):
                    head=list(map(int,re.findall(r'\d+',line.split(':',1)[1])))
                if not re.match(r'^\d+\t',line):continue
                k+=1
                fields=line.split('\t')
                t=u=0
                if kind=='9General':
                    t,u=map(int,fields[:2])
                    fields=fields[2:]
                r,m,p,i,q,j,*more=fields
                M=move(kind,int(r),int(m),t,u)
                row=face(kind,p,i)
                col=face(kind,q,j)
                check(row[0]==col[0]=={M[v] for v in row[0]})
                cells=[[set() for _ in range(3)] for _ in range(3)]
                for h in range(3):
                    cells[0][h]={M[v] for v in row[h]}
                    cells[h][0]=col[h]
                for h,f in zip((1,2,4,5),more,strict=True):
                    cells[h%3][1+h//3]={int(v) for v in f.split(',') if v}
                check([len(v) for row0 in cells for v in row0]==head)
                pts=[]
                for x in range(3):
                    for y in range(3):
                        for v in cells[x][y]:
                            check(0<=v<27)
                            pts.append((x-1)%3*81+(y-1)%3*27+v)
                check(len(pts)==41)
                data.append(bytes(sorted(pts)))
            check(k==count)
        check(all(len(x)==41 for x in data))
        return b''.join(data)


if __name__=='__main__':
    raw=Path(sys.argv[1]).read_bytes()
    print('SHA-256 vira',hashlib.sha256(raw).hexdigest())
    from tipi41 import records
    check(read(raw)==records())
    print('Priloga [F] se ujema s podatki v certifikatu.')
