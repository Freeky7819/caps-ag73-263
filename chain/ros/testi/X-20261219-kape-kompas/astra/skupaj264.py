"""Ponovi lokalne celoštevilske korake za 264. Zunanji vhodi v MEJA264.md."""
from pathlib import Path
import subprocess
import sys

HOME=Path(__file__).resolve().parent

def run(workers=1):
    if workers<1:raise ValueError('Število procesov mora biti pozitivno.')
    w=str(workers)
    steps=[
        ('gosta103', ['--kratko'], 'kratko103'),
        ('odboj', [], 'odboj'),
        ('prag101', [w], 'prag101'),
        ('ista', [w], 'ista'),
        ('mnozica', [w], 'mnozica'),
        ('vrh265', [w], 'vrh265'),
        ('forma102', [w], 'forma102'),
        ('meja264', [], 'meja264')
    ]
    for name,args,log in steps:
        call=[sys.executable,'-I','-S','-B','-X','utf8',str(HOME/(name+'.py')),*args]
        print('Preverjam',name,flush=True)
        s=subprocess.run(call,cwd=HOME,stdout=subprocess.PIPE,encoding='utf8',check=True)
        ref=(HOME/'rezultati'/(log+'.txt')).read_text('utf-8-sig')
        # Delavci prag101 pišejo tudi sami, zato se lahko vrstice prepletejo.
        if sorted(s.stdout.splitlines())!=sorted(ref.splitlines()):
            raise ValueError('Drug izpis za '+name+'\n'+s.stdout[-900:])
        print('Ujemanje vseh vrstic',len(s.stdout.splitlines()),flush=True)
        print(s.stdout.splitlines()[-1],flush=True)

if __name__=='__main__':run(int(sys.argv[1]) if len(sys.argv)>1 else 1)
