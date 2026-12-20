"""Neobvezna priprava namigov. Brez prevajanja uporabimo kar pet.py."""
from pathlib import Path
import subprocess
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
import pet


def hints(d,data):
    model=''.join(' '.join(map(str,c))+' 0\n' for c in pet.model(15,d))
    return subprocess.run([str(Path(sys.argv[1]).resolve())],check=True,
        input=(model+'0\n').encode('ascii')+data,stdout=subprocess.PIPE).stdout


if __name__=='__main__':
    if len(sys.argv)!=2:raise SystemExit('Potreben je naslov prevedenega programa namig.')
    pet.verify(hints)
