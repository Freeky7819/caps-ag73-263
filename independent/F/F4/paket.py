"""Ustvari dva arhiva in preveri vsebino obeh. Izvedi iz mape F4."""
from pathlib import Path
import hashlib, re, os, zipfile
base=Path(__file__).resolve().parent
os.chdir(base)
if not __debug__:raise RuntimeError('Assertions required')
def digest(f):
    m=hashlib.sha256()
    with f.open('rb') as p:
        for chunk in iter(lambda:p.read(1024*1024),b''):m.update(chunk)
    return m.hexdigest()
manifest=Path('SEZNAM.txt')
table=Path('rezultati/jedra16.txt')
data=[p for p in Path('.').iterdir() if p.is_file() and p.suffix!='.zip' and p!=manifest]
data+=[p for d in ('vir5','rezultati') for p in Path(d).iterdir() if p.is_file()]
data.sort(key=lambda f:f.as_posix())
assert table in data and table.stat().st_size==298361227
assert digest(table)=='02135c2b757416319e091edb63db4ee2126d1f413355e725beeb50de316a0594'
md=Path("README.md").read_text(encoding="utf-8-sig")
links=re.findall(r'\]\(([^)]+)\)',md)
for z in links:
    if z.startswith("https://"):continue
    assert Path(z)==manifest or Path(z).is_dir() or Path(z) in data,z
print('links checked',len(links))
manifest.write_text('SHA256  bytes  file\n'+''.join(f'{digest(f)}  {f.stat().st_size}  {f.as_posix()}\n' for f in data),encoding='utf-8')
data.append(manifest)
for name,full in [('F4-koda-in-izpisi.zip',False),('F4-vse.zip',True)]:
    group=[f for f in data if full or f!=table]
    with zipfile.ZipFile(name,'w',compression=zipfile.ZIP_DEFLATED,compresslevel=5) as zipf:
        for f in group:zipf.write(f,'F4/'+f.as_posix())
    with zipfile.ZipFile(name) as zipf:
        assert zipf.namelist()==['F4/'+f.as_posix() for f in group]
        assert zipf.testzip() is None
        for f in group:assert zipf.getinfo('F4/'+f.as_posix()).file_size==f.stat().st_size
    print(name,len(group),'entries',Path(name).stat().st_size,'bytes',digest(Path(name)),'OK',flush=True)

