"""Compute both finite ordinary multiplicities for shapes with multiple drops."""
from pathlib import Path
import sys
base = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(base/"binary-incidence"))
from two_sites import actual, degree

assert __debug__


def check(prefix,L,H,gap,B):
    a,b = L+H,L+H+gap
    nu = prefix+(2,)*(L-2-len(prefix))
    q = nu[0]
    assert len(nu)==L-2 and list(nu)==sorted(nu,reverse=True)
    assert B>=q and 2*B<=L*(L-2*q) and B+sum(nu[:2])<3*(a+1)
    active = {}
    for u in range(1,len(nu)):
        for h in range(nu[u],nu[u-1]):
            rho = tuple(i-1 for i in nu[:u])+(h,)+nu[u:]
            if sum(rho)>=2*(L-1)+rho.count(1) and u*(u-1)+2*h<=2*B:
                active.setdefault(u,[]).append(h)
    assert len(active)>=2 and max(map(len,active.values()))>3
    # Check nonzero centered dimensions at two different cohomological degrees.
    seen = []
    for v,hs in active.items():
        for h in hs:
            rho = tuple(i-1 for i in nu[:v])+(h,)+nu[v:]
            if degree(L+1,rho):
                seen.append(v)
                break
    assert len(seen)>=2
    S = actual(a,b,(B,)+nu)
    T = actual(b,a,(B,)+nu)
    assert S[-1]>0 and T[-1]>=S[-1] and S[0]>S[-1] and T[0]>T[-1]
    print(prefix,L,a,b,B,tuple(seen),S[-1],T[-1],T[-1]-S[-1],S[0]-S[-1],T[0]-T[-1],flush=True)


def main():
    print("prefix_before_twos L a b B nonzero_rows_at_L+1 S T difference source_cap_loss target_cap_loss")
    for args in [((7,3),18,1,1,25),((7,3),18,1,1,36),
                 ((7,3,3),18,2,2,32),((7,7,3),18,2,1,33),
                 ((8,4,3),20,1,1,35),((8,4,3),20,1,2,40),
                 ((8,7,3),20,2,1,39),((9,5,4,3),22,1,1,44)]:
        check(*args)


if __name__=="__main__":
    main()
