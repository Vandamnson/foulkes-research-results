"""Reproduce the finite sweep and recheck the bottom range independently."""
import os
import sys
import subprocess
from tempfile import TemporaryDirectory
from pathlib import Path
from collections import Counter
sys.path.insert(0,"../odd-exterior")
from gaussian import G,mul,diff

def certify(n,p,d,j):
    N=n+p
    a=G(n,p)
    if d:a=mul(a,diff(G(j,d-j),G(j-1,d-j+1)))
    t=len(a)-1
    prim=a[0:1]+tuple(v-w for v,w in zip(a[1:t//2+1],a))
    if min(prim)<0:return False
    def mu(i):return prim[(t-i)//2]
    assert t>2*N
    return all(mu(j)<=mu(j+2) and mu(j)<=mu(2*N-2-j)
               for j in range(t%2,N-1,2))

with TemporaryDirectory() as td:
    exe=Path(td)/"folded"
    subprocess.run([os.environ.get("CXX","c++"),"-O3","-std=c++17","finite.cpp",
                    "-o",str(exe)],check=True)
    lines=subprocess.check_output([str(exe)],text=True).splitlines()
bad=[]
for line in lines:
    if line.startswith("exception "):
        bad.append(tuple(map(int,line.split()[1:])))
    else:print(line)
assert len(set(bad))==len(bad)
verified=[]
count=low=0
for N in range(14,110):
    for n in range(9,N-4):
        p=N-n
        for d in [0]+list(range(3,p,2)):
            for j in (range(1,d//2+1) if d else (0,)):
                count+=1
                if N<=28:
                    low+=1
                    if not certify(n,p,d,j):verified.append((n,p,d,j))
assert lines[-1]==f"through 109 products {count} losses {len(bad)}"
assert verified==[r for r in bad if sum(r[:2])<=28]
print("rechecked through 28",low,"products")
print("exception count by p",sorted(Counter(p for n,p,d,j in bad).items()))
print("exception maxima",max(n+p for n,p,d,j in bad),max(n for n,p,d,j in bad))
print(bad)
