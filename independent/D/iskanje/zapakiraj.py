from pathlib import Path
import zipfile
base=Path('oddaja')
files=sorted(p for p in base.rglob('*') if p.is_file())
assert len(list((base/'D1').glob('cert*.txt')))==12
assert len(list((base/'D2').glob('dual*.txt')))==7
assert (base/'preverjanje.log').read_text(encoding='utf-8-sig').strip().endswith('OK')
with zipfile.ZipFile('D1-D2.zip','w',zipfile.ZIP_DEFLATED,compresslevel=9) as z:
    for p in files:z.write(p,'D1-D2/'+p.relative_to(base).as_posix())
with zipfile.ZipFile('D1-D2.zip') as z:
    assert z.testzip() is None
    for p in files:assert z.read('D1-D2/'+p.relative_to(base).as_posix())==p.read_bytes()
print('D1-D2.zip',len(files),'datotek',Path('D1-D2.zip').stat().st_size,'B')
