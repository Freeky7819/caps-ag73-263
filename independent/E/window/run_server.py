"""Python 3.10+, Linux x86-64 AVX2, g++ and OpenMP. Run in the unpacked directory."""
import os,subprocess,sys,re,concurrent.futures as cf,time
from pathlib import Path
workers=int(sys.argv[1]) if len(sys.argv)>1 else len(os.sched_getaffinity(0))
mode=sys.argv[2] if len(sys.argv)>2 else "both"
def build(name):
    subprocess.run(["g++","-O3","-std=c++17","-fopenmp","-march=native",name+".cpp","-o",name],check=True)
root=Path("server-results")
root.mkdir(exist_ok=True)
def run(args,log):
    with open(log,"w") as f:subprocess.run(args,stdout=f,check=True)
def e2(task):
    i,j=task
    label=root/f"part{i:05}-{j:05}"
    out=label.with_suffix(".open")
    log=label.with_suffix(".log")
    if not (log.exists() and out.exists() and " risks " in log.read_text()):
        run(["./sweep",str(i),str(j),str(out)],log)
    data=log.read_text()
    m=re.search(r"range (\d+) (\d+) shards_seen (\d+) bases (\d+) tests (\d+) passed (\d+) risks (\d+)",data)
    a,b,n,bases,tests,passes,risks=map(int,m.groups())
    assert (a,b,n)==(i,j,19578) and tests==4564*bases and out.exists() and (bool(out.stat().st_size)==bool(risks))
    return bases,tests,passes,risks
start=time.time()
if mode in ("both","3"):
    build("server3")
    os.environ["OMP_NUM_THREADS"]=str(workers)
    if not Path("hard3").exists():
        build("clique")
        run(["./clique"],root/"clique.log")
    with open("hard3","rb") as f:assert sum(1 for _ in f)==2125668
    run(["./server3","hard3",str(root/"e3.open"),"10000000000","1"],root/"e3.log")
    print("E3", (root/"e3.log").read_text().splitlines()[-1],flush=True)
if mode in ("both","2"):
    build("sweep")
    os.environ["OMP_NUM_THREADS"]="1"
    size=32
    tasks=[(i,min(i+size,19578)) for i in range(0,19578,size)]
    counts=[0]*4
    with cf.ThreadPoolExecutor(workers) as pool:
        for i,row in enumerate(pool.map(e2,tasks)):
            counts=[a+b for a,b in zip(counts,row)]
            if i%10==0:print("E2",i+1,"/",len(tasks),counts,round(time.time()-start,1),flush=True)
    expect=242*240*234*216*162//720
    assert counts[0]==expect and counts[1]==expect*4564
    print("E2 bases tests passes risks",*counts,flush=True)
print("seconds",time.time()-start)

