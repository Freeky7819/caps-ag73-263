from pathlib import Path
import zipfile,hashlib
files=[p for p in Path('.').iterdir() if p.is_file() and p.suffix not in ('.exe','.obj','.zip') and p.name not in ('install.log','t.cpp','SHA256SUMS')]
with open("SHA256SUMS","w",encoding='ascii',newline='\n') as f:
    for p in sorted(files):
        h=hashlib.sha256()
        with p.open('rb') as r:
            while b:=r.read(1048576):h.update(b)
        print(h.hexdigest(),"",p.name,file=f)
files.append(Path("SHA256SUMS"))
for name,fs in [('Kape-E1-E2-E3.zip',files),('E2-streznik.zip',[Path(n) for n in 'sweep.cpp fast.h base.h run_server.py g45 g40 extra40 NAVODILA.md Porocilo.md sweep.log'.split()])]:
    with zipfile.ZipFile(name,'w',compression=zipfile.ZIP_DEFLATED,compresslevel=3) as z:
        for p in fs:z.write(p,p.name)
    with zipfile.ZipFile(name) as z:
        print(name,len(z.namelist()),Path(name).stat().st_size,"bad",z.testzip())
