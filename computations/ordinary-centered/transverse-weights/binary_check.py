"""Finite checks of the two binary rows and the transfer in Binary.md."""
from itertools import combinations, permutations, product
from math import comb
from random import Random


def det(rows):
    # Fraction-free determinant by condensation, with integer pivots.
    a = [list(r) for r in rows]
    n = len(a)
    if not n:
        return 1
    scale = sign = 1
    for i in range(n-1):
        s = next((j for j in range(i,n) if a[j][i]), None)
        if s is None:
            return 0
        if s != i:
            sign *= -1
            a[i],a[s] = a[s],a[i]
        p = a[i][i]
        for j in range(i+1,n):
            for k in range(i+1,n):
                c,r = divmod(p*a[j][k]-a[j][i]*a[i][k], scale)
                assert r == 0
                a[j][k] = c
        scale = p
    return sign*a[-1][-1]


def columns():
    count = 0
    for n in range(2,9):
        axes = tuple(range(n+2))
        # Anchor columns are the last two. Test with three changes of frame.
        for ca, cb in ((1,0),(2,-1),(-1,1)):
            x = [ca+2*j for j in range(n)]+[1,0]
            y = [cb+3*j for j in range(n)]+[0,1]
            forms = [x,y]+[[pow(j+1,k,101) for j in axes] for k in range(2,n+2)]
            # The kernel is spanned by e_i - x_i e_n - y_i e_{n+1}.
            dual = [[int(i==j) for j in range(n)] for i in range(n)]
            dual += [[-z for z in t[:n]] for t in (x,y)]
            rest = [[r[i]-x[i]*r[n]-y[i]*r[n+1] for i in range(n)]
                    for r in forms[2:]]
            for h in range(n+1):
                for omitted in combinations(axes, h):
                    kept = tuple(i for i in axes if i not in omitted)
                    alt = (-1)**sum(a>b for a in omitted for b in kept)
                    direct = det([[r[i] for i in kept] for r in forms[:n+2-h]])
                    by_kernel = det([dual[i] for i in omitted]+rest[:n-h])
                    assert by_kernel == alt*direct
                    count += 1
    print("Column determinants against direct restriction to the binary kernel",count)


def tensor_transfer():
    count = 0
    for n in range(2,5):
        for r in (1,2):
            # Each of the two replacement directions is then expanded
            # in the independent active basis. The marked coordinate is zero.
            u = tuple(range(1,n+1))
            v = tuple(-j-2 for j in range(n))
            for word in product(range(n),repeat=6):
                pos = [i for i,z in enumerate(word) if z==0]
                if len(pos)<2*r:
                    continue
                top = 0
                for left in combinations(pos,r):
                    for right in combinations([p for p in pos if p not in left],r):
                        for term in product(range(n), repeat=2*r):
                            out = list(word)
                            c = 1
                            for j,(slot,z) in enumerate(zip(left+right,term)):
                                c *= (u if j<r else v)[z]
                                out[slot] = z
                            if out.count(0)==len(pos):
                                assert tuple(out)==word
                                top += c
                            else:
                                assert out.count(0)<len(pos)
                assert top == comb(len(pos),r)*comb(len(pos)-r,r)*(u[0]*v[0])**r
                assert top != 0
                count += 1
    print("Nonzero leading tensor coefficients after both transfers",count)


def tags():
    # L_i |-> its first factor's first coordinate times evaluation
    # of its second factor at the j-th chart point.
    for b in range(2,25):
        cols = tuple((1,j*j+2*j) for j in range(b))
        for i,(x,y) in enumerate(cols):
            for j,(s,t) in enumerate(cols):
                value = x
                for k,(u,v) in enumerate(cols):
                    if k!=i:
                        value *= (u*t-v*s)
                assert (value!=0) == (j==i)
    print("Tag evaluation matrices diagonal and invertible for b = 2,...,24")


def residual_graph():
    # Build actual multigraphs and verify every residual degree.
    rng = Random(421367)
    count = 0
    for b in range(6,36):
        for _ in range(150):
            caps = sorted([rng.randint(0,b) for _ in range(b)])
            if sum(caps)<5*b:
                continue
            delta = rng.randint(0,sum(caps)-5*b)
            u = sum(caps)-delta
            ell = 3*b+(u-3*b)%4
            j = (u-ell)//4
            places = [i for i,c in enumerate(caps) for _ in range(min(c//2,j))]
            assert len(places)>=2*j
            remaining = caps[:]
            value = 1
            for left,right in zip(places[:j],places[j:2*j]):
                assert left<right
                remaining[left] -= 2
                remaining[right] -= 2
                value *= (right-left)**2
            assert min(remaining)>=0 and sum(remaining)==delta+ell and value>0
            f = []
            for r in remaining:
                f.append(min(r,delta-sum(f)))
            assert sum(f)==delta and sum(r-z for r,z in zip(remaining,f))==ell
            count += 1
    print("Residual degrees filled by explicit positive graph terms",count)


if __name__=="__main__":
    columns()
    tags()
    residual_graph()
    tensor_transfer()
