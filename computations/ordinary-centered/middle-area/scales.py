"""Rational checks of the inequalities among exponents in the proof."""
from fractions import Fraction as Q
from itertools import combinations_with_replacement
from math import factorial
assert __debug__


def main():
    sigma=Q(1,10)
    delta=sigma/10**5
    eta=sigma/10**10
    theta=sigma/10**20
    assert 10**23*theta/sigma==1000
    assert 10**5*eta==delta and 10**10*theta==eta
    # Bound log(10)<5/2 by a lower truncation of exp(5/2).
    assert sum(Q(5,2)**j/factorial(j) for j in range(6))>10
    for k in range(3,121):
        C=10**(24+10*(k-3))
        assert C//(10*10**(10*(k-3)))==10**23
        assert C<=10**(10*k)
    print("logarithmic constants",118)
    # On the log length scale each band is [B_i/10**10,B_i).
    bands=0
    for k in range(3,9):
        ratio=10**10
        x=[ratio**p for p in range(k-1)]
        ends=sorted(set([0]+x+[v+1 for v in x]))
        for other in combinations_with_replacement(ends,k-3):
            assert any(not any(x[j]<=r<x[j+1] for r in other) for j in range(k-2))
            bands+=1
    print("boundary and empty band tests",bands)
    for u in (delta,eta):
        # Affine inequalities whose largest admissible sigma is the tight end,
        # or homogeneous strict inequalities for every positive sigma.
        differences=[
            u-3*theta, 1-8*u-2*u-(1-5000*u), 1-8*u-100*u-(1-4900*u),
            1-8*u-2*u-(1-4900*u), Q(9,100)-Q(8,100)-7*u,
            Q(9,20)-8*u-Q(2,5), Q(1,5)-9*u-2*u,
            Q(7,100)-2*u, 40*u-8*u-7*u-2*theta, 50*u-40*u-3*theta,
            Q(2,5)-50*u-4*theta, Q(1,5)-7*u-4*theta,
            Q(2,5)-5*u-2*theta, 1-10*u, Q(1,2)-3*u]
        assert min(differences)>0
        print("derivative, displacement and integral inequalities",len(differences))
    assert 3*delta<sigma/1000
    assert Q(1,1000)+Q(1,100)<Q(1,80)
    assert Q(1,3)+2*Q(1,8)<1
    assert Q(1,3)>Q(1,8)
    assert 2*Q(1,80)<Q(1,8)
    assert 2*(Q(1,8)-Q(1,80))>Q(1,5)>Q(1,6)>Q(1,10)
    assert sigma/10>9000*delta
    assert delta-6*eta>95000*eta
    assert 1-3*eta>95000*eta
    print("cycle and small-area inequalities",9)


if __name__=="__main__":
    main()
