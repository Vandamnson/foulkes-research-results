"""Exact checks of (1), (4), (7) and the two or four first corrections.

The ordinary comparison uses Newton's recurrence on weights of symmetric
or exterior powers. The mixed calculation builds the graded monomial
generating functions with simultaneous truncation in both remainders.
"""
from collections import Counter
from functools import lru_cache
from itertools import permutations, product
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).absolute().parents[1] / "mixed-complements"))
from characters import add, comp, dual, mon, parts, typical_quotient, unit


@lru_cache(None)
def exponent_lists(d, rank):
    return tuple(comp(d, rank))


@lru_cache(None)
def direct_weight(d, b, ext, lam):
    """Newton recurrence for a symmetric or exterior power of ordinary Sym^d."""
    if not b:
        return int(not any(lam))
    if b == 1:
        return int(sum(lam) == d)
    ans = 0
    # The j-th power sum has one term for each composition of d, scaled by j.
    for j in range(1, b+1):
        sign = -1 if ext and not j % 2 else 1
        for alpha in exponent_lists(d, len(lam)):
            rem = [x - j*y for x, y in zip(lam, alpha)]
            if min(rem) >= 0:
                rem = tuple(sorted((x for x in rem if x), reverse=True))
                ans += sign*direct_weight(d, b-j, ext, rem)
    assert ans >= 0 and ans % b == 0
    return ans // b


@lru_cache(None)
def alternant(lam):
    """List the signed weights giving a Schur coefficient."""
    for_perm = []
    for p in permutations(range(len(lam))):
        wt = tuple(x+j-i for i, (x, j) in enumerate(zip(lam, p)))
        sign = (-1)**sum(x > y for i, x in enumerate(p) for y in p[i+1:])
        for_perm.append((wt, sign))
    return for_perm


@lru_cache(None)
def direct(d, b, ext, shape):
    ans = 0
    for wt, sign in alternant(shape):
        if min(wt) < 0:
            continue
        key = tuple(sorted((x for x in wt if x), reverse=True))
        ans += sign*direct_weight(d, b, ext, key)
    assert ans >= 0
    return ans


def extract(char, tau, nu, zeta, kappa):
    ans = 0
    for (x, a), (y, b), (z, c), (r, d) in product(
            *map(alternant, (tau, nu, zeta, kappa))):
        ans += a*b*c*d*char[x+y+z+r]
    return ans


def mixed(s, b, n, k, B, N, ext):
    # Use B and N auxiliary variables so all partitions up to the cutoffs fit.
    m = n + k
    rank = m + B + N

    def fits(v, l, h):
        return sum(v[m:m+B]) + l <= B and sum(v[m+B:]) + h <= N

    K = [unit(rank)] + [Counter() for _ in range(b)]
    for l, h in product(range(B+1), range(N+1)):
        # Include W at (0,0).
        if s+h < l:
            continue
        for (w, odd), z, r in product(mon(s+h-l, n, k, 0), comp(l, B), comp(h, N)):
            wt = w + z + r
            levels = range(b, 0, -1) if ext ^ odd else range(1, b+1)
            for p in levels:
                for v, c in K[p-1].items():
                    if fits(v, l, h):
                        K[p][add(v, wt)] += c
    q, typical, atypical = typical_quotient(K[b], n, k, B+N)

    positive = q

    def correct(f, i, j, dual_first, geometric):
        # Multiply by either 1-t or (1+t)^(-1) for this pair of letters.
        l, h = int(m <= i < m+B or j < m+B), int(j >= m+B)
        wt = tuple((u == j) + (-1 if dual_first else 1)*(u == i)
                   for u in range(rank))
        new = f.copy()
        for v, c in f.items():
            while fits(v, l, h):
                v, c = add(v, wt), -c
                new[v] += c
                if not geometric:
                    break
        return Counter({v:c for v, c in new.items() if c})

    # D(x^-1,z), E(y^-1,z), D(x,r), E(y,r).
    for i in range(m):
        for j in range(m, rank):
            q = correct(q, i, j, j < m+B, i >= n)
    without = q
    for i in range(m, m+B):
        for j in range(m+B, rank):
            q = correct(q, i, j, False, False)
    return K[b], positive, q, without, typical, atypical


def neighbors(lam, delta):
    for i in range(len(lam)):
        v = list(lam)
        v[i] += delta
        if v[-1] >= 0 and v == sorted(v, reverse=True):
            yield tuple(v)


def first_corrections(positive, tau, nu, zeta, kappa):
    # Apply single-box Pieri to the two or four target spaces.
    ans = 0
    for z in neighbors(zeta, -1):
        for x in neighbors(tau, 1):
            ans += extract(positive, x, nu, z, kappa)
        for y in neighbors(nu, 1):
            ans += extract(positive, tau, y, z, kappa)
    for r in neighbors(kappa, -1):
        for x in neighbors(tau, -1):
            ans += extract(positive, x, nu, zeta, r)
        for y in neighbors(nu, -1):
            ans += extract(positive, tau, y, zeta, r)
    return ans


def compare(s, b, n, k, B, N, ext):
    raw, positive, result, without, typical, atypical = mixed(s, b, n, k, B, N, ext)
    counts = Counter()
    for total in range(N+1):
        for kappa in parts(total, N):
            length = sum(v > 0 for v in kappa)
            L = max(kappa, default=0)
            for theta in parts(b*s+total, b-length):
                tau = (theta+(0,)*n)[:n]
                nu = (dual(theta[n:]) + (0,)*k)[:k]
                tail = tuple(x-k for x in theta[n:] if x > k)
                size = sum(tail)
                if size > B or tau[-1] < k:
                    continue
                zeta = tail + (0,)*(B-len(tail))
                rho = theta + tuple(-x for x in reversed(kappa[:length]))
                shape = tuple(x+L for x in rho if x+L)
                assert len(rho) == b and sum(shape) == b*(s+L)
                labels = (tau, nu, zeta, kappa)
                wanted = direct(s+L, b, ext ^ (L % 2), shape)
                source = extract(raw, *labels)
                assert source >= wanted, (s, b, n, k, ext, rho, source, wanted)
                counts['unsigned'] += 1
                counts['strict unsigned'] += int(source > wanted)
                # Actual source parameters a=b (here), outer gap one,
                # comparison degree s+1, width q=b+s+1.
                q = b+s+1
                if theta[0] <= q and ext == q % 2:
                    counts['source applications'] += 1
                    counts['positive source'] += int(wanted > 0)
                if not k or tau[-1] > k or nu[-1]:
                    r0 = extract(positive, *labels)
                    r1 = first_corrections(positive, *labels)
                    assert r1 >= 0 and r0-r1 <= wanted <= r0, (
                        s, b, n, k, ext, rho, r0, r1, wanted)
                    counts['first differential'] += 1
                    counts['positive lower bound'] += int(r0 > r1)
                    counts['nonzero corrections'] += int(r1 > 0)
                if k and tau[-1] < k+length and nu[-1] < L:
                    continue
                got = extract(result, *labels)
                assert got == wanted, (s, b, n, k, ext, rho, got, wanted)
                counts['tests'] += 1
                counts['positive'] += int(got > 0)
                if tau[-1] > k+size+2*total and (not k or nu[-1] > size) and (
                        not L or b-n-length > size):
                    counts['separated'] += 1
                if total and size:
                    counts['both'] += 1
                    counts['both positive'] += int(got > 0)
                    counts['both nonrow'] += int(len(tail) > 1 and length > 1)
                    counts['both nonrow positive'] += int(
                        got > 0 and len(tail) > 1 and length > 1)
                    bare = extract(without, *labels)
                    counts['cross changed'] += int(got != bare)
                if L % 2:
                    counts['flipped'] += 1
                    counts['flip changed'] += int(direct(s+L, b, ext, shape) != got)
    counts['typical'] = typical
    counts['atypical'] = atypical
    return counts


if __name__ == "__main__":
    cases = [
        (2,6,1,0,2,2), (2,6,1,1,2,2), (3,4,1,2,1,1),
        (3,5,2,0,1,1), (3,5,2,1,1,1), (3,6,1,2,2,2),
        (3,7,2,0,2,2), (3,7,2,1,2,2), (3,6,2,2,1,2),
        (3,5,3,0,1,1), (4,5,2,2,1,1),
    ]
    totals = Counter()
    print("s b n k B N exterior, identity, first differential, unsigned")
    for args, ext in product(cases, (0, 1)):
        vals = compare(*args, ext)
        print(*args, ext, vals['tests'], vals['first differential'], vals['unsigned'], flush=True)
        totals += vals
    for name in sorted(totals):
        print(name, totals[name])
