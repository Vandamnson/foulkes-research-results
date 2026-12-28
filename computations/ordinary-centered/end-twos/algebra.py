"""Binary tests for the two initial site counts and the Koszul regrouping."""
import sys
sys.path.insert(0, "../common-roots")
from cluster import G, mul, hw, add
assert __debug__


def clean(f):
    while f and not f[0]:
        f = f[1:-1]
    return f


def total(terms):
    ans = ()
    for f, sign in terms:
        if f:
            ans = add(ans, f, sign)
    return clean(ans)


def prod(*factors):
    f = (1,)
    for g in factors:
        f = mul(f, g)
    return f


def bracket(j):
    return (1,)*max(0, j)


def E(m, i):
    return G(i, m-i)


def genuine(f):
    assert min(hw(f).values(), default=0) >= 0
    return f


def relation(v, w, J):
    M = v+w+2
    if J == 0:
        for h in range(w+1):
            yield h-2, prod(bracket(w+1-h), E(M, h)), (-1)**(w-h)
    elif J == 1:
        for h in range(-2, w+1):
            K = total([(prod(bracket(w+2), E(M+2, h+2)), 1),
                       (prod(bracket(2*M+w+2-2*h), E(M, h)), -1)])
            yield h, genuine(K), (-1)**(w-h)
    elif J <= v:
        rho = w+1+J
        for h in range(rho+1):
            c = h*(J+1)-2*M-rho
            if h == rho:
                c = max(0, c)
            yield h, prod(bracket(abs(c)), E(M, h)), (-1)**(rho-h)*(1 if c >= 0 else -1)


def D(s, j, x, y):
    return total([(prod(G(s+x, y), G(s, x+j)), 1),
                  (prod(G(s+y, x), G(s, y+j)), -1)])


def comparison(v, w, J, x, y):
    s = v+w+2+J
    return total((prod(f, D(s, h, x, y)), sign) for h, f, sign in relation(v, w, J))


def regroup(v, w, J, x, y):
    M = v+w+2
    rho, k = w+1+J, v+1-J
    K, d = rho*J-2*M, x+y
    terms = []
    for i in range(1, min(y, rho)+1):
        n, S = M-i, M-i+J
        row = []
        for l in range(k, n+1):
            b = K-(J+1)*(l-k)
            if l == k:
                b = max(b, 0)
            row.append((prod(E(n, l), G(S, d+rho+k-l), bracket(abs(b))),
                        (-1)**(l-k)*(1 if b >= 0 else -1)))
        R = genuine(total(row))
        f = hw(R)
        if K:
            assert f.get(0, 0) <= f.get(2, 0)+(abs(K) == 1)*f.get(4, 0)
        T = total([(E(d, x+i), 1), (E(d, x-i), -1)])
        terms.append((genuine(prod(R, T, E(M, i))), 1))
    return total(terms)


def firstpair(M, x, y):
    s = M+1
    A = total([(comparison(M-3, 1, 0, x+1, y+1), 1),
               (comparison(M-3, 1, 1, x, y), 1)])
    R = genuine(total([(prod(bracket(M+2), G(2, M-3)), 1), (bracket(M+2), -1)]))
    B = total([(prod(R, D(s, 1, x, y)), 1),
               (prod(bracket(M+2), D(M, -1, x+1, y+1)), -1),
               (prod(bracket(s+x+y-2), D(M-1, -1, x+1, y+1)), -1)])
    assert genuine(A) == B


if __name__ == "__main__":
    count = 0
    for M in range(4, 17):
        for x in range(5):
            for d in (1, 2, 3, 5):
                firstpair(M, x, x+d)
                count += 1
    print("two initial sites at w=1", count, flush=True)
    count = 0
    cases = set()
    for v, w in [(2, 1), (4, 1), (5, 2), (6, 1), (6, 3), (7, 5), (8, 8)]:
        for J in range(2, v+1):
            cases.add((w+1+J)*J-2*(v+w+2))
            for x, y in [(0, 1), (1, 2), (2, 3), (2, 5), (3, 5), (4, 5)]:
                assert comparison(v, w, J, x, y) == regroup(v, w, J, x, y)
                count += 1
    print("regroupings", count, "cutoff values", sorted(cases))
    assert {-1, 0, 1} <= cases
