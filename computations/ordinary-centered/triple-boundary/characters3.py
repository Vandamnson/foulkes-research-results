"""Three-column deficit decomposition compared with ordinary orbit counts."""
from collections import Counter
from functools import cache
from itertools import permutations, product
from math import comb, prod
from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).resolve().parents[1]/"sum-bound"))
from characters import partitions, decompose, orbits

assert __debug__


def sign(perm):
    return (-1)**sum(x > y for i, x in enumerate(perm) for y in perm[i+1:])


def transposed(t):
    return tuple(sum(x >= i for x in t) for i in range(1, max(t, default=0)+1))


def sub(u, d):
    return tuple(x-d for x in u)


@cache
def skew(b, c):
    """s_(b/c) by skew Jacobi-Trudi, putting the rows together by Pieri."""
    out = Counter()
    for perm in permutations(range(3)):
        coeff = Counter({(0, 0, 0): sign(perm)})
        for i, j in enumerate(perm):
            size = b[i]-i-c[j]+j
            if size < 0:
                coeff = Counter()
                break
            result = Counter()
            for (x, y, z), val in coeff.items():
                for v in range(min(size, x-y)+1):
                    for w in range(min(size-v, y-z)+1):
                        result[x+size-v-w, y+v, z+w] += val
            coeff = result
        out.update(coeff)
    assert all(t >= 0 for t in out.values())
    return tuple((tau, v) for tau, v in out.items() if v)


def lists(n, h):
    """h is the three heights in decreasing order."""
    beta = tuple(n-2-u for u in h[::-1])
    for r in range(beta[-1]+1):
        b = sub(beta, r)
        for s in range(sum(b)//2+1):
            for alpha in partitions(s, 3):
                alpha = tuple(alpha)+(0,)*(3-len(alpha))
                dual = tuple(s-v for v in alpha[::-1])
                if not all(x >= y for x, y in zip(b, dual)):
                    continue
                for tau, c in skew(b, dual):
                    k = n-s-r-sum(tau)
                    assert k == sum(h)-2*n+6+s+2*r
                    yield r, alpha, tau, k, c


def machine(f, bits):
    q = 1 << bits

    @cache
    def row(d, j):
        if min(d, j) < 0:
            return 0
        if min(d, j) == 0:
            return 1
        return row(d, j-1)+(row(d-1, j) << (j*bits))

    @cache
    def schur(tau, m):
        return sum(sign(p)*prod(row(m-1, x-j+p[j]) for j, x in enumerate(tau))
                   for p in permutations(range(len(tau))))

    @cache
    def ext(n, k):
        if k < 0 or k > n:
            return 0
        return row(n-k, k) << (bits*(k*(k-1)//2))

    @cache
    def conjugate(alpha):
        return sum(sign(p)*prod(ext(f, x-j+p[j]) for j, x in enumerate(alpha))
                   for p in permutations(range(3)))

    @cache
    def inverse(j):
        return (-1)**j*((q**(j+1)-1)//(q-1))

    @cache
    def crossed(tau, k):
        val = 0
        for j in product(*(range(x+3-i) for i, x in enumerate(tau))):
            t = tuple(x-y for x, y in zip(tau, j))
            if 0 <= k+sum(j) <= f-2:
                val += prod(inverse(y) for y in j)*schur(t, f-1)*ext(f-2, k+sum(j))
        return val

    def piece(r, alpha, tau, k, c):
        return (1-q)*c*row(f, r)*conjugate(alpha)*crossed(tau, k)

    return piece


def digit(x, bits, B):
    # Round away any carries from negative lower digits.
    shift = bits*(B-3)
    y = ((x+(1 << (shift-1) if shift else 0)) >> shift) % (1 << bits)
    return y if y < 1 << (bits-1) else y-(1 << bits)


def run(n, f):
    # A bound for the final signed digits from the eight subset products,
    # six inverse factors, two Weyl alternants and at most n occupied sites.
    bound = comb(8*(f+1)+n, n)*comb(n+2, 2)**3*12
    bits = bound.bit_length()+2
    piece = machine(f, bits)
    direct = decompose(list(partitions(n*f, n)), lambda w: orbits(w, f, f)[n])
    values = {}
    stats = Counter()
    for shape, actual in direct.items():
        if len(shape) < 2 or shape[1] < 3 or max(shape[2:], default=0) > 3:
            continue
        h = tuple(sum(x >= j for x in shape[2:]) for j in range(1, 4))
        if h not in values:
            total = 0
            for row in lists(n, h):
                value = piece(*row)
                stats['lists'] += 1
                stats['negative k'] += row[3] < 0 and value != 0
                stats['lr'] += row[-1] > 1
                total += value
            values[h] = total
        fitted = digit(values[h], bits, shape[1])
        assert fitted == actual, (n, f, shape, fitted, actual)
        stats['shapes'] += 1
        stats['positive'] += fitted > 0
        stats['tied'] += len(set(h)) < 3
    print(n, f, dict(stats))
    return stats


if __name__ == "__main__":
    result = Counter()
    for n, f in ((3, 5), (4, 4), (4, 5), (5, 4), (5, 5), (6, 3), (6, 4), (7, 3)):
        result.update(run(n, f))
    print("combined", dict(result))
    check = 0
    multi = 0
    for n in range(4, 11):
        for h in product(range(1, n-1), repeat=3):
            if tuple(sorted(h, reverse=True)) != h:
                continue
            left = set(lists(n, h))
            right = set(lists(n+1, h))
            assert {(r+1, a, t, k, c) for r, a, t, k, c in left} == {
                    v for v in right if v[0] > 0}
            check += len(left)
            multi += sum(row[-1] > 1 for row in left)
    print("matches under a change of the outer count", check, "nontrivial LR weights", multi)
