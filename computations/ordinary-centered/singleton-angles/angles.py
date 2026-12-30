"""Independent exact tests of labelled transfers in Proof.md Section 3, stdlib only.

Run with Python 3.10+. All highest spaces are kernels of the individual
simple-root operators on the indicated monomial weight. Gram matrices use
factorial (Fischer) weights and their signs are checked over the rationals.
No assumptions about the dimensions or angles of those spaces enter their
construction. A final example deliberately drops a hypothesis.
"""
from collections import Counter
from fractions import Fraction as Q
from functools import lru_cache
from itertools import combinations
from math import comb as C, factorial as fac, prod


assert __debug__


@lru_cache(None)
def split(weight, amount):
    """All sub-multiindices, together with binomial coefficients."""
    if len(weight) == 1:
        return (((amount,), C(weight[0], amount)),) if 0 <= amount <= weight[0] else ()
    return tuple(
        ((i,) + suffix, C(weight[0], i)*z)
        for i in range(max(0, amount-sum(weight[1:])), min(amount, weight[0])+1)
        for suffix, z in split(weight[1:], amount-i)
    )


def minus(a, b):
    return tuple(x-y for x, y in zip(a, b))


def plus(a, b):
    return tuple(x+y for x, y in zip(a, b))


def weight_basis(shape, weight):
    """Enumerate from the smallest remaining position. Slot indices fixed."""
    assert sum(shape) == sum(weight)
    if len(shape) == 1:
        yield (weight,)
        return
    low = min(range(len(shape)), key=shape.__getitem__)
    for head, _ in split(weight, shape[low]):
        for rest in weight_basis(shape[:low]+shape[low+1:], minus(weight, head)):
            yield rest[:low] + (head,) + rest[low:]


def prune(v):
    return {a: b for a, b in v.items() if b}


def accumulate(v, w, coefficient):
    for a, b in w.items():
        v[a] = v.get(a, 0) + coefficient*b
        if not v[a]:
            del v[a]


def transfer(v, to, source, power):
    """The divided power E_{to,source}^{(power)} on a sparse polynomial."""
    out = Counter()
    for mon, coef in v.items():
        for part, z in split(mon[source], power):
            end = list(mon)
            end[to] = plus(mon[to], part)
            end[source] = minus(mon[source], part)
            out[tuple(end)] += z*coef
    return prune(out)


def swap(v, a, b):
    def switched(mon):
        end = list(mon)
        end[a], end[b] = mon[b], mon[a]
        return tuple(end)
    return {switched(mon):coef for mon, coef in v.items()}


def raises(mon):
    """Joint matrix of simple raising operators, indexed by root and target."""
    out = Counter()
    for i, w in enumerate(mon):
        for j in range(1, len(w)):
            if w[j]:
                end = list(mon)
                e = list(w)
                e[j-1] += 1
                e[j] -= 1
                end[i] = tuple(e)
                out[j, tuple(end)] += w[j]
    return out


def eliminate(columns, track=False):
    pivots, kernel = {}, []
    for idx, vec in columns:
        v = dict(vec)
        history = {idx: 1} if track else {}
        while v:
            j = max(v)
            if j in pivots:
                old, memo = pivots[j]
                scale = -Q(v[j], old[j])
                accumulate(v, old, scale)
                accumulate(history, memo, scale)
            else:
                pivots[j] = v, history
                break
        else:
            if track:
                kernel.append(history)
    return len(pivots), kernel


def rank(vectors):
    return eliminate(enumerate(vectors))[0]


def highest(shape, wt):
    return eliminate(((m, raises(m)) for m in weight_basis(shape, wt)), True)[1]


@lru_cache(None)
def norm_weight(mon):
    return prod(fac(k) for w in mon for k in w)


def dot(v, w):
    return sum((c*w[m]*norm_weight(m) for m, c in v.items() if m in w), 0)


def gram(vectors):
    return [[dot(v,w) for w in vectors] for v in vectors]


def check_psd(M, strict=False):
    """Rational symmetric elimination, allowing a zero row when semidefinite."""
    M = [row[:] for row in M]
    assert M == [list(row) for row in zip(*M)]
    n = len(M)
    for i in range(n):
        a = M[i][i]
        if not a and not strict:
            assert all(not x for x in M[i][i:])
            continue
        assert a > 0
        for j in range(i+1, n):
            if M[j][i]:
                v = Q(M[j][i], a)
                for k in range(i+1, n):
                    M[j][k] -= v*M[i][k]


def check_bound(A, B, mixed, bound_squared):
    """|u^t mixed v|^2 <= bound_squared (u^t A u) (v^t B v)."""
    check_psd([[bound_squared*z for z in row]+mixed[i] for i,row in enumerate(A)] +
              [[r[i] for r in mixed]+row for i,row in enumerate(B)])


def check_strings():
    count = 0
    for p in range(1,13):
        for q in range(9):
            for s in range(min(p,q)+1):
                v = {((p-r,r),(q-s+r,s-r)):(-1)**r*C(s,r)
                     for r in range(s+1)}
                for l in range(1,p+1):
                    image = transfer(v,1,0,l)
                    assert dot(image,image)==C(p-s,l)*C(q-s+l,l)*dot(v,v)
                    count += 1
    print(f"Two-position highest-string norm equalities checked: {count}")


def Rb(i,x,H,l,b):
    return Q(C(H,b)*C(i-x+H+b,b)*C(x-b,l-b),C(i-x+l,l))


def check_case(i, xs, mu, guaranteed=True, r0=None):
    l = len(xs) if r0 is None else r0
    H = mu[0]-i
    assert len(mu)-1 <= len(xs) and sum(mu)==i+sum(xs)-l and min(xs)>=l

    if guaranteed:
        assert l>=3 and 3*len(xs)<=4*l
        assert H>=0 and ((3*H<=l and max(xs)*7<=i) or
                         (8*H<=l and max(xs)*5<=i))
    entries, images, grams = {}, {}, {}
    for A, x in enumerate(xs,1):
        shape = [i]+list(xs)
        shape[A] -= l
        V = highest(tuple(shape),mu)
        entries[A] = V
        U = [transfer(v,A,0,l) for v in V]
        other = [transfer(swap(v,A,0),0,A,i-x) for v in V]
        assert rank(U)==rank(other)==rank(U+other)==len(V)
        images[A] = U
        G = grams[A] = gram(U)
        lower = C(i-x+l,l)
        check_psd([[G[r][s]-lower*dot(v,w) for s,w in enumerate(V)]
                   for r,v in enumerate(V)])
    full = [u for U in images.values() for u in U]
    assert all(entries.values())
    r = rank(full)
    terms = 0
    max_estimate = Q(0)
    for A,B in combinations(entries,2):
        U, W = images[A], images[B]
        V, Z = entries[A], entries[B]
        corr = [[dot(u,w) for w in W] for u in U]
        reconstructed = [[0]*len(W) for _ in U]
        estimate = Q(0)
        for b in range(l+1):
            left = [transfer(v,0,B,b) for v in V]
            right = [transfer(transfer(z,0,A,b),B,A,l-b) for z in Z]
            term = [[dot(u,w) for w in right] for u in left]
            if b>H:
                assert not any(left) and not any(right)
                continue
            for p,row in enumerate(term):
                for q,z in enumerate(row):
                    reconstructed[p][q] += (-1)**(l-b)*z
            ra, rb = [Rb(i,xs[k-1],H,l,b) for k in (A,B)]
            check_bound(grams[A],grams[B],term,ra*rb)
            estimate += (ra+rb)/2
            terms += 1

        assert corr==reconstructed
        check_bound(grams[A],grams[B],corr,estimate**2)
        max_estimate=max(max_estimate,estimate)
        if guaranteed:
            assert estimate < Q(2,3)**l
            if 4*H<=l:
                assert estimate < Q(3,5)**l
    if guaranteed:
        assert (len(xs)-1)*max_estimate<1 and r==len(full)
        check_psd(gram(full),strict=True)
    print(f"i={i}, power={l}, x={xs}, mu={mu}: individual ranks {[len(v) for v in entries.values()]}, "
          f"combined {r}/{len(full)}, mixed terms {terms}, largest arithmetic bound {max_estimate}")
    return r,len(full)


def check_bounds():
    n=0
    for divisor,scale in ((3,7),(8,5)):
        for l in range(3,29):
            for H in range(l//divisor+1):
                for x in range(l,2*l+1):
                    i=scale*x
                    R=[Rb(i,x,H,l,b) for b in range(H+1)]
                    for b,w in enumerate(R):
                        assert w<=C(H,b)*C(l,b)*Q(7,6)**b*Q(1,scale-1)**(l-b)
                    assert sum(R)<=Q(2,3)**l
                    assert (4*l//3-1)*sum(R)<1
                    n+=1
    print("Exact binomial estimates at the two endpoints",n)

if __name__=="__main__":
    check_strings()
    check_bounds()
    check_case(40,(3,4,5),(40,8,1))
    check_case(40,(4,4,5),(40,7,2,1))
    check_case(40,(4,4,4,4),(40,10,2))
    check_case(40,(4,4,4,4),(41,11))
    check_case(48,(4,5,5,6),(49,15))
    check_case(40,(5,5,5,5),(41,14,1))
    print("Independent choice of transfer power and candidate count:")
    check_case(40,(3,3,3,3),(41,8),r0=3)
    check_case(40,(4,4,4),(40,7,1),r0=4)
    check_case(42,(4,5,6),(43,10),r0=4)
    check_case(32,(4,5,6),(32,11,1),r0=3)
    print("Negative control, dropping H restriction:")
    r,n=check_case(40,(3,3,3),(43,3),False)
    assert r<n
