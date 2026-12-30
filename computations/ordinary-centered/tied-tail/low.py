"""Direct exterior checks for the two low-marker eliminations and complement signs."""
from itertools import combinations
from math import factorial
from random import Random

from residues import add, e, ext, mul, pair_power, sign, wedge


def contract(idx, f):
    bit = 1 << idx
    return {k ^ bit: a*sign(bit, k ^ bit) for k, a in f.items() if k & bit}


def component(X, v, w):
    return contract(w, contract(v, X)).get(0, 0)


def C(X, v, w):
    return add(mul(component(X, v, w), X),
               mul(-1, wedge(contract(v, X), contract(w, X))))


def M(X, chi, v, w):
    # c=d=1 and a=-3 normalizes the derivative to -2 alpha^C.
    return add(mul(-3*component(X, v, w), chi),
               wedge(X, contract(w, contract(v, chi))),
               wedge(contract(v, X), contract(w, chi)),
               mul(-1, wedge(contract(w, X), contract(v, chi))))


def dual(form, dim):
    full = (1 << dim)-1
    return {k ^ full: a*sign(k, k ^ full) for k, a in form.items()}


def complement():
    count = 0
    for dim in (8, 12, 14):
        for mask in range(1, 1 << dim):
            t = mask.bit_count()
            v = {mask: 1}
            c = mul((-1)**(dim-t), dual(v, dim))
            if mask & (1 << (dim-1)):
                w = mask ^ (1 << (dim-1))
                assert c == dual({w: 1}, dim-1)
            for i in ext(mask, dim):
                lhs = mul((-1)**(dim-t+1), dual(contract(i, v), dim))
                assert lhs == mul((-1)**t, wedge(e(i), c))
                count += 1
    print("signed complement derivatives", count)


def low():
    rng = Random(18301)
    tests = traces = rates = 0
    for s in range(3, 9):
        dim = 2*s+1
        X = {(1 << i) | (1 << j): rng.randrange(-4, 5)
             for i, j in combinations(range(dim), 2)}
        for v, w in combinations(range(dim), 2):
            for i in range(dim):
                assert M(X, wedge(e(i), X), v, w) == mul(-2, wedge(e(i), C(X, v, w)))
                tests += 1
        # The weak pair is (1,2). Use evaluations at t=0,1,-1 on degree <=2.
        X0 = pair_power(s, 1, 1)
        omega = (1 << dim)-1
        for ids in combinations(range(dim), 3):
            chi = wedge(*(e(i) for i in ids))
            beta = chi.get(7, 0)
            A = []
            F = []
            for t in (0, 1, -1):
                X = add(X0, {6: t})
                Z = dual(wedge(*([X]*s)), dim)
                assert Z == mul(t*factorial(s), e(0))
                J = wedge(chi, *([X]*(s-1))).get(omega, 0)
                eta = add(mul(t*factorial(s), contract(0, chi)), mul(-J, X))
                if t:
                    trace = sum(eta.get(3 << i, 0) * (t if i == 1 else 1)
                                for i in range(1, dim, 2))
                    assert not trace and not contract(0, eta)
                    traces += 1
                A.append(eta.get(6, 0))
                v = 3 + (sum(ids) % (dim-3))
                Y = v+1 if v % 2 else v-1
                F.append(t*factorial(s)*M(X, chi, 0, v).get(6 | (1 << Y), 0))
            assert A[0] == F[0] == 0
            assert A[1]-A[2] == 2*(s-1)*factorial(s-1)*beta
            assert F[1]-F[2] == -2*factorial(s)*beta*component(X0, v, Y)
            rates += 1
    print("second-profile derivative, primitive trace, degeneration tests", tests, traces, rates)


if __name__ == "__main__":
    complement()
    low()
