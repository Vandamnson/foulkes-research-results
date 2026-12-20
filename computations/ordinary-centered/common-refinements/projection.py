"""Check the projected elementary polynomial by solving the raising equations."""
from collections import Counter
from fractions import Fraction as Q
from math import comb, factorial, prod

assert __debug__


def profiles(n, d, m):
    if d == 0:
        yield (0,)*n
    elif n and d <= n*m:
        for i in range(1, min(d, m)+1):
            for tail in profiles(n-1, d-i, i):
                yield (i,)+tail


def shift(v, step, m):
    # Orbit averages. Apply E for -1 or F for +1 to a symmetric monomial.
    ans = Counter()
    for u, c in v.items():
        for i, k in enumerate(u):
            t = k if step == -1 else m-k
            if t:
                seq = u[:i]+(k+step,)+u[i+1:]
                ans[tuple(sorted(seq, reverse=True))] += t*c
    return ans


def solve(rows):
    # Exact Gaussian elimination with one right-hand side.
    n = len(rows)
    for j in range(n):
        k = next(i for i in range(j,n) if rows[i][j])
        rows[j], rows[k] = rows[k], rows[j]
        rows[j] = [Q(v, rows[j][j]) for v in rows[j]]
        for i in range(n):
            if i != j and rows[i][j]:
                t = rows[i][j]
                rows[i] = [x-t*y for x,y in zip(rows[i], rows[j])]
    return [r[-1] for r in rows]


def projection(a,b):
    # Subtract Fz with EFz = E e_b. No explicit projector formula used.
    all_one = {(1,)*b: Q(1)}
    basis = list(profiles(b, b-1, a))
    matrix = [shift(shift({z: 1}, 1, a), -1, a) for z in basis]
    rhs = shift(all_one, -1, a)
    v = solve([[col[z] for col in matrix]+[rhs[z]] for z in basis])
    result = Counter(all_one)
    result.subtract(shift(dict(zip(basis, v)), 1, a))
    assert not any(shift(result,-1,a).values())
    return result


def integral(a,b,g):
    # Expand product (g_i/a - t), integrate powers against (1-t)^H.
    co = [Q(1)]
    for k in g:
        co = [Q(k,a)*x-y for x,y in zip(co+[0],[0]+co)]
    H = (a-2)*b
    return prod(comb(a,i) for i in g)*sum(z*Q(factorial(j)*factorial(H+1),
                                                 factorial(j+H+1))
                                              for j,z in enumerate(co))


def check(a,h):
    b = a*h+1
    projected = projection(a,b)
    table = {}
    for g in profiles(b, b, a):
        orbit = factorial(b)//prod(factorial(t) for t in Counter(g).values())
        actual = Q(projected[g], orbit)
        assert actual == integral(a,b,g)
        table[tuple(i for i in g if i)] = actual
    assert table[(a,)*h+(1,)] == 0
    split = [table[(a,)*(h-1)+(a+1-j,j)] for j in range(2, (a+1)//2+1)]
    assert all((-1)**(b-h-1)*v>0 for v in split)
    exchange = table[(a,)*(h-1)+(a-1,1,1)]
    assert 2*split[0]+(b-h-1)*exchange == 0
    print((a,b), len(table), split[0], exchange)
    return len(table)


def moments(a,b,l):
    q = b-l*a
    c = Q(1,a)
    alpha,beta = (a-1)*l+1, (a-2)*b+l+1
    H = (a-2)*b
    m = Q(factorial(alpha-1)*factorial(beta-1), factorial(alpha+beta-1))
    last = Q(0)
    for j in range(q):
        val = ((q-1-j)*(1-2*c)*m+j*c*(1-c)*last)/(alpha+beta+j)
        last, m = m, val
    assert m >= 0 and (m == 0) == (q == 1)
    g = (a,)*l+(1,)*q+(0,)*((a-1)*l)
    assert len(g)==b
    assert integral(a,b,g)==(-1)**((a-1)*l)*(H+1)*a**q*m


if __name__ == "__main__":
    print("(a,b)  number of coefficients  split at j=2  exchange")
    pairs = [(a,h) for a in range(3,12) for h in range(1,6) if a*h+1 <= 16]
    total = sum(check(a,h) for a,h in pairs)
    print(len(pairs), "pairs and", total, "rational coefficients verified")
    count = 0
    for a in range(3,13):
        for b in range(a,30):
            for l in range(1, b//a+1):
                moments(a,b,l)
                count += 1
    print(count, "moment recurrences and signs verified")
