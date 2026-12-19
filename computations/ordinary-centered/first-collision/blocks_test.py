"""Square evaluation certificates for the final blocks in the double polarization."""
from array import array
from collections import Counter,defaultdict
from functools import cache
from itertools import combinations_with_replacement
from math import prod,isqrt
from pathlib import Path
from random import Random
import subprocess
from tempfile import TemporaryDirectory

P=65521
here=Path(__file__).resolve().parent

@cache
def weights(d,k):
    if k==1:return ((d,),)
    return tuple((x,)+v for x in range(d+1) for v in weights(d-x,k-1))

def cols(m,t,w):
    paired=len(w)==4
    byweight=defaultdict(list)
    if paired:
        for i,j in combinations_with_replacement(weights(t,4),2):
            byweight[tuple(x+y for x,y in zip(i,j))].append((i,j))
    for i,j in combinations_with_replacement(weights(m,len(w)),2):
        z=tuple(x-y-a for x,y,a in zip(w,i,j))
        if min(z)<0:continue
        yield i,j,z,()
        for u,v in byweight[z]:yield i,j,u,v

def make_row(m,k,columns,powers,rng):
    z=[tuple(rng.randrange(P) for j in range(k)) for i in range(m-1)]
    z.append(tuple(-sum(row)%P for row in zip(*z)))
    e={(0,)*k:1}
    for site in z:
        new=Counter()
        for a,v in e.items():
            for j,x in enumerate(site):
                aa=list(a)
                aa[j]+=1
                new[tuple(aa)]+=v*x%P
        e=new
    ps={a:sum(prod(x**b for x,b in zip(site,a)) for site in z)%P for a in powers}
    ps[()]=1
    return array('H',(e[i]*e[j]*ps[u]*ps[v]%P for i,j,u,v in columns))

def check(exe,m,t,w,seed=37):
    columns=list(cols(m,t,w))
    powers={u for a,b,i,j in columns for u in (i,j) if u}
    n=len(columns)
    assert n=={5:64,6:777,8:4213}[m] and array('H').itemsize==2
    rng=Random(seed)
    with TemporaryDirectory() as folder:
        path=Path(folder)/'matrix.bin'
        with path.open('wb') as out:
            for _ in range(n):make_row(m,len(w),columns,powers,rng).tofile(out)
        with path.open('rb') as inp:
            det=int(subprocess.check_output([str(exe),str(n)],stdin=inp))
        print(m,t,w,seed,n,det,flush=True)
        assert det!=0

if __name__=='__main__':
    assert all(P%k for k in range(2,isqrt(P)+1))
    print('prime',P)
    print('m t weight seed size determinant')
    with TemporaryDirectory() as folder:
        exe=Path(folder)/'det'
        subprocess.run(['c++','-std=c++17','-O3',str(here/'determinant.cpp'),'-o',str(exe)],check=True)
        for case in ((5,3,(5,4,4)),(6,2,(6,6,2,2)),(8,3,(8,8,4,2))):check(exe,*case)
