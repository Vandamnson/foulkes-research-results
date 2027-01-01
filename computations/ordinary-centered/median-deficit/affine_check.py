"""Exact finite checks of the centered complementary map in Proof.md."""
from itertools import combinations, product
from math import comb
from collections import Counter


def det(m):
    if not m:
        return 1
    return sum((-1)**j * z * det([r[:j]+r[j+1:] for r in m[1:]])
               for j,z in enumerate(m[0]))


def centered_columns():
    count = 0
    for n in range(2,8):
        sites = tuple(range(n+1))
        dual = [[int(i==j) for j in range(n)] for i in range(n)]
        dual.append([-1]*n)
        forms = [[1]*(n+1)]+[[pow(i+2,j,97) for i in sites] for j in range(1,n+1)]
        for h in range(n+1):
            for omitted in combinations(sites,h):
                kept = tuple(i for i in sites if i not in omitted)
                # n for the basis volume and h for moving the row of
                # ones past the h contracted coordinate covectors.
                sign = (-1)**(n+h+sum(i>j for i in omitted for j in kept))
                raw = [[r[i] for i in kept] for r in forms[:n+1-h]]
                restricted = [[z-r[n] for z in r[:n]] for r in forms[1:n+1-h]]
                assert det([dual[i] for i in omitted]+restricted)==sign*det(raw)
                # The leading constant row enforces transverse translation symmetry.
                assert det(raw)==det([raw[0]]+[[z+j+7 for z in r]
                                             for j,r in enumerate(raw[1:])])
                count += 1
    print("Centered minor identities and translation tests",count)


def triangular():
    # Ordered slots before applying Schur projectors. Slot words are not assumed
    # to have one fixed y weight. All y's are marked by coordinate zero.
    terms = 0
    lower = 0
    for n in (2,3,4):
        for r in (1,2,3):
            for word in product(range(n),repeat=5):
                hits = [j for j,i in enumerate(word) if i==0]
                if len(hits)<r:
                    continue
                image = Counter()
                for chosen in combinations(hits,r):
                    for replacements in product(range(n),repeat=r):
                        out = list(word)
                        for j,z in zip(chosen,replacements):
                            out[j] = z
                        image[tuple(out)] += (-1)**r
                assert image[word]==(-1)**r*comb(len(hits),r)
                assert all(v==word or v.count(0)<len(hits) for v in image)
                lower += len(image)-1
                terms += 1
    print("Transfer diagonals and lower-weight terms",terms,lower)


def cap_derivative():
    # A transverse monomial is held fixed when the simultaneous scalar
    # derivative lowers a power. Check the padding degrees separately.
    terms = 0
    for a in range(4,9):
        for z in product(range(a),repeat=3):
            for s in product(*(range(a-entry) for entry in z)):
                for i,c in enumerate(s):
                    if not c:
                        continue
                    new = tuple(t-(j==i) for j,t in enumerate(s))
                    assert sum(new)+1==sum(s) and max(x+y for x,y in zip(z,new))<a
                    terms += 1
    print("Scalar derivative terms preserving combined caps",terms)


def padding():
    count = 0
    for a in range(4,23):
        x = list(range(a-1))+[a*a]
        cubic = sum((a*z-sum(x))**3 for z in x)
        assert cubic and cubic==sum((a*(z+9)-sum(x)-9*a)**3 for z in x)
        for l in range(3,4*a+9):
            odd = l%2
            edges = (l-3*odd)//2
            degrees = Counter()
            value = 1
            for i in range(edges):
                u,v = i%a,(i+1)%a
                degrees[u] += 2
                degrees[v] += 2
                value *= (x[u]-x[v])**2
            assert sum(degrees.values())==4*edges  # two individual upper bounds per edge
            assert 2*edges+3*odd==l
            assert a*(max(degrees.values(),default=0)+3*odd)<=2*l+7*a
            assert value>0
            count += 1
    print("Symmetric padding graph seeds, degrees and nonzero cubic",count)


if __name__=="__main__":
    centered_columns()
    triangular()
    cap_derivative()
    padding()
