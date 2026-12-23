"""Check actual capped multiplicities, including the strict family of Section 9."""
from pathlib import Path
from math import comb
import sys
base = Path(__file__).resolve().parents[1]
sys.path.insert(0,str(base/"binary-incidence"))
from two_sites import actual, degree, M

assert __debug__


def check(q,r,v,L,H,gap,B,strict=False):
    a,b = L+H,L+H+gap
    nu = (q,)*v+(r,)*(L-2-v)
    assert 1<=r<q and 2<=v<=L-3 and 2*B<=L*(L-2*q)
    assert B>=q and B+2*q<3*(a+1)
    bound = 0
    if strict:
        assert q%2 and q>=7 and H>=v+1 and L>=v*(q-3)+2 and r==2
        assert B==(v+1)*L+H+comb(v+1,2)+2-v
        rho = (q-1,)*v+(2,)*(L-1-v)
        prev,cur = degree(L,rho),degree(L+1,rho)
        assert cur>prev
        val = M(a,b,L+1,v+1,L+1)[B-2+v]
        assert val==1
        bound = (cur-prev)*val
        print("strict case L and L+1 centered dimensions",prev,cur,
              "marked coefficient",val,flush=True)
    S = actual(a,b,(B,)+nu)
    T = actual(b,a,(B,)+nu)
    assert S[-1]+bound<=T[-1]
    print(q,r,v,L,a,b,B,S[-1],T[-1],T[-1]-S[-1],bound,S[0]-S[-1],T[0]-T[-1],flush=True)


def main():
    print("q r v L a b B S T difference tested_lower_bound source_cap_loss target_cap_loss")
    for case in [(6,2,2,16,1,1,19),(6,2,3,16,2,2,24),
                 (6,2,5,16,1,2,28),(6,2,8,16,2,1,32),
                 (7,2,3,18,1,2,32),(7,2,7,18,3,1,36),
                 (8,4,4,20,1,1,30),(8,2,5,20,1,1,36)]:
        check(*case)
    check(7,2,2,22,8,1,77,strict=True)


if __name__=="__main__":
    main()
