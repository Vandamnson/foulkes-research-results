"""Independent capped Weyl extraction for the two-column sign test."""
from pathlib import Path
import sys
base = Path(__file__).resolve().parents[1]
sys.path.insert(0,str(base/"binary-incidence"))
from two_sites import actual
assert __debug__


def test(a,nu,B):
    L,q = len(nu)+2,nu[0]
    assert L<=a and B>=q>=3 and nu[-1]>=1 and tuple(sorted(nu,reverse=True))==nu
    p = sum(nu)
    P = p+2*q
    t = sum(max(x-2,0) for x in nu)
    E = t+2*(q-2)
    r = sum(x>=2 for x in nu)
    return t<r and E<L and B+P<=(L-E)*(a-E) and 2*B+p<=L*(2*a-L)


def main():
    print("L nu a b B S T difference source_cap_loss target_cap_loss")
    for L,q,a,b,B,f in [(6,3,21,22,39,0),(7,3,21,22,55,0),
                       (8,3,23,24,65,0),(8,3,23,25,65,2),
                       (8,3,24,26,67,4),(9,4,24,25,30,0),
                       (10,4,26,27,30,1),(11,4,21,22,27,2)]:
        nu = (q,)+(2,)*(L-3-f)+(1,)*f
        if L>=10:
            nu = (q,3)+nu[2:]
        assert test(a,nu,B) and B>b and 2*B>(L-q)**2
        assert B+sum(nu[:2])<3*(a+1)
        S = actual(a,b,(B,)+nu)
        T = actual(b,a,(B,)+nu)
        assert 0<S[-1]<=T[-1] and S[0]>S[-1] and T[0]>T[-1]
        print(L,''.join(map(str,nu)),a,b,B,S[-1],T[-1],T[-1]-S[-1],
              S[0]-S[-1],T[0]-T[-1],flush=True)


if __name__=="__main__":
    main()
