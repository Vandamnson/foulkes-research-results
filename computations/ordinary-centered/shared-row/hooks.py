"""Finite supplements to the adjacent exterior estimate."""
from ast import literal_eval
from pathlib import Path
import sys
sys.path.insert(0,"../odd-exterior")
from gaussian import G,mul,diff,test
def main():
    data=Path("../adjacent-twists/spectrum.txt").read_text().splitlines()
    pairs=literal_eval(data[2])
    assert len(pairs)==40
    total=bad=covered=0
    for A,B in pairs:
        for n,P in sorted({(A,B),(B,A)}):
            if n<6:continue
            for v in range(2,n//3+1):
                for rho in range(1,v+1):
                    x=(P-rho-1)//2
                    if x<1 or P!=2*x+1+rho:continue
                    for i in range(1,min(x,rho)+1):
                        j=x+1-i
                        Z=diff(G(j,2*x+1-j),G(j-1,2*x+2-j))
                        Y=mul(G(n,P),Z)
                        total+=1
                        if any(Y[b]<Y[b-1] for b in range(1,(len(Y)+1)//2)):
                            bad+=1
                            assert i==1
                            test(mul((1,)*(v+1),Y))
                            covered+=1
    print("products",total,"raw losses",bad,"covered",covered)
if __name__=="__main__":main()
