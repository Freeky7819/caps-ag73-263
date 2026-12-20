"""Ponovi celoten dokaz v novi podmapi. Za hiter pregled glej --pregled."""
import os,subprocess,sys,shutil
from pathlib import Path
from time import perf_counter
sys.dont_write_bytecode=True
from kontrola import jobs
root=Path(__file__).resolve().parent
os.chdir(root)
if not __debug__:raise RuntimeError("Izklopi -O")
if sys.argv[1:]==['--pregled']:
    from potrdilo import check
    from kontrola import main
    check()
    main()
    sys.exit(0)
if sys.argv[1:]:raise SystemExit('python ponovi.py [--pregled]')
w=root/'zagon'
if w.exists():raise SystemExit('Mapa zagon ze obstaja. Uporabi novo kopijo mape F4.')
w.mkdir()
for name in ['build','rezultati','tmp']:(w/name).mkdir()
for pat in ('*.cpp','*.hpp','*.cmd','*.py'):
    for path in root.glob(pat):shutil.copyfile(path,w/path.name)
r=w/'rezultati'
for name in ['dual.json','stiri.txt','katalog.txt']+['s%d.txt'%h for h in range(40,46)]:
    shutil.copyfile(root/'rezultati'/name,r/name)
os.chdir(w)
os.environ.update(TEMP=str(w/'tmp'),TMP=str(w/'tmp'),TMPDIR=str(w/'tmp'),PYTHONDONTWRITEBYTECODE='1')
win=os.name=='nt'
def run(log,*cmd):
    print(log,*cmd,flush=True)
    t=perf_counter()
    with (r/(log+'.log')).open('wb') as out,(r/(log+'.err')).open('wb') as err:
        subprocess.run(cmd,stdout=out,stderr=err,check=True)
    print(log,'OK',perf_counter()-t,flush=True)
def exe(name):return str(w/'build'/(name+('.exe' if win else '')))
for name in ('jedra','veriga','nadzor'):
    if win:run('prevod_'+name,'cmd.exe','/d','/c','prevedi.cmd',name)
    else:run('prevod_'+name,'g++','-std=c++17','-O3','-march=native','-fopenmp',name+'.cpp','-o',exe(name))
run('potrdilo',sys.executable,'potrdilo.py')
os.environ['OMP_NUM_THREADS']='12'
run('jedra16',exe('jedra'),'16','20')
run('nadzor',exe('nadzor'))
run('vstup',sys.executable,'kontrola.py','vstup')
for j,t in zip(jobs,(10,10,10,5,11,12,12),strict=True):
    os.environ['OMP_NUM_THREADS']=str(t)
    args=list(map(str,j))
    run('v_'+'_'.join(args),exe('veriga'),*args)
run('kontrola',sys.executable,'kontrola.py')
print((r/'kontrola.log').read_text())

