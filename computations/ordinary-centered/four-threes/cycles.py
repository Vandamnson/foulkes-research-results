"""Cycle traces and Weyl extraction of the unmodified ordinary comparison."""
import sys
sys.path.insert(0,"../root-contraction")
import involution
from full import ordinary,add,hw

if __name__=="__main__":
    for r in range(1,5):
        nu=(4,)+(3,)*(r-1)
        total=checks=0
        for a in (r+2,r+3,r+4):
            for d in range(1,4):
                b=a+d
                k=ordinary(b,a,nu)
                j=ordinary(a,b,nu)
                assert k==involution.direct(b,a,nu)
                assert j==involution.direct(a,b,nu)
                v=add(k,j,-1)
                assert min(hw(v).values(),default=0)>=0
                total+=sum(v)
                checks+=1
        print("r",r,"pairs",checks,"total dimension gain",total)
