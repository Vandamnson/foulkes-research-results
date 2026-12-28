"""The two endpoint inequalities when the longer degree is unbounded."""
import sys
from math import comb
sys.path.insert(0,"../occupied-threes")
import image
import endpoints

def pairs():
    rows=set()
    for r in range(2,17):
        M=r+2
        for g,t,l in ((3,r+1,M),(4,r,M+1),(3,r-1,M+3),(4,r-1,M+3)):
            n=t-1
            if not n:continue
            for u in range(1,16-n):
                for s in range(l-g+2):
                    rows.add((n,u,s,g if s else g-1,False))
        if r<3:continue
        for n in range(r-2,r+1):
            for u in range(1,16-n):
                rows.add((n,u,2*r-n,3,True))
    return sorted(rows)

def main():
    tests=0
    rows=pairs()
    assert comb(386,37)*2**37<2**220
    for W in range(4,38):
        group=[a for a in rows if sum(a[:4])==W]
        for n,u,s,h,im in group:
            case=n,u,s,h
            if im:
                assert image.anchor(*case) is True,case
            else:
                for suffix in (False,True):
                    assert endpoints.anchor(case,suffix,350) is True,(case,suffix)
        tests+=len(group)
        print("W",W,"short-prefix products",len(group),"cumulative",tests,flush=True)
    assert tests==len(rows)

if __name__=="__main__":main()
