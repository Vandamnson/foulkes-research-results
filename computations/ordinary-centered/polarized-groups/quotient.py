"""Mixed quotient dimensions and simultaneous selected summands at p=2."""
from collections import Counter
from functools import cache
from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).resolve().parents[1]/'minimum-difference'))
from minimum import ordinary


def mixed(r, c, mu):
    assert sum(mu)+mu[0] <= (r-1)*(c-1)
    return ordinary(r,c,mu)-ordinary(r-1,c,mu)-ordinary(r,c-1,mu)+ordinary(r-1,c-1,mu)


@cache
def binary(r, c):
    # Polynomial by degree in the second letter, Gaussian binomial.
    if not r or not c:
        return (1,)
    w = [0]*(1+r*c)
    for j, x in enumerate(binary(r, c-1)):
        w[j] += x
    for j, x in enumerate(binary(r-1, c)):
        w[c+j] += x
    return tuple(w)


def product(x, y):
    z = [0]*(len(x)+len(y)-1)
    for i, a in enumerate(x):
        for j, b in enumerate(y):
            z[i+j] += a*b
    return z


def selected(t, cap, ones, receivers, D, mu):
    # t=2 and all low degrees equal 1 or 2.
    w = product(product(binary(t,cap),binary(ones,1)),
                product(binary(receivers,t), binary(1,D)))
    assert sum(mu) == len(w)-1
    return w[mu[1]]-w[mu[1]-1]


def test():
    for j, i in ((21,22), (23,24), (25,28)):
        t, p = 2, 2
        q = j-t-p
        D0 = 2*(t+1)
        d = t*i+q+1+D0
        for m in range((d+1)//2, 2*(j-1)-D0+1):
            mu = (m,d-m)
            u, v = mixed(j,i,mu),mixed(i,j,mu)
            lhs = rhs = 0
            for r in range(q+1):
                D = d-t*i-q-r
                # Two translation-invariant sites give even powers of
                # their difference, projecting nontrivially iff D>=2(t+1).
                if D < D0 or D % 2 or D > j-1 or 2*(j-1)-D < m:
                    continue
                s = selected(t,i,q-r,r,D,mu)
                h = selected(t,j,q-r,r+i-j,D,mu)
                assert h >= s >= 0
                lhs += s
                rhs += h
            print("i j tail",i,j,mu,"selected",lhs,rhs,"full mixed",u,v)
            assert 0 < lhs <= rhs <= v and lhs <= u


if __name__ == "__main__":
    test()
