"""Check classical group restrictions by Laurent determinant expansion."""
from collections import Counter
from functools import cache
from neighbor import U, times, genuine, corner


def det(rows, even):
    # Twice the Weyl exponents in descending order.
    n = len(rows)
    steps = range(1 if even else 2, 2*n+1, 2)
    D = {0: {0: 1}}
    for row in rows:
        E = {}
        for mask, v in D.items():
            for i, step in enumerate(steps):
                if mask >> i & 1:
                    continue
                t, rem = divmod(row*step, 2)
                assert rem == 0 and t > 0
                sign = (-1)**((mask >> (i+1)).bit_count())
                dest = E.setdefault(mask | (1 << i), Counter())
                for j, coeff in v.items():
                    dest[j+t] += sign*coeff
                    dest[j-t] -= sign*coeff
        D = {m: {i: v for i, v in a.items() if v} for m, a in E.items()}
    return D[(1 << n)-1]


@cache
def base(n, even):
    rho = tuple(2*i-(not even) for i in range(n, 0, -1))
    return rho, det(rho, even)


def multiply(p, seq):
    v = Counter()
    for j, value in p.items():
        for i, q in enumerate(seq):
            v[j+len(seq)-1-2*i] += value*q
    return {i: j for i, j in v.items() if j}


def main():
    count = Counter()
    for even in (True, False):
        for n in range(1, 8):
            rho, den = base(n, even)
            for x in range(n):
                for r in range(1, 8):
                    y = 2*n-(not even)-x
                    h, w = r+x, r+y
                    mu = tuple(v+2*t for v, t in
                               zip(rho, (r,)+(1,)*x+(0,)*(n-x-1)))
                    num = det(mu, even)
                    c = corner(h, w, r)
                    if even:
                        assert genuine(c) and multiply(den, c) == num
                        count["symplectic restrictions"] += 1
                    else:
                        v = times(U(h+w), c)
                        assert genuine(v) and multiply(den, v) == multiply(num, U(w-h))
                        count["orthogonal restrictions with string"] += 1
                    for j in range(h, w+1):
                        assert genuine(times(U(j), c))
                        count["intermediate string lengths"] += 1
    for k, v in sorted(count.items()):
        print(k, v)


if __name__ == "__main__":
    main()
