"""Exact comparison in the last pair range. Usage: python3 -B ends.py [ordinary-centered]."""
import sys
from collections import Counter
from pathlib import Path
assert __debug__
sys.dont_write_bytecode=True
root=Path(sys.argv[1] if len(sys.argv)>1 else "..")
sys.path.insert(0,str(root/"odd-exterior"))
sys.path.insert(0,str(root/"all-occupied"))
from gaussian import G,mul,diff,test
from ranges import certificate
from exceptions import remainder,sufficient,combined

def main():
    counts=Counter()
    for h in range(8,12):
        r=h+1
        B=h
        for i in range(1,h):
            d=h-i
            for k in range(1,d):
                R=h*B+k-r
                assert R>=51
                n=R-i
                S=n+B-1
                args=(r,B,h,i,d,k,n,S)
                kind,u,q=certificate(*args)
                counts[kind]+=1
                if kind=="residual":
                    out=remainder(args)
                    P=next(P for P in range(h+3,40) if sufficient(out,S+P))
                    direct=0
                    for D in range(3,P-h,2):
                        Q=combined(args,D)
                        for x in range(1,D//2+1):
                            y=D-x
                            if y<i:continue
                            Z=diff(G(x+i,y-i),G(y+i,x-i))
                            assert min(Z)>=0
                            test(mul(Q,Z))
                            direct+=1
                    print("Pascal",args,"P >=",P,"shorter",direct)
    print("counts",sorted(counts.items()))

if __name__=="__main__":
    main()
