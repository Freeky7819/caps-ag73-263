"""Preizkus obeh poti uvoza v drevesu za VERIGA262.md."""
from pathlib import Path
import sys
import subprocess

HERE=Path(__file__).resolve().parent
S=HERE.parents[1]/'X-20261220-kape-zunaj'
TEST="""import sys
from pathlib import Path
a,s=map(Path,sys.argv[1:3])
sys.path[:0]=sys.argv[1:3]
if sys.argv[3]=='A':
    import skupaj102,petqq,polni40,os43
else:
    import os43,polni40,petqq,skupaj102
import stik40,stik40_astra
if not (Path(stik40_astra.__file__)==a/'stik40_astra.py' and
        Path(stik40.__file__)==s/'stik40.py' and
        os43.models is stik40.models and petqq.s is stik40_astra and
        skupaj102.base is stik40_astra.base and polni40.views is stik40_astra.views):
    raise RuntimeError('napaka pri uvozu')
print(sys.argv[3], 'os43.models iz',Path(stik40.__file__).parent.name,
      'in skupaj102.base iz',Path(stik40_astra.__file__).parent.name)
"""

def verify():
    if (HERE/'stik40.py').exists():
        raise ValueError('Stara datoteka stik40.py v astri. Uporabi prazno drevo.')
    for order in ('A','S'):
        subprocess.run([sys.executable,'-I','-S','-B','-X','utf8','-c',TEST,str(HERE),str(S),order],
                       cwd=HERE if order=='A' else S,check=True)
    print('Oba vrstna reda uvozov OK')


if __name__=='__main__':
    verify()