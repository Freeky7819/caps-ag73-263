"""Sestavi lokalna arhiva. Brez izvršljivih datotek in zunanjih povezav."""
import zipfile,sys
from pathlib import Path
src=Path(__file__).resolve().parent
def pack(name,files):
    with zipfile.ZipFile(src/name,'w',zipfile.ZIP_DEFLATED,compresslevel=5) as z:
        for x in sorted(files):
            assert not x.is_symlink() and x.is_file()
            z.write(x,x.relative_to(src).as_posix())
    with zipfile.ZipFile(src/name) as z:
        assert z.testzip() is None
        print(name,len(z.namelist()),(src/name).stat().st_size)
if 'server' in sys.argv:
    pack('F3-streznik.zip',[src/p for p in ['server.cpp','streznik.hpp','bit.hpp','geom.hpp','nadaljuj.py','prevedi.cmd','STREZNIK.md','rezultati/jedra16.txt']])
if 'all' in sys.argv:
    files=[f for f in src.iterdir() if f.is_file() and f.suffix not in ['.zip'] and f.name!='SEZNAM.txt']
    for d in ['rezultati','semena','izracun']:
        files.extend(p for p in (src/d).iterdir() if p.is_file())
    l=src/'SEZNAM.txt'
    l.write_text('Bajti in poti v F123-vse.zip, brez tega seznama\n'+''.join(f'{p.stat().st_size:12d}  {p.relative_to(src).as_posix()}\n' for p in sorted(files)),encoding='utf-8')
    pack('F123-vse.zip',files+[l])
