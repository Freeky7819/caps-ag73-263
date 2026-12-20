"""Rebuild the input of the already proved conditional lemma for d>=16.
With --vhod check the input only. Otherwise also repeat the 103 search."""
from pathlib import Path
import tempfile,os,sys,shutil,subprocess,hashlib,time
if not __debug__:raise RuntimeError('Assertions required')
base=Path(__file__).resolve().parent
tmp=base.parent/'tmp';tmp.mkdir(exist_ok=True)
os.environ.update(TEMP=str(tmp),TMP=str(tmp),TMPDIR=str(tmp),PYTHONDONTWRITEBYTECODE='1')
os.environ.setdefault('OMP_NUM_THREADS','12')
w=Path(tempfile.mkdtemp(dir=tmp,prefix='lema16-'))
for pat in ('*.cpp','*.hpp','*.cmd'):
    for path in base.glob(pat):shutil.copyfile(path,w/path.name)
os.chdir(w)
Path('build').mkdir()
r=Path('rezultati');r.mkdir()
for name in ['katalog.txt','stiri.txt']:shutil.copyfile(base/r/name,r/name)
def run(*a):
    t=time.perf_counter();print(*a,flush=True)
    subprocess.run(a,check=True)
    print('OK',time.perf_counter()-t,flush=True)
def exe(n):return str(w/'build'/(n+('.exe' if os.name=='nt' else '')))
def compile_one(n):
    if os.name=='nt':run('cmd.exe','/d','/c','prevedi.cmd',n)
    else:run('g++','-std=c++17','-O3','-march=native','-fopenmp',n+'.cpp','-o',exe(n))
compile_one("jedra")
run(exe("jedra"),"16","20")
a=(r/'jedra16.txt').read_bytes().replace(b'\r\n',b'\n')
b=(base/r/'jedra16.txt').read_bytes().replace(b'\r\n',b'\n')
assert a==b
print("IDENTICAL LF",len(a),hashlib.sha256(a).hexdigest(),flush=True)
if '--vhod' not in sys.argv:
    compile_one("veriga")
    run(exe("veriga"),'103','103','41','16')
    assert (r/'odprti_103_103_41_16.txt').stat().st_size==0

