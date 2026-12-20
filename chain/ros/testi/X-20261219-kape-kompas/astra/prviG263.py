"""Skupni sklep o G. Za obseg trditve glej PRVIG263.md."""
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
import g263
import trije263

if __name__=='__main__':
    trije263.check(trije263.G==g263.G==(101,99,63))
    g263.verify()
    trije263.near_G()
    print('Ob vhodih PRVIG263.md pri n=263 G ne more biti prva kritična smer.')
