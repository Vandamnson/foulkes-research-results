"""Check the ambient adjoint and the six-site scalar factor in Section 6."""
from collections import Counter
from fractions import Fraction
from itertools import combinations_with_replacement
from math import comb, factorial, prod

Z = (0,0)


def times(f,g):
    out = Counter()
    for u,c in f.items():
        for v,d in g.items():
            out[tuple(sorted(u+v))] += c*d
    return {u:c for u,c in out.items() if c}


def restrict(f,n,a):
    out = Counter()
    for u,c in f.items():
        assert len(u)==n
        zeros = u.count(Z)
        if zeros>=n-a:
            out[u[n-a:]] += c*Fraction(comb(zeros,n-a),comb(n,n-a))
    return {u:c for u,c in out.items() if c}


def norm(u):
    # Squared norm of an orbit average with ordered monomials orthonormal.
    return Fraction(prod(factorial(v) for v in Counter(u).values()),factorial(len(u)))


def marker(a):
    q = 2*(a//3)
    h = Counter()
    for i in range(q+1):
        h[tuple(sorted(((i,0),(q-i,0))))] += (-1)**i*comb(q,i)
    return times(times(h,h),h)


def check():
    stats = Counter()
    for a in range(4,10):
        d = 6*(a//3)
        assert d>a
        G = marker(a)
        assert not restrict(G,6,0)
        for b in range(max(7,a+1),12):
            for w in combinations_with_replacement([Z,(0,1),(1,0),(2,0),(1,1)],b-6):
                f = times(G,{w:1})
                ev = restrict(f,b,a)
                recovered = Counter()
                pieces = 0
                for q in range(max(1,a-(b-6)),min(6,a)+1):
                    factor = restrict(G,6,q)
                    rest = restrict({w:1},b-6,a-q)
                    weight = Fraction(comb(6,q)*comb(b-6,a-q),comb(b,a))
                    piece = times(factor,rest)
                    pieces += int(bool(piece))
                    assert all(sum(i for i,k in u)==d for u in factor)
                    for term,x in piece.items():
                        recovered[term] += x*weight
                assert ev=={u:c for u,c in recovered.items() if c}
                stats["factorizations"] += 1
                stats["vanishing"] += int(not ev)
                stats["several restrictions"] += int(pieces>1)
                # Pair against every old basis vector with possible nonzero pairing.
                for u,coef in ev.items():
                    padded = (Z,)*(b-a)+u
                    assert coef*norm(u)==f[padded]*norm(padded)
                    stats["adjoints"] += 1
                for u in f:
                    if u.count(Z)>=b-a:
                        assert u[b-a:] in ev
    assert stats["vanishing"] and stats["several restrictions"]
    for key in sorted(stats):
        print(key,stats[key])


if __name__=="__main__":
    check()
