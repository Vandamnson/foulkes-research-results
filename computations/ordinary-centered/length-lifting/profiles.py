"""Size profiles and finite bounds in Sections 4-7 of Proof.md."""
from collections import Counter
from itertools import combinations_with_replacement
from math import comb
from random import Random

assert __debug__


def parameters(m, B, H):
    U = m+2
    R = 2*(H+1)
    N = B+2
    J = N+2*m+1
    d = 4*B+6*U*R+4*U
    D = 4*B+7*U*R+16*U
    q = 5*D
    assert q == 20*B+(70*(H+1)+80)*U
    return N,J,d,D,q,q-H-1


def match(graph,bound):
    degrees = Counter(y for ys in graph.values() for y in ys)
    assert min(map(len,graph.values())) >= bound
    assert max(degrees.values()) <= bound
    owners = {}
    def visit(x,seen):
        for y in graph[x]:
            if y in seen:
                continue
            seen.add(y)
            if y not in owners or visit(owners[y],seen):
                owners[y] = x
                return True
        return False
    for x in graph:
        assert visit(x,set())
    assert len(owners) == len(graph)
    return {x:y for y,x in owners.items()}


def profile(seq):
    return tuple(sorted(seq, reverse=True))


def primary(q, d, U, target, left):
    graph = {}
    for eta, Q in left:
        choices = []
        for D in range(d,d+8*U):
            if D % (2*target) == target*eta:
                choices.append(q-D)
        graph[(eta,Q)] = [profile(Q+(x,)) for x in choices[:2*U-1] if x not in Q]
    return match(graph,U)


def primary_profiles():
    count = 0
    for U in (3,4):
        for target in (1,2):
            q,d = 5000,66
            sizes = [q-x for x in range(d,d+8*U) if x%target == 0]
            left = [(eta,Q) for n in range(U)
                    for Q in combinations_with_replacement(sizes,n)
                    for eta in (0,1)]
            got = primary(q,d,U,target,left)
            for (eta,Q),res in got.items():
                x, = (set(res)-set(Q))
                assert (q-x)%(2*target) == target*eta
                assert tuple(u for u in res if u!=x) == Q
                count += 1
    print("Primary keys matched",count)


def combined():
    nkeys = overlap = repeated = 0
    for m, B in ((1,2),(2,3),(3,2),(3,5)):
        H,U = B//2,m+2
        R = 2*(H+1)
        N,J,d,D,q,a = parameters(m,B,H)
        T = q-D
        secondary = q-R-2
        entries = sorted({H+2,H+3,T-1,T,T+1,q-d,q-d-2,q-2,secondary,q-R-4},reverse=True)
        left = set()
        groups = {}
        for r in range(m+1):
            low = {}
            for h in range(m-r+1):
                for P in combinations_with_replacement(entries,h):
                    left.add((0,tuple(x for x in P if T<=x<=q-d)))
                    js = set(range(J+1,J+4+2*m)) | {N+D-1,N+D,N+D+1,a-1,a}
                    for j in sorted(js):
                        opts = []
                        for n in range(N,N+2*m+1):
                            p = j-n
                            assert 2<=p<=a-2
                            assert H+(q+p-1)//p<min(q-p,T)
                            if q-p not in P:
                                opts.append((n,profile(P+(q-p,))))
                        low[j,P] = opts
            for (j,P),(n,Pp) in match(low,m+1).items():
                left.add((1,tuple(x for x in Pp if T<=x<=q-d)))
                groups[(r,j,P)] = (n,Pp)
                overlap += int(q-(j-n) >= T)
                repeated += int(secondary in Pp and r>0)
        upper = primary(q,d,U,2,sorted(left))
        seen = set()
        for (r,j,P),(n,Pp) in groups.items():
            lo = tuple(x for x in Pp if T<=x<=q-d)
            hi = tuple(x for x in Pp if x>q-d)
            added = upper[1,lo]
            res = profile(hi+added+(secondary,)*r)
            assert tuple(x for x in res if x<=q-d)==added
            key = (res,r,n,Pp)
            assert key not in seen
            seen.add(key)
            nkeys += 1
    print("Split keys, new sizes at or above T, shared secondary sizes",nkeys,overlap,repeated)


def monotonicity():
    profiles = [P for n in range(4)
                for P in combinations_with_replacement(range(5,0,-1),n)]
    profiles.sort()
    lower = [P for n in range(3)
             for P in combinations_with_replacement(range(5,0,-1),n)]
    tests = 0
    for P in profiles:
        for p in range(1,6):
            maximum = profile(P+(p,))
            for Q in profiles:
                if Q>P:
                    break
                for other in lower:
                    if other and other[0]>=p and other != (p,):
                        continue
                    got = profile(Q+other)
                    assert got <= maximum
                    assert (got == maximum) == (P == Q and other == (p,))
                    assert tuple(x for x in got if x>=3) <= tuple(x for x in maximum if x>=3)
                    tests += 1
    return tests


def margins():
    rng = Random(30475)
    for trial in range(50000):
        m = rng.choice((1,2,3,4,rng.randrange(1,100000)))
        U,W = m+2,m+1
        H = rng.choice((1,2,3,rng.randrange(1,100000)))
        B = rng.choice((2*H,2*H+rng.randrange(1000000)))
        s,R,K = H+1,2*(H+1),5*U
        N,J,d,D,q,a = parameters(m,B,H)
        assert 2*J+B<d and a-B-2*U*(R+4)>=q-D
        assert d-R*K-2*(B+U)-B>W*R+H
        assert q-D>W*R+H and q-R>q-D
        assert d+8*U+U*(R+4)==D
        assert 2*(a-2)>=q and (q-D)**2>3*q*D
        assert (q-D+1)//2+D+H<q-D
        assert H<(H+2+R*rng.randrange(K+1))%R<R
        assert 4*(W-1)+2+W-1<=K
        for p in (2, a-N):
            assert H+(q+p-1)//p<min(q-p,q-D)
    print("Width checks",trial+1)
    codim = 0
    for m in (1,2,3,9,33,203,1000):
        for H in (1,2,3,4,5,10,20,37,101):
            for B in (2*H,3*H+1,100001):
                *_,q,a = parameters(m,B,H)
                R = 2*(H+1)
                assert comb(q-H-m*R,R) - sum(comb(q,d) for d in range(H+1)) > a+1
                codim += 1
    print("Incidence estimates",codim)


if __name__ == "__main__":
    primary_profiles()
    combined()
    print("Monotonicity tests",monotonicity())
    margins()
