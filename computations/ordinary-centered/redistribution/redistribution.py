"""Stress the two redistribution procedures using compressed occupancy lists.

Decimal logarithms select the parameters. All list arithmetic, inverse
records and dominance tests after that selection are exact integers.
"""
from collections import Counter
from decimal import Decimal, localcontext
from random import Random


def parameters(a):
    H = a//512
    M = H//8
    both = []
    for prec in (170, 200):
        with localcontext() as ctx:
            ctx.prec = prec
            log = Decimal(a).ln()
            L = int(Decimal(M)/(128*log))
            p = int(128*log)
            both.append((L, p))
    assert both[0] == both[1]
    L, p = both[0]
    return H, M, L, p


def new_degrees(rng, L, K, N, forbid):
    # Deviation is multiplied by K. Endpoints round inwards.
    assert 2*L*K <= N and 4*N <= 13*L*K
    excluded = {x for x in forbid if L <= x <= 4*L}
    assert len(excluded)*128 <= L
    out = []
    rest, dev = N, 0
    for i in range(K-1):
        last = i == K-2
        lo = (4*N-L*K+4*K-1)//(4*K)
        hi = (4*N+L*K)//(4*K)
        if not last:
            if dev >= 0:
                hi = N//K
            else:
                lo = (N+K-1)//K
        assert (hi-lo+1-(2*len(excluded)+1 if last else len(excluded)))*8 >= L
        z = rng.randrange(lo, hi+1)
        while z in excluded or (last and (rest-z in excluded or rest-z == z)):
            z = z+1 if z < hi else lo
        out.append(z)
        excluded.add(z)
        rest -= z
        dev += K*z-N
        if not last:
            assert 4*abs(dev) <= K*L
    out.append(rest)
    assert sum(out) == N and len(set(out)) == K
    assert min(out) >= L and max(out) <= 4*L and not set(out).intersection(forbid)
    return tuple(out)


def dominates(xs, ys):
    # Test every prefix, including those after zero padding.
    a = sorted(xs, reverse=True)
    b = sorted(ys, reverse=True)
    a.extend([0]*(len(b)-len(a)))
    b.extend([0]*(len(a)-len(b)))
    t = 0
    for i, j in zip(a, b):
        t += i-j
        assert t >= 0
    assert t == 0


def balance(a, alpha, r, rng):
    H, M, L, p = parameters(a)
    n = a+1
    l = alpha.total()
    assert 0 <= l <= a-1 and r >= n
    # Impose the degree-list analogue of the necessary convex bound.
    # No particular Schur component of these large lists is assumed.
    assert 2*r-L+sum(max(0, 2*v-L)*k for v, k in alpha.items()) <= L*L//128
    short = 2*l <= H
    cap = H if short else M
    high = tuple(sorted((x for x, k in alpha.items() if x > cap for _ in range(k)),
                        reverse=True))
    h = len(high)
    rem = alpha-Counter(high)
    if short:
        assert h or r > n+H
        rp = n if r > n+H else r
        z = r-rp
    else:
        e = n-2-l
        R = r-e
        z = M+(R-M)%2
        B = R-z
        assert not B%2 and B > 2*M and e >= 0
    T0 = sum(high)+z
    K = T0//(2*L)
    assert M <= T0 <= L**2//128 and K*256 <= L
    assert K*128 >= 60*(p+1) and h*60*(p+1) <= K*128
    batches = []
    if not short:
        eligible = iter(sorted(t for t in rem if t < L and rem[t] >= p))
        t = next(eligible)
        for j in range(0, K-h, p):
            while rem[t] < p:
                t = next(eligible)
            batches.append(t)
            rem[t] -= min(p, K-h-j)

    def expand(batch, size, take):
        for i, t in enumerate(batch):
            yield from (t,)*min(size, take-i*size)

    low = tuple(expand(batches, p, K-h))
    N = T0+sum(low)
    v = new_degrees(rng, L, K, N, set(+rem))
    beta = rem+Counter(v)
    if short:
        dominates(high+((z,) if z else ()), v)
        assert beta.total() <= H and max(beta) <= H and n <= rp <= n+H
        before, after = r, rp
    else:
        dominates((R,)+high+low, (B,)+v)
        assert beta.total() == l and max(beta)*2 < B
        before, after = r, B+e
    assert before+sum(x*c for x, c in alpha.items()) == after+sum(
        x*c for x, c in beta.items())
    assert sum(c for x, c in beta.items() if x >= L)*128 <= L
    # Invert using only the output multiset and Section 7's data.
    record = r, h, high, tuple(batches)
    rr, hh, high_degrees, batch_degrees = record
    restored = beta-Counter(v)
    restored.update(high_degrees)
    restored.update(expand(batch_degrees, p, K-hh))
    assert restored == alpha and r == rr
    # Direct integer test with the count of record entries. No logs here.
    # ((L/128)^K * a^(2 entries))/(L/8)^(K-1) <= a^(-100)
    assert L*a**(100+2*(2+h+len(batches))) <= 8*16**K
    return K, h, len(batches)


def run():
    if not __debug__:
        raise RuntimeError("Run with assertions enabled")
    rng = Random(20261218)
    for exp in (20, 24, 32, 50):
        a = 10**exp
        H, M, L, p = parameters(a)
        rows = []
        for j in range(6):
            r = a+1+(j%2)*(H+1)
            for l in (H//2, H//2+1, a-1):
                occ = Counter({2: l})
                # Put forbidden values where the construction samples.
                for k in range(30):
                    occ[2] -= 1
                    occ[2*L+k] += 1
                if j != 1:
                    for _ in range(j+1):
                        occ[2] -= 1
                        occ[(H if 2*l <= H else M)+rng.randrange(1, L)] += 1
                if 2*l > H:
                    # Repeated batches, a gap in the eligible degrees, and
                    # selected groups close to the cutoff for short rows.
                    m = occ.pop(2)
                    occ[2] = p-1
                    occ[3] = 2*p
                    occ[L//2] = 6*p
                    occ[L-1] = 8*p
                    occ[L//2-1] = m-(17*p-1)
                rows.append(balance(a, occ, r, rng))
        print("10^%d runs=%d L=%d K=%d..%d high<=%d batches<=%d" %
              (exp, len(rows), L, min(k for k,h,f in rows), max(k for k,h,f in rows),
               max(h for k,h,f in rows), max(f for k,h,f in rows)))
        # Strict family in Section 8.1, checked by bounds independent of
        # the number of rows.
        v = 2*(L//4)
        assert 16*a <= L**2//128
        assert (a//2)*v > L*L//256
        assert (a//2)*v+8*a+v+4*a <= a*a-2*a
        print("  baseline=%d tests for the strict family passed" % v)


if __name__ == "__main__":
    run()
