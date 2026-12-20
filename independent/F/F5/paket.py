"""Preveri povezave v poročilu in vsebino končnega arhiva."""
from pathlib import Path
import hashlib,os,re,zipfile
if not __debug__:raise RuntimeError('Assertions required')
os.chdir(Path(__file__).resolve().parent)
def sha(f):return hashlib.sha256(f.read_bytes()).hexdigest()
M=Path('SEZNAM.txt')
data=[f for d in ('.','rezultati','poskus','lema16','lema16/rezultati')
      for f in Path(d).iterdir() if f.is_file() and f.suffix!='.zip' and f!=M]
data.sort(key=lambda f:f.as_posix())
links=re.findall(r'\]\(([^)]+)\)',Path('README.md').read_text(encoding="utf-8-sig"))
for x in links:
    if x.startswith('https://'):continue
    assert Path(x)==M or Path(x).is_dir() or Path(x) in data,x
print('links checked',len(links))
assert all(f.stat().st_size==0 for f in data if f.suffix=='.err' or f.name.startswith('odprti_'))
assert 'VERIFIED' in Path('rezultati/kontrola.log').read_text()
assert len(set(data))==len(data)
M.write_text('SHA256  bytes  file\n'+''.join(f'{sha(f)}  {f.stat().st_size}  {f.as_posix()}\n' for f in data),encoding='utf-8')
data.append(M)
name=Path("F5-vse.zip")
with zipfile.ZipFile(name,'w',compression=zipfile.ZIP_DEFLATED,compresslevel=6) as z:
    for f in data:z.write(f,'F5/'+f.as_posix())
with zipfile.ZipFile(name) as z:
    assert z.testzip() is None
    assert z.namelist()==['F5/'+f.as_posix() for f in data]
    for f in data:assert z.read('F5/'+f.as_posix())==f.read_bytes()
print(name,len(data),'entries',name.stat().st_size,'bytes',sha(name),'OK')

