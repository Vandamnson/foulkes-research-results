"""Finite checks for Sections 3-5 of Proof.md. Python 3.10+, standard library."""
from itertools import combinations_with_replacement
from collections import Counter

assert __debug__


def parameters(m,B,H):
    v = m+1
    N = B+2
    J = N+2*m+H+2
    d = 2*(J+B+1)
    D = d+2*(m+3)
    q = 8*v*D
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


def double_matching():
    count = high_count = overlap = 0
    for m, B in ((1,2),(2,2),(2,4),(3,3)):
        v, H = m+1, B//2
        N,J,d,D,q,a = parameters(m,B,H)
        T = q-D
        nested, preceding, low = {}, {}, {}
        candidates = {H+2,H+3,T-1,T,T+1,q,q-1,q-2,q-d,q-d-2,q-d-4}
        for h in range(m+1):
            for P in combinations_with_replacement(sorted(candidates,reverse=True),h):
                Q = tuple(y for y in P if y>=T)
                nested[(0,Q)] = []
                js = set(range(J+1,J+3+2*m)) | {
                    N+D-1,N+D,N+D+1,a-1,a}
                for j in sorted(js):
                    options = []
                    for n in range(N,N+2*m+1):
                        p = j-n
                        assert H+3 <= p <= a-2
                        size = q-p
                        assert H+(q+p-1)//p < min(size,T)
                        if size not in P:
                            options.append((n,profile(P+(size,))))
                    low[(j,P)] = options
                    count += 1
        result = match(low,m+1)
        for (j,P),(n,Pp) in result.items():
            Q = tuple(y for y in Pp if y>=T)
            nested[(1,Q)] = []
            preceding[(j,P)] = (Q,n,Pp)
            overlap += int(q-(j-n) >= T)
        for z,Q in nested:
            for omission in range(d,D+1,2):
                pos = q-omission
                if pos not in Q:
                    nested[z,Q].append(profile(Q+(pos,)*(v-z)))
        upper = match(nested,3)
        high_count += len(upper)
        keys = {(upper[1,Q],n,Pp) for Q,n,Pp in preceding.values()}
        assert len(keys) == len(preceding)
    return count,high_count,overlap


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
    count = 0
    for m in list(range(1,65))+[99,127,251,999]:
        for B in list(range(2,80))+[128,251,1000]:
            for H in sorted({1,B//2}):
                N,J,d,D,q,a = parameters(m,B,H)
                T = q-D
                assert J < a and d>H+2
                assert 2*J+B <= d
                assert 2*(a-2) >= q
                assert H+(q+1)//2 < T
                assert (a-B)**2 > (3*a-B)*(m+1)*D
                for w in (m,m+1):
                    for omitted in (d,D):
                        assert H+(q-w*omitted+1)//2+w*omitted < T
                        for j in (J+1,a):
                            for n in (N,N+2*m):
                                p = j-n
                                assert H+2 < p < a-1 and a-p >= B+2
                                assert H+(q+p-1)//p < min(q-p,T)
                                assert B+a-j <= a-p
                                assert max(q-p,q-omitted) < q-H-2
                                count += 1
    return count


if __name__ == '__main__':
    print('Low keys, high keys, split overlaps',double_matching())
    print('Profile comparisons',monotonicity())
    print('Size margins',margins())
