"""Neobvezno preverjanje izvora kataloga. Uporabi samo priložene datoteke."""
from pathlib import Path
import sys,os,shutil,tempfile,subprocess
from time import perf_counter
root=Path(__file__).resolve().parent
os.chdir(root)
if not __debug__:raise RuntimeError('Assertions required')
if sys.argv[1:] not in ([],['--vse']):raise SystemExit("python izvor.py [--vse]")
full='--vse' in sys.argv
(root/'tmp').mkdir(exist_ok=True)
os.environ.update(TEMP=str(root/'tmp'),TMP=str(root/'tmp'),TMPDIR=str(root/'tmp'),PYTHONDONTWRITEBYTECODE='1',OMP_NUM_THREADS='10')
w=Path(tempfile.mkdtemp(dir=root/'tmp',prefix='pet-'))
(w/'build').mkdir()
r=w/'rezultati';r.mkdir()
for name in ['prevedi.cmd','geom.hpp','vzorci.cpp']:shutil.copyfile(root/name,w/name)
for name in ['pet.cpp','petb.cpp','visoki.cpp','stiri.cpp','wide.hpp']:shutil.copyfile(root/'vir5'/name,w/name)
os.chdir(w)
def run(*a):
    t=perf_counter();print(*a,flush=True)
    subprocess.run(a,check=True)
    print('OK',perf_counter()-t,flush=True)
def exe(n):return str(w/'build'/(n+('.exe' if os.name=='nt' else '')))
def compile_one(n):
    if os.name=='nt':run('cmd.exe','/d','/c','prevedi.cmd',n)
    else:run('g++','-std=c++17','-O3','-march=native','-fopenmp',n+'.cpp','-o',exe(n))
if full:
    for n in ('stiri','visoki','petb','pet'):compile_one(n)
    run(exe('stiri'));run(exe('visoki'))
    run(exe('petb'),'40','2','165')
    run(exe('pet'),'40','165','913')
source=r if full else root/'vir5'
compile_one('vzorci')
run(exe('vzorci'),source/'visoki.txt',source/'pet_40_2_165.txt',source/'pet_40_165_913.txt')
def validate():
    assert len((r/'katalog.txt').read_text().splitlines())==6620
    for i in range(40,46):
        f='s%d.txt'%i
        assert (r/f).read_text()==(root/'rezultati'/f).read_text()
validate()
print('same ordering and coordinates', (r/'katalog.txt').read_text()==(root/'rezultati'/'katalog.txt').read_text(),flush=True)
shutil.copyfile(r/'katalog.txt',r/'prvi.txt')
run(exe('vzorci'),root/'rezultati'/'katalog.txt',r/'prvi.txt')
validate()
print('AFFINE UNION 6620 OK full_reclassification',full)

