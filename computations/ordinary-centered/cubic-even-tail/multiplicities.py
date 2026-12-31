"""Two exact cubic Schur coefficient calculations. Python 3.10+, standard library.

Use Newton and the Weyl alternant for arbitrary rank. Also expand the complete
symmetric function directly as a product of geometric series through rank 4.
No data files or formulas about the expected multiplicities enter the algorithms.
"""
from collections import defaultdict
from functools import cache
from itertools import combinations_with_replacement, permutations


def partitions(n, upper):
    if n == 0:
        yield ()
    for h in range(1, min(upper, n) + 1):
        for rest in partitions(n - h, h):
            yield (h,) + rest


@cache
def triples(d):
    return tuple(combinations_with_replacement(range(d), 3))


def sign_desc(beta):
    inversions = sum(a < b for i, a in enumerate(beta) for b in beta[i+1:])
    return (-1)**inversions


@cache
def newton(lam):
    if not lam:
        return 1
    d = len(lam)
    m, rem = divmod(sum(lam), 3)
    assert not rem
    if d > m:  # By Pieri, m one-row factors have at most m rows.
        return 0
    staircase = range(d-1, -1, -1)
    shifted = tuple(a+b for a, b in zip(lam, staircase))
    total = 0
    for triple in triples(d):
        beta = list(shifted)
        for _ in range(m):
            for i in triple:
                beta[i] -= 1
            if min(beta) < 0:
                break
            if len(set(beta)) != d:
                continue
            mu = tuple(a-b for a, b in zip(sorted(beta, reverse=True), staircase)
                       if a > b)
            total += sign_desc(beta) * newton(mu)
    value, rem = divmod(total, m)
    assert rem == 0 and value >= 0, (lam, total)
    return value


@cache
def all_weights(d, limit):
    """Geometric products, storing the outer degree as the sum divided by 3."""
    table = {(0,)*d: 1}
    for triple in triples(d):
        updated = defaultdict(int)
        for old, multiplicity in table.items():
            weight = list(old)
            for _ in range(limit-sum(old)//3+1):
                updated[tuple(weight)] += multiplicity
                for i in triple:
                    weight[i] += 1
        table = dict(updated)
    return table


def direct(lam, limit):
    d = len(lam)
    table = all_weights(d, limit)
    # Weight shifted by delta - permutation(delta).
    out = 0
    for p in permutations(range(d)):
        inversions = sum(a > b for i, a in enumerate(p) for b in p[i+1:])
        weight = tuple(a+p[i]-i for i, a in enumerate(lam))
        out += (-1)**inversions * table.get(weight, 0)
    return out


def pair_label(h, k, q, j):
    return (h+k+q+3*j, 4+2*q) + (4,)*(k-1) + (2,)*(h-k)


def main():
    if not __debug__:
        raise RuntimeError("Run without -O so that the assertions are checked.")
    limit = 13
    tested = compared = theorem = 0
    zeros = []
    for m in range(1, limit+1):
        count = 0
        for a in range(m):
            for tau in partitions(a, a):
                lam = (3*m-2*a,) + tuple(2*s for s in tau)
                if len(lam) > 1 and lam[1] > lam[0]:
                    continue
                value = newton(lam)
                if len(lam) <= 4:
                    assert direct(lam, limit) == value, lam
                    compared += 1
                exception = (m % 4 == 3 and lam == ((3*m+1)//2, (3*m-1)//2))
                assert (value == 0) == exception, (lam, value)
                if not value:
                    zeros.append(lam)
                if a == m-1:
                    theorem += 1
                tested += 1
                count += 1
        print("Outer degree", m, "labels checked", count)
    print("Total", tested, "including", theorem, "with leading row m+2.")
    print("Also checked by direct weight expansion in ranks 1..4:", compared)
    print("Zeros:", zeros)
    # The pair constructions and every small residual case in the proof.
    for h in range(2, 7):
        values = [newton(pair_label(h, k, 0, 0)) for k in range(2, h+1)]
        assert min(values) > 0
        print("P_0(h, k) h =", h, "k = 2..h", values)
    for h, k in [(2, 2), (3, 2), (3, 3)]:
        values = [newton(pair_label(h, k, q, 1)) for q in range(h+k)]
        assert min(values) > 0
        print("P_1(h, k, 1^q), pair", (h, k), "q = 0..h+k-1", values)
    print("PASS")


if __name__ == "__main__":
    main()
