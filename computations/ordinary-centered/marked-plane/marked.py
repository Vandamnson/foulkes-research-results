"""Independent finite certificate for Proof.md.

Run with python3 marked.py, optionally passing the path to
the planar-kernel directory as the first argument.
"""
from math import comb, prod
from pathlib import Path
import sys

sys.dont_write_bytecode = True
first = (Path(sys.argv[1]) if len(sys.argv)>1 else
         Path(__file__).resolve().parents[1]/'planar-kernel')
sys.path.insert(0,str(first))
from certificate import System, triangle_rows, PATTERNS, P

def marked(system):
    """4! times the marked s=3 identity at X=1,Y=2,Z=3,W=-6."""
    ans=[0]*len(system.basis)
    for x,y,a in ((1,2,1),(-6,2,1),(1,-6,-1),(-6,1,-1)):
        for i in range(5):
            for j in range(5-i):
                z=4-i-j
                scale=(a*(i+4)*(j+3)*z * comb(4,i)*comb(4-i,j)
                       * x**i*y**j*3**z)
                for d in range(4):
                    h=(i+3-d,j+d,z)
                    if 1 in h: continue
                    m=tuple(sorted(v for v in h if v))
                    ans[system.ind[m]] += (scale*comb(3,d)*(-1)**d
                                           *prod(1-v for v in h))
    return ans

def run(t):
    system=System(t)
    target=len(system.basis)-min(2,len(system.basis))
    if t==7:
        row=marked(system)
        print("marked t=7",system.basis,row,flush=True)
        system.insert({i:x%P for i,x in enumerate(row) if x%P})
    system.differences()
    for extra in PATTERNS:
        if len(system.piv)==target: break
        for q,row in triangle_rows(system,3+len(extra),extra):
            system.insert(row)
            if len(system.piv)==target: break
    print("t =",t,"columns =",len(system.basis),"rank =",len(system.piv),flush=True)
    assert len(system.piv)==target

if __name__=="__main__":
    assert all(P%d for d in range(2,1002))
    for t in range(3,30,2):
        run(t)
