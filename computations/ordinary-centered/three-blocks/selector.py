"""Expand det^4, differentiate as prescribed by each block and test (8)."""
from collections import defaultdict
from itertools import product, combinations, permutations
from math import prod
from schedule import lists

assert __debug__


def term(p):
    return tuple(int(p[i] == j) for j in range(4) for i in range(4))


def sign(p):
    return (-1)**sum(a > b for i,a in enumerate(p) for b in p[i+1:])


det = {term(p):sign(p) for p in permutations(range(4))}
tab = {(0,)*16:1}
for _ in range(4):
    new = defaultdict(int)
    for x,a in tab.items():
        for y,b in det.items():
            new[tuple(i+j for i,j in zip(x,y))] += a*b
    tab = {m:c for m,c in new.items() if c}
norm = tab[(1,)*16]
print("det4^4 monomials", len(tab), "coefficient", norm)
assert norm == 576
rows = lists(4,4)
print("donors", rows)
for first in (0,4,8):
    # Column-major arrays. Differentiate all terms, then retain every
    # squarefree term in the derivative, including possible wrong supports.
    mask = tuple(int(first+j in rows[i]) for j in range(4) for i in range(4))
    derivative = {}
    for m,a in tab.items():
        b = a*prod(i for i,j in zip(m,mask) if j)
        if not b:
            continue
        powers = tuple(i-j for i,j in zip(m,mask))
        if max(powers) <= 1:
            derivative[powers] = b
    choices = [tuple(combinations(range(4),sum(mask[4*i:4*i+4])))
               for i in range(4)]
    count = hits = 0
    for H in product(*choices):
        h = tuple(int(i in col) for col in H for i in range(4))
        val = derivative.get(tuple(1-i for i in h),0)
        assert val == norm*(h == mask)
        hits += int(bool(val))
        count += 1
    assert len(derivative) == hits == 1
    print("block", first//4, "Taylor supports",count,"survivors",hits)
