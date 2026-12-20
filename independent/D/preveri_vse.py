"""Preverjanje vseh dokaznih datotek. Python 3.9+ in prevajalnik C++17."""
from collections import Counter
from itertools import product
from pathlib import Path
from time import perf_counter
from tempfile import TemporaryDirectory
import os, platform, shutil, subprocess, sys
base=Path(__file__).resolve().parent
def check(b):
    if not b: raise ValueError("napaka")
def run(*a):
    print("+",*a,flush=True)
    t=perf_counter()
    subprocess.run(a,cwd=wd,check=True)
    print("cas",round(perf_counter()-t,4),flush=True)
def compile_cpp(name):
    if os.name=="nt":
        run("cmd.exe","/d","/c","build.bat",name+".cpp")
    else:
        run(os.environ.get("CXX","c++"),"-std=c++17","-O2",name+".cpp","-o",name)
def execute(name,*args):
    run("./"+name+(".exe" if os.name=="nt" else ""),*args)
def ranks():
    dist=set()
    for r in range(6):
        for s in range(r+1):
            diag=[1]*s+[2]*(r-s)+[0]*(5-r)
            val=Counter(sum(a*x*x for a,x in zip(diag,u))%3 for u in product(range(3),repeat=5))
            val[0]-=1
            dist.add(tuple(val[i]//2 for i in range(3)))
    hdr=[tuple(map(int,(wd/("cert%02d.txt"%i)).read_text().splitlines()[0].split())) for i in range(12)]
    check(hdr[0][0]==1 and len(dist)==11 and {h[1:4] for h in hdr[1:]}==dist)
    print("Kvadratne forme",sorted(dist))
    tab=(wd/"mreze.txt").read_text().splitlines()
    check(len(set(tab))==len(tab)==64)
    print("Mreze",Counter(x[:2] for x in tab))
def remaining():
    equal=[]
    for r in range(88,113):
        for s in range((265-r)//2,r+1):
            t=264-r-s
            u=(r-88,s-88,t-88)
            if -169224*sum(i**3 for i in u)==1980264*sum(i*i for i in u):
                equal.append((r,s,t))
    print("Enakost",equal)
    check(equal==[(88,88,88)])
    count=0
    for t in range(46,64):
        pairs=[]
        for r in range(88,113):
            s=264-r-t
            if not r>=s>=t:continue
            u=(r-88,s-88,t-88)
            if -169224*sum(i**3 for i in u)>1980264*sum(i*i for i in u):
                pairs.append((r,s))
        count+=len(pairs)
        print('t',t,'(r,s)',pairs)
    print("Preostali profili",count)
    check(count==105)
if __name__=="__main__":
    print(platform.platform(),sys.version,flush=True)
    with TemporaryDirectory(prefix="D1-D2-") as tmp:
        wd=Path(tmp)
        for part in ["D1","D2"]:
            for f in (base/part).iterdir():
                if f.is_file():shutil.copyfile(f,wd/f.name)
        shutil.copyfile(base/"build.bat",wd/"build.bat")
        for what in ["linije","preveri","preveri7"]:compile_cpp(what)
        t0=perf_counter()
        ranks()
        execute("linije","1")
        execute("linije","0")
        execute("preveri")
        t1=perf_counter()
        print("D1 skupaj",round(t1-t0,4))
        run(sys.executable,"preveri_hill.py")
        execute("preveri7")
        run(sys.executable,"preveri_vsote.py")
        remaining()
        print("D2 delni rezultat skupaj",round(perf_counter()-t1,4))
        print("OK")

