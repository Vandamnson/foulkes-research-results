"""Ordered Capelli operators, computed in two rational matrix models."""
from itertools import combinations, permutations
from math import prod


def scaled(v, c):
    return {m: c * a for m, a in v.items() if a * c}


def add(out, v, c=1):
    for m, a in v.items():
        z = out.get(m, 0) + c * a
        if z:
            out[m] = z
        else:
            out.pop(m, None)
    return out


def tensor(v, i, j):
    """H_ij on Sym^p(V) times Sym^p(V*)."""
    out = {}
    for (x, y), c in v.items():
        if x[j]:
            m = list(x)
            m[j] -= 1
            m[i] += 1
            add(out, {(tuple(m), y): c * x[j]})
        if y[i]:
            m = list(y)
            m[i] -= 1
            m[j] += 1
            add(out, {(x, tuple(m)): -c * y[i]})
    return out


def wedge(v, i, j):
    """H_ij on second exterior power times its dual."""
    out = {}
    for (x, y), c in v.items():
        for (a, b, m, t) in ((i, j, x, 1), (j, i, y, -1)):
            if b not in m or (a != b and a in m):
                continue
            r = tuple(a if z == b else z for z in m)
            s = 1 if r[0] < r[1] else -1
            k = tuple(sorted(r))
            add(out, {(k, y) if t == 1 else (x, k): t * s * c})
    return out


def determinant(I, u, op, v):
    """cdet(e_ij + (u+k-1-j) delta_ij) for j=1,...,k on I."""
    state = {(): v}
    for j in range(len(I)-1, -1, -1):
        new = {}
        for taken, w in state.items():
            for i in range(len(I)):
                if i in taken:
                    continue
                sign = (-1)**sum(r < i for r in taken)
                key = tuple(sorted(taken+(i,)))
                q = op(w, I[i], I[j])
                if i == j:
                    add(q, w, u+len(I)-2-j)
                if q:
                    add(new.setdefault(key, {}), q, sign)
        state = new
    return state.get(tuple(range(len(I))), {})


def verify(n, op, v, weight=None, disjoint=False):
    J = tuple(range(n))
    if disjoint:
        assert all(not op(op(v, i, j), k, l)
                   for i, j, k, l in permutations(J, 4))
    Z = []
    for k in range(n+1):
        w = {}
        for I in combinations(J, k):
            c = determinant(I, 0, op, v)
            if disjoint and k >= 3:
                assert not c
            add(w, c)
        Z.append(w)
    for u in range(n+1):
        lhs = determinant(J, u, op, v)
        rhs = {}
        for k, w in enumerate(Z):
            add(rhs, w, prod(range(u, u+n-k)))
        assert lhs == rhs
        if weight is not None:
            assert lhs == scaled(v, prod(x+u+n-2-i for i, x in enumerate(weight)))
    return Z


def main():
    for n in range(4, 9):
        for p in (1, 2, 4):
            x = (p,)+(0,)*(n-1)
            verify(n, tensor, {(x, x): 1}, disjoint=True)
            lam = (p,)+(0,)*(n-2)+(-p,)
            verify(n, tensor, {(x, x[::-1]): 1}, weight=lam)
        # A negative control with two positive and two negative parts.
        w = ((0, 1), (0, 1))
        Z = verify(n, wedge, {w: 1})
        assert Z[3] or Z[4]
        top = ((0, 1), (n-2, n-1))
        lam = (1, 1)+(0,)*(n-4)+(-1, -1)
        verify(n, wedge, {top: 1}, weight=lam)
        print(n, "ordered operators agree, nonzero control at",
              [k for k in (3, 4) if Z[k]], flush=True)


if __name__ == "__main__":
    main()
