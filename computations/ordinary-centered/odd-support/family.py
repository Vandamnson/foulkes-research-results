"""Check the three multiplier types and the adjacent family."""
from itertools import combinations_with_replacement
from math import comb
from pathlib import Path
import runpy


def sign(word):
    return (-1)**sum(i > j for p, i in enumerate(word) for j in word[p+1:])


def shape(n):
    k = 168
    B, C, z = 35*comb(k, 2), 35*(k-1)-4, 4*k+32
    a = 10+B+z+336*n
    b, c = a+1, a+3
    h, l = C+3*n, 56*n+z
    assert a-4 > h+l > h > 0 and c % 2 == 1
    assert c*(a-4)+k*h+3*l == a*b
    assert k*h+3*l == 2*a+12
    assert 2*(h+l) < a
    assert k*h+3*l+2*(a-4)-4*(h+l) > a
    assert 5+B-k+9*14*n+5*z//4+70*3*n == c
    assert 10+B+12*14*n+z+56*3*n == a
    assert (C+56*n+z+3*n, C+3*n) == (h+l, h)
    return a, b, c, h, l


if __name__ == "__main__":
    root = Path(__file__).resolve().parent.parent
    cubic = runpy.run_path(str(root/"odd-dual"/"family.py"))["mult"](4, 4)
    quintic = runpy.run_path(str(root/"odd-triples"/"family.py"))["single"](4, 5, 8)
    assert cubic == 14 and quintic > 0
    print("cubic and quintic multiplicities", cubic, quintic)
    forms = list(combinations_with_replacement(range(4), 5))
    assert len(forms) == 56 and [sum(v.count(i) for v in forms) for i in range(4)] == [70]*4
    v = list(range(168))
    for i in range(55):
        l = 3*i
        swapped = v[:l]+v[l+3:l+6]+v[l:l+3]+v[l+6:]
        assert sign(swapped) == -1
    print("triple column length", len(forms), "adjacent block transpositions", 55)
    print("first a b c h l", *shape(1))
    for n in range(1, 10001):
        shape(n)
    print("family sizes", 10000)
