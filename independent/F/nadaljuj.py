"""Run, resume and validate the remaining F3 search. Python standard library."""
import argparse,hashlib,os,re,subprocess,sys,time
from pathlib import Path
ROOT=Path(__file__).resolve().parent
os.chdir(ROOT)
EXPECTED='02135c2b757416319e091edb63db4ee2126d1f413355e725beeb50de316a0594'
TOTAL=6426093440
def digest(p):
    h=hashlib.sha256()
    with p.open('rb') as f:
        for buf in iter(lambda:f.read(2**20),b''):h.update(buf)
    return h.hexdigest()
def build():
    Path('build').mkdir(exist_ok=True)
    exe=Path('build')/('server.exe' if os.name=='nt' else 'server')
    src=[Path(p) for p in ['server.cpp','streznik.hpp','bit.hpp','geom.hpp']]
    if not exe.exists() or any(p.stat().st_mtime>exe.stat().st_mtime for p in src):
        if os.name=='nt':subprocess.run([str(ROOT/'prevedi.cmd'),'server'],check=True)
        else:subprocess.run([os.environ.get('CXX','g++'),'-O3','-march=native','-std=c++17','-fopenmp','server.cpp','-o',str(exe)],check=True)
    return str(exe.resolve())
def names(m,r):
    tag=Path('izracun')/f'm{m}_r{r}'
    return tag,tag.with_suffix('.log'),tag.with_suffix('.txt')
def valid(m,r):
    _,log,out=names(m,r)
    if not(log.exists() and out.exists()):return False
    data=log.read_text(encoding='ascii',errors='replace').splitlines()
    if not data:return False
    need=(TOTAL+m-1-r)//m
    end=f'DONE mode=0 m={m} r={r} pairs={TOTAL} checked={need} allstats {need} '
    if not data[-1].startswith(end):return False
    return sum(int(line.split()[2]) for line in data if line.startswith('id='))==need
def main():
    ap=argparse.ArgumentParser()
    ap.add_argument('--deli',type=int,default=16)
    ap.add_argument('--od',type=int,default=0)
    ap.add_argument('--do',dest='end',type=int)
    ap.add_argument('--niti',type=int,default=int(os.environ.get('OMP_NUM_THREADS',os.cpu_count() or 1)))
    ap.add_argument('--preveri',action='store_true')
    a=ap.parse_args();m=a.deli;end=m if a.end is None else a.end
    if not 0<=a.od<end<=m<=100000 or a.niti<1:ap.error('Napačen razpon ali število niti.')
    if digest(Path('rezultati/jedra16.txt'))!=EXPECTED:raise SystemExit('Drugačen vhod. Uporabi bajtno enak jedra16.txt iz paketa.')
    Path('izracun').mkdir(exist_ok=True)
    start=time.perf_counter();missing=[];count=0;bad=0;exe=None
    for r in range(a.od,end):
        tag,log,out=names(m,r)
        if not valid(m,r):
            if a.preveri:missing.append(r);continue
            if exe is None:exe=build()
            env=dict(os.environ,OMP_NUM_THREADS=str(a.niti))
            print('START',r,'/',m,'threads',a.niti,flush=True)
            with log.open('wb') as f:
                subprocess.run([exe,'0',str(m),str(r),str(tag)],stdout=f,env=env,check=True)
            if not valid(m,r):raise SystemExit('Manjka pravilen zaključek '+str(log))
        count+=(TOTAL+m-1-r)//m
        lines=sum(1 for _ in out.open('rb'));bad+=lines
        print('OK',r,log.read_text().splitlines()[-1],'unresolved',lines,flush=True)
    print('checked',count,'of',TOTAL,'unresolved',bad,'missing',missing,'elapsed',round(time.perf_counter()-start,3))
    if missing:return 2
    if bad:return 3
    if count==TOTAL:print('VSI PREOSTALI PARI POKRITI')
    else:print('DELNI PREGLED')
    return 0
if __name__=='__main__':sys.exit(main())
