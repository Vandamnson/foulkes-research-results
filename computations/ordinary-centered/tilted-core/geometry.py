"""Finite matching estimates, exact cubic moments and fourth norms."""
from collections import Counter
from fractions import Fraction as Q
from itertools import product, combinations_with_replacement, permutations
from math import comb, prod
from random import Random


def matching(j):
    # Count the uniform composition characteristic at fourth roots of unity
    # by multiplying the factors (1 - z_i t)^(-1) to degree j.
    scans = 0
    for theta in combinations_with_replacement(range(4),j):
        ways = [Counter({0:1})]+[Counter() for _ in range(j)]
        for k in theta:
            for m in range(1,j+1):
                for v,c in ways[m-1].items():
                    ways[m][(v+k)%4] += c
        r = comb(2*j-1,j)
        assert sum(ways[j].values())==r
        D = Q(r-ways[j][0]+ways[j][2],r)
        A = Counter(theta)
        V = j-Q((A[0]-A[2])**2+(A[1]-A[3])**2,j)
        assert D>=min(V,1)/300
        assert (D==0)==(V==0 and (theta[0]*j)%4==0)
        scans += 1
    return scans


def splits():
    # Chords with squared lengths 2 or 4, uniform splits of n.
    for k in [1,2,3]:
        for n in range(1,150):
            N = Counter((i*k)%4 for i in range(n+1))
            mag2 = Q((N[0]-N[2])**2+(N[1]-N[3])**2,(n+1)**2)
            chord = 4 if k==2 else 2
            assert mag2<=(1-Q(chord,12))**2


def wick(p):
    # Compute a cubic polynomial squared under the product of p independent
    # standard normals directly from powers. Compare to both terms of (27).
    rng = Random(104+p)
    T = {m:rng.randrange(-4,5) for m in combinations_with_replacement(range(p),3)}
    def at(i,j,k):
        return T[tuple(sorted((i,j,k)))]
    pairings = (6*sum(at(i,j,k)**2 for i,j,k in product(range(p),repeat=3))
                +9*sum(sum(at(i,i,k) for i in range(p))**2 for k in range(p)))
    terms = {a:c*len(set(permutations(a))) for a,c in T.items()}
    groups = {}
    for a,c in terms.items():
        # A nonzero monomial expectation requires the same odd variables.
        key = tuple(i for i,x in Counter(a).items() if x%2)
        groups.setdefault(key,[]).append((a,c))
    direct = 0
    for group in groups.values():
        for a,c in group:
            for b,d in group:
                direct += c*d*prod(prod(range(1,x,2)) for x in Counter(a+b).values())
    assert pairings==direct
    return direct


def fourth(j,m):
    # Hermitian test direction with nonzero trace. Check normalized trace
    # by summing over monomial eigenvectors, independently of the generating series.
    diag = [2*i-j+2 for i in range(j)]
    norm2 = sum(diag)**2 + sum(x*x for x in diag)-Q(sum(diag)**2,j)
    words = combinations_with_replacement(range(j),m)
    val = Q(sum(sum(diag[i] for i in w)**4 for w in words),comb(j+m-1,m))
    assert val<=norm2**2*(10*(1+Q(m,j)))**4


if __name__=="__main__":
    splits()
    print("fourth-root multisets checked",sum(matching(j) for j in range(2,17)))
    print("cubic moments in p dimensions")
    for j in range(2,7):
        print(j*j,wick(j*j))
    for j in range(2,8):
        for m in [0,1,j-1,j,j+1,2*j]:
            fourth(j,m)
    print("normalized fourth moments checked for 36 cases")
