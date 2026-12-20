"""Reproduce the main proof in a fresh subdirectory. Does not launch the long residual search."""
from pathlib import Path
import subprocess as sp
import shutil, os, sys
root=Path(__file__).resolve().parent
os.chdir(root)
dst=Path('zagon')
if dst.exists():raise SystemExit('Za ponovitev uporabi novo kopijo mape brez podmape zagon.')
dst.mkdir()
for pat in ['*.cpp','*.hpp','*.cmd','*.py']:
    for x in Path('.').glob(pat):shutil.copy2(x,dst/x.name)
(dst/'rezultati').mkdir()
for x in ['dual.json','dual102.json']:shutil.copy2(Path('rezultati')/x,dst/'rezultati'/x)
os.chdir(dst)
Path('build').mkdir()
os.environ.setdefault('OMP_NUM_THREADS','8')
def exe(n):return str((Path('build')/(n+'.exe' if os.name=='nt' else n)).resolve())
def compile_one(n):
    if os.name=='nt':sp.run([str(Path('prevedi.cmd').resolve()),n],check=True)
    else:sp.run([os.environ.get('CXX','g++'),'-O3','-march=native','-std=c++17','-fopenmp',n+'.cpp','-o',exe(n)],check=True)
def run(log,*cmd):
    print(log,*cmd,flush=True)
    with open('rezultati/'+log+'.log','wb') as f:sp.run(cmd,stdout=f,check=True)
    print(Path('rezultati/'+log+'.log').read_text().splitlines()[-1],flush=True)
for p in ('stiri','visoki','petb','pet','vzorci','jedra','spoji','blizu','oddaljena'):compile_one(p)
run('stiri',exe('stiri'))
run('visoki',exe('visoki'))
run('pet_40_2_165',exe('petb'),'40','2','165')
run('pet_40_165_913',exe('pet'),'40','165','913')
run('vzorci',exe('vzorci'),'rezultati/visoki.txt','rezultati/pet_40_2_165.txt','rezultati/pet_40_165_913.txt')
# Check equality up to affine maps, then use the archived orientation for
# identical work partitioning across platforms.
assert sum(1 for _ in open('rezultati/katalog.txt'))==6620
shutil.copy2('rezultati/katalog.txt','rezultati/novi_katalog.txt')
run('unija',exe('vzorci'),str(root/'rezultati'/'katalog.txt'),'rezultati/novi_katalog.txt')
assert sum(1 for _ in open('rezultati/katalog.txt'))==6620
shutil.copy2(root/'rezultati'/'katalog.txt','rezultati/katalog.txt')
run('preveri',sys.executable,'dokaz.py')
run('preveri102',sys.executable,'dokaz102.py')
run('jedra16',exe('jedra'),'16','20')
for p,n,l in [('spoji','104','spoj104'),('blizu','103','spoj103'),('oddaljena','102','spoj102_41')]:
    run(l,exe(p),n,'41','1','0','2668',l)
    assert Path('rezultati/'+l+'.txt').stat().st_size==0
run('kontrola',sys.executable,'kontrola.py')
