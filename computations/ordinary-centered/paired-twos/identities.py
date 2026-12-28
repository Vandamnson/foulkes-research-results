"""Clear all factorials and verify the identities in four Laurent variables."""
from collections import defaultdict
from functools import cache


class L(tuple):
    def __new__(cls, *args):
        return tuple.__new__(cls, args)

    def __add__(self, v):
        if isinstance(v, int):
            v = L(0, 0, 0, v)
        return L(*(a+b for a, b in zip(self, v)))

    def __neg__(self):
        return L(*(-v for v in self))

    def __sub__(self, v):
        return self+(-v)


zero = L(0, 0, 0, 0)
X = L(1, 0, 0, 0)
m = L(0, 1, 0, 0)
d = L(0, 0, 1, 0)
Y = X+d
a, b = X+m, Y+m
N = X+b-2


@cache
def expand(row):
    if not row:
        return {zero: 1}
    out = defaultdict(int)
    for k, v in expand(row[:-1]).items():
        out[k+row[-1]] += v
        out[k-row[-1]] -= v
    return {k: v for k, v in out.items() if v}


def check(name, left, right):
    n = max(len(r) for r in left+right)

    def value(terms):
        result = defaultdict(int)
        for r in terms:
            row = tuple(sorted(zero+i if isinstance(i, int) else i
                               for i in r+(1,)*(n-len(r))))
            for k, v in expand(row).items():
                result[k] += v
        return {k: v for k, v in result.items() if v}

    x, y = value(left), value(right)
    assert x == y and x
    print(name, "bracket length", n, "common terms", len(x))


def main():
    # Clear [2][m+1][a][b] and remove the common [m-1][d] T.
    check("subtraction of the single two",
          [(2, X, X-1, Y, Y-1), (m, a, b, X, b+2), (m, a, b, Y-1, a+1)],
          [(2, m, m+1, N+2, N+1), (m+1, a, b, b, X-1), (m+1, a, b, a-1, Y-2)])
    z = [(m-1, d, b, X-1), (m-1, d, a-1, Y-2)]
    A = (m, m-1)
    B = (Y, Y-1)
    L = (m, b-1)
    P = (X, d+1)
    check("four terms", z,
          [(d-2, d+1)+A, (2,)+B, (d-1, X-2)+L, (m-2, b-1)+P])
    check("large gap", z,
          [(X-1, X+d+d)+A, (m-2, m-1)+B,
           (2, d-m, m-1, X, Y), (2, m-1, X, a-1)])
    check("exceptional multiplier", z,
          [(d, d-1)+A, (2, d, b-1, X-1, m-1)])
    check("occupied term",
          [(a, m+2), (-X, 2)],
          [(a+2, m)])
    check("two transfers",
          [(a+1, a+2, Y-1, Y), (-(b+1), b+2, X-1, X)],
          [(d, m+2, b+2, X), (d, m+2, a+1, Y-1)])


if __name__ == "__main__":
    main()
