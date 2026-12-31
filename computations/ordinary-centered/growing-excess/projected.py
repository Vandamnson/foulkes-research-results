"""Projected exterior insertion. Integer operators and exact rational ranks."""
import sys
from collections import Counter
from functools import lru_cache
from itertools import combinations, combinations_with_replacement, product
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "all-fixed-excess"))
from kernels import exact_rank


def powers(basis, j, odd):
    return (combinations if odd else combinations_with_replacement)(basis, j)


def deriv(poly, z, odd):
    out = Counter()
    for (markers, receivers), coefficient in poly.items():
        for i, w in enumerate(markers):
            if z in w:
                continue
            t = tuple(sorted((z,) + w))
            if not odd and t in receivers:
                continue
            m = markers[:i] + markers[i+1:]
            p = tuple(sorted(receivers + (t,)))
            flips = t.index(z) + (i if odd else p.index(t))
            out[m, p] += coefficient * (-1)**flips
    return {k:v for k,v in out.items() if v}


def insertion(q, r, state, odd):
    # Exterior coproduct of the determinant, with the r letters first.
    for subset in combinations(range(q), r):
        rest = tuple(i for i in range(q) if i not in subset)
        sign = (-1)**sum(i-k for k, i in enumerate(subset))
        p = {state: sign}
        for i in subset:
            p = deriv(p, i, odd)
        for row, c in p.items():
            yield (rest, row), c


def move(a, b):
    # sl_2 raising, from the second to the first exterior factor.
    for k,z in enumerate(b):
        if z in a:
            continue
        sign = (-1)**(k+sum(i>z for i in a))
        yield tuple(sorted(a+(z,))), b[:k]+b[k+1:], sign


@lru_cache(None)
def projected(a, b, threshold):
    # On the t-th exterior Pieri component FE acts by (u-t)(D+1-t).
    # The polynomial below kills exactly the components with t < threshold.
    D, u = len(a), len(b)
    p = {(a,b):1}
    for t in range(threshold):
        out = Counter()
        for (x,y), c in p.items():
            out[x,y] -= (u-t)*(D+1-t)*c
            for X,Y,r in move(x,y):
                # Reversing the order of the two factors contributes a
                # constant (-1)^(D+u-1) to the lowering operator.
                for v,w,s in move(Y,X):
                    out[w,v] += c*r*s*(-1)**(D+u-1)
        p = {k:v for k,v in out.items() if v}
    return tuple(p.items())


def pair_columns(q, d, j, p, r, L, u, odd):
    U = tuple(combinations(range(q), d))
    V = tuple(combinations(range(q), d+1))
    for state in product(powers(U,j,odd), powers(V,p,not odd)):
        layers = tuple(insertion(q, r, state, odd))
        for I in combinations(range(q), u):
            image = Counter()
            detector = {}
            for (A,other), c in layers:
                if len(set(I).intersection(A)) >= L:
                    detector[A,I,other] = c
                for pair, z in projected(A,I,L):
                    image[pair,other] += z*c
            yield state, I, {k:v for k,v in image.items() if v}, detector


def check():
    inputs = 0
    for data in [
        (4,0,2,1,2,1,2,False),
        (4,0,1,1,1,2,2,True),
        (5,1,2,1,1,2,2,False),
        (5,1,2,1,1,2,2,True),
        (6,1,3,1,2,2,2,True),
        (6,1,4,0,3,2,3,False),
        (6,2,3,0,1,1,1,False),
        (5,2,3,0,1,2,2,True),
        (5,2,3,0,1,1,1,True),
    ]:
        q,d,j,p,r,L,u,odd = data
        assert min(q-j-p,u)>=L and r<=j-d
        images, detectors = [], []
        for _,_,image,detector in pair_columns(*data):
            images.append(image)
            detectors.append(detector)
        assert len(images)>0 and exact_rank(images)==exact_rank(detectors)==len(images)
        inputs += len(images)
        print('q d j p r L u odd', *data, 'both ranks', len(images), flush=True)
    print('full column ranks, total inputs', inputs)
    for q in (2,4,6,8):
        for L in range(1,q):
            test = (q,0,1,q-L,1,L,L,False)
            total = Counter()
            cnt = 0
            for (_,receivers),I,image,detector in pair_columns(*test):
                if all(i[0] not in I for i in receivers):
                    sign = (-1)**sum(x-i for i,x in enumerate(I))
                    assert not detector
                    cnt += 1
                    for row,c in image.items():
                        total[row] += c*sign
            assert cnt>0 and not any(total.values())
        print('q',q,'sharpness, every threshold from 1 to',q-1)

if __name__ == '__main__':
    check()
