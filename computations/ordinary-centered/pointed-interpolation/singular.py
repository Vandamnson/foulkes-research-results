"""A determinant-square highest vector and a scalar test at the Foulkes square."""
from collections import Counter
from itertools import permutations, product
from math import factorial,prod
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent.parent/"tangent-transfer"))
from square import highest, raises, extract, linear_combination

assert __debug__


def determinant_square(n):
    det = []
    for s in permutations(range(n)):
        sign = (-1)**sum(x>y for j,x in enumerate(s) for y in s[j+1:])
        det.append((s,sign))
    d2 = Counter()
    for s,x in det:
        for t,y in det:
            slots = tuple(tuple(int(k==i)+int(k==j) for k in range(n))
                          for i,j in zip(s,t))
            d2[slots] += x*y
    return {m:c for m,c in d2.items() if c}


def vector():
    dim,hs = highest(5,3,(10,4,1))
    H, = hs
    assert dim==9 and H
    # The square is symmetric, so one ordered term for each orbit of H
    # suffices before passing back to the symmetric quotient.
    out = Counter()
    for slots,d in determinant_square(5).items():
        for words,c in H.items():
            w = [tuple(x+y for x,y in zip(v,u+(0,0))) for v,u in zip(slots,words)]
            out[tuple(sorted(w,reverse=True))] += c*d
    F = {m:v for m,v in out.items() if v}
    assert F and set(tuple(map(sum,zip(*m))) for m in F)=={(12,6,3,2,2)}
    assert not linear_combination([raises(m) for m in F],dict(enumerate(F.values())))
    return F


def check_scalar(F):
    # The type occurs once, so the square map acts by a scalar.
    # Compare its two evaluations on one ordered collection of vectors.
    points = [(1,2,3,5,7),(2,5,-2,3,4),(1,7,4,11,9),(4,2,1,-1,3),(1,1,2,3,-2)]
    b = len(points)
    values = Counter()
    for seq in product(range(b),repeat=b):
        w = tuple(seq.count(j) for j in range(b))
        values[w] += prod(p[j] for p,j in zip(points,seq))*prod(map(factorial,w))
    image = sum(c*prod(values[w] for w in m) for m,c in F.items())
    orig = sum(c*sum(prod(prod(v**d for v,d in zip(p,w)) for p,w in zip(points,perm))
                     for perm in permutations(m)) for m,c in F.items())
    print("scaled source value",orig,"scaled split value",image,flush=True)
    assert orig and not image


if __name__=="__main__":
    f = vector()
    print("type (12,6,3,2,2), residual highest dimension 1, terms",len(f),flush=True)
    check_scalar(f)
    parts = extract(f)
    sizes = Counter(u for u,m in parts)
    # A fixed input weight gives different residual weights for distinct u.
    print("residual terms",len(parts),"rank",len(sizes),
          "by last coordinate",sorted(Counter(u[-1] for u in sizes).items()))
    print("rank after removing the first four letters as a subspace",
          sum(u[-1]>0 for u in sizes))
    assert Counter(u[-1] for u in sizes)=={0:37,1:19,2:7}
