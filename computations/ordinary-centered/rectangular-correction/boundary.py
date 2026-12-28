"""Compute the connecting map on actual outer Koszul cycles."""
from collections import Counter, defaultdict
from functools import cache
from itertools import combinations
import sys
sys.path.insert(0, "../spinor-transfer")
from kernels import add, clean, mul, positive, string as nonnegative
from character import wedge
sys.path.insert(0, "../even-gap-transfer")
from transfer import PRIME, insert


def string(n):
    return nonnegative(max(0, n))


def kernel(r, c, j):
    N = r*c-r+1
    return add(mul(string(N-3*j+1), wedge(c-3, j)),
               mul(string(N+c-4*j+3), wedge(c-4, j-1)))


def cokernel(r, c, j):
    N = r*c-r+1
    return add(mul(string(N+3*c-3*j), wedge(c-3, j-3)),
               mul(string(N+3*c-4*j-1), wedge(c-4, j-3)))


def image(r, c, j):
    N = r*c-r+1
    return clean(add(mul(string(N-j+1), wedge(c-1, j)), kernel(r, c, j), -1))


def second(c, N, i, l):
    # Ordinary binary transvectant at t^i x^l after dehomogenization.
    return (N*(N-1)*i*(i-1) - 2*(c-1)*(N-1)*i*l + c*(c-1)*l*(l-1))


@cache
def exterior(I):
    # Multiply the alternating polynomial on the j variables by prod(t_i-x).
    if not I:
        return {((), 0): 1}
    s = Counter()
    for (J, dx), v in exterior(I[:-1]).items():
        for j, t in ((I[-1]+1, 0), (I[-1], 1)):
            if not J or J[-1] < j:
                s[J+(j,), dx+t] += v*(-1)**t
    return s


def test(r, c, j):
    N = r*c-r+1
    target = mul(string(N+c-4-j+2), wedge(c-1, j-1))
    im = image(r, c, j)
    assert clean(add(target, im, -1)) == cokernel(r, c, j)
    ranks = Counter()
    bases = defaultdict(dict)
    for I in combinations(range(c), j):
        for u in range(N-j+1):
            col = Counter()
            for (J, dx), v in exterior(I).items():
                for k, i in enumerate(J):
                    val = second(c, N, i, u+dx)
                    if val:
                        l = u+dx+i-2
                        assert 0 <= l <= N+c-4
                        col[J[:k]+J[k+1:], l] += (-1)**k*v*val
            col = {a: v % PRIME for a, v in col.items() if v % PRIME}
            w = N-j+j*(c-1)-2*(u+sum(I))
            for J, l in col:
                assert w == N+c-4+(j-1)*c-2*(l+sum(J))
            if insert(bases[w], col):
                ranks[w] += 1
    assert ranks == Counter({len(im)-1-2*i: t for i, t in enumerate(im) if t})
    return sum(ranks.values())


def main():
    print("prime", PRIME)
    number = 0
    total = 0
    for r in range(3, 7):
        for c in range(r+1, 10):
            v = [test(r, c, j) for j in range(r, c+2)]
            print("r", r, "c", c, "ranks for j from r to c+1", v)
            number += len(v)
            total += sum(v)
        exterior.cache_clear()
    print("maps", number, "sum of ranks", total)
    k = 0
    for r in range(3, 15):
        for c in range(r+1, 26):
            N = r*c-r+1
            for j in range(r, c+2):
                assert positive(kernel(r, c, j)) and positive(cokernel(r, c, j))
                t = mul(string(N+c-j-2), wedge(c-1, j-1))
                assert clean(add(t, image(r, c, j), -1)) == cokernel(r, c, j)
                k += 1
    print("kernel and cokernel identities", k)


if __name__ == "__main__":
    main()
