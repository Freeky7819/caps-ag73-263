"""F5. Full replay in zagon/ from the catalogue. Standard Python and C++17/OpenMP."""
from pathlib import Path
import sys,os,shutil,subprocess
from time import perf_counter
sys.dont_write_bytecode=True
from kontrola import jobs
if not __debug__:raise RuntimeError('Assertions required')
base=Path(__file__).resolve().parent
os.chdir(base)
if sys.argv[1:]==['--pregled']:
    from kontrola import main
    main()
    sys.exit(0)
if sys.argv[1:]:raise SystemExit('python ponovi.py [--pregled]')
w=base/'zagon'
if w.exists():raise SystemExit('Uporabi novo kopijo mape F5 brez starega imenika zagon.')
w.mkdir()
for name in ['build','tmp','rezultati']:(w/name).mkdir()
for pat in ['*.cpp','*.cmd','*.hpp','kontrola.py']:
    for path in base.glob(pat):shutil.copyfile(path,w/path.name)
shutil.copytree(base/'lema16',w/'lema16')
r=w/'rezultati'
shutil.copyfile(base/'rezultati'/'katalog.txt',r/'katalog.txt')
os.chdir(w)
os.environ.update(TEMP=str(w/'tmp'),TMP=str(w/'tmp'),TMPDIR=str(w/'tmp'),PYTHONDONTWRITEBYTECODE='1')
os.environ.setdefault('OMP_NUM_THREADS','12')
def run(log,*cmd):
    print(log,*cmd,flush=True)
    t=perf_counter()
    with (r/(log+'.log')).open('wb') as out,(r/(log+'.err')).open('wb') as err:
        subprocess.run(cmd,stdout=out,stderr=err,check=True)
    print(log,'OK',perf_counter()-t,flush=True)
def exe(n):return str(w/'build'/(n+('.exe' if os.name=='nt' else '')))
for n in ('priprava','nadzor','f5','hitro','most'):
    if os.name=='nt':run('prevod_'+n,'cmd.exe','/d','/c','prevedi.cmd',n)
    else:run('prevod_'+n,'g++','-std=c++17','-O3','-march=native','-fopenmp',n+'.cpp','-o',exe(n))
run('priprava',exe('priprava'))
run('nadzor',exe('nadzor'))
run('vhodi',sys.executable,'kontrola.py','--vhodi')
for tag,lo,hi,name in jobs:
    run(tag,exe(name),str(lo),str(hi),'1','0',tag)
run('most',exe('most'))
# Rerun the previously proven restricted lemma on the 294 large classes only.
run('lema_ponovitev',sys.executable,str(w/'lema16'/'ponovi.py'))
# Compare all previously recorded counts (times and paths may differ).
a=(r/'lema_ponovitev.log').read_text(encoding='utf-8',errors='replace').splitlines()
b=(w/'lema16'/'rezultati'/'v_103_103_41_16.log').read_text().splitlines()
def key(l):
    if l.startswith('D '):return l.split(' t ')[0]
    if l.startswith('END '):return l.split(' sec ')[0]
    if l.startswith(('PAIRS ','STATS ','LEAF ','N ')):return l
assert [key(l) for l in a if key(l)]==[key(l) for l in b if key(l)]
run('kontrola',sys.executable,'kontrola.py')
print((r/'kontrola.log').read_text())

