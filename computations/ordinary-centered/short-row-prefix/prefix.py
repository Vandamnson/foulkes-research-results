"""Exact comparison of formulas (3)-(7),(11) with the strengthened version of Minors, Theorem 2.
These are arithmetic checks. No plethysm dimensions are computed.
"""
from fractions import Fraction as Q
from itertools import accumulate
from math import ceil
from random import Random


def tri(x):
    return x*(x-1)//2


def parameters(L, g, l):
    H = g + L*(L+1)
    R, D, J = (L+1)*H, (L+1)**2, 2*L*(L+1)
    t = g + J
    N = (D+2*L)*R + D*J
    C = N+l+L
    F = C+L*H+(l-1)*N
    return H, t, N, C, F


def direct(a, g, L, l, lam):
    """All positive k passing the second test, then both tests."""
    b = a+g
    assert len(lam) == a and sum(lam) == a*b
    assert all(u >= v >= 0 for u, v in zip(lam, lam[1:]))
    assert lam[1] > a
    H = g+L*L+L
    D = (L+1)**2
    N = (D+2*L)*(L+1)*H + 2*D*L*(L+1)
    A = L*H+(l-1)*N
    t = g + 2*L*(L+1)
    assert 0 < t < a and lam[a-L-1] >= t
    assert a >= 36*L and L*g <= a and a-L >= D+2*L
    theta = [min(t, v) for v in lam]
    assert all(sum(theta[-j:]) > j*j for j in range(L+1, min(a,L+g)+1))
    mu = [v-w for v, w in zip(lam, theta)]
    d, C = b-t, N+l+L
    Ql = sum(mu[2:l+2])
    pk = list(accumulate(mu[1:]))
    last, passes, ties1, ties2 = 0, [], 0, 0
    for k in range(1, a):
        if k+l-1 > a-L or d < k+C+A:
            break
        m2 = l*(d-k-C-A+1)-Ql-L*L
        ties2 += (m2 == 0)
        if m2 > 0:
            last = k
            m1 = k*(d-C)-tri(k)-pk[k-1]-L*L
            ties1 += (m1 == 0)
            if m1 > 0:
                passes.append(k)
    return last, passes, ties1, ties2


def check(a, g, L, l, lam, wlist):
    last, passes, i, j = direct(a, g, L, l, lam)
    b, B = a+g, lam[1]
    H, t, N, C, F = parameters(L,g,l)
    zi = [b-max(t, u) for u in lam[2:]]
    z = Q(sum(zi[:l]) + max(0, l-len(zi))*(b-t), l)
    m = ceil(z-Q(L*L,l))-F
    assert max(0,m) == last
    G = [s-k*C-tri(k) for k,s in enumerate(accumulate(zi,initial=0),1)
         if k <= m]
    assert passes == [k for k,x in enumerate(G,1) if x > B-b+L*L]
    if m >= l+1 or (l == 1 and m > 0):
        assert G[-1] == max(G)
    if l == 1 and m >= 1:
        x, y = b-max(t,lam[2])-C, L*H+L*L
        assert m == x-y
        gain = sum(u-zi[0] for u in zi[:m-1])
        rhs = tri(x)-(1-g+L*L+C)-tri(y+1)+gain
        assert rhs-(B-a-1) == G[-1]-(B-b+L*L)
    if not passes:
        y = F-C+Q(L*L,l)
        half = Q(1,2)
        zraw = b-Q(sum(lam[2:l+2]),l)
        assert (zraw-t-C <= y+l or
                max(0,zraw-t-C-half)**2 <= 2*(B-b+L*L+C)+(y+half)**2)
        for w in wlist:
            V = sum(max(0, u-a+w) for u in lam[2:])
            X = b-max(t,a-w)-C
            assert max(0,X-half)**2 <= (2*(B-b+L*L+C+V)
                                        +(y+Q(V,l)+half)**2)
    return int(bool(passes)),i,j,int(1 <= m <= l)

def run():
    rng = Random(711244)
    stats = [0]*4
    cases = 0
    for g in (1,2,5,23):
        for L in (1,2,3):
            for l in (1,2,3,8):
                H, t, N, C, F = parameters(L,g,l)
                a = t+F+L*L+240
                b = a+g
                for target in (-1,0,1,l,l+1,10,30,130,221):
                    base = b-F-target-ceil(Q(L*L,l))
                    for slope in (0,1,3):
                        upper = [max(t,base-slope*(i//3))
                                 for i in range(min(a-L-2,280))]
                        upper += [max(t,upper[-1]-3)]*(a-L-2-len(upper))
                        # Force a possible tie at k=m, then move B each way.
                        zsum = sum(b-max(t,u) for u in upper[:l])
                        m = ceil(Q(zsum-L*L,l))-F
                        k = max(1,m)
                        tie = (b-L*L+sum(b-u for u in upper[:k-1])
                               -k*C-tri(k))
                        for B in sorted({max(a+1,tie+s) for s in (-1,0,1)}
                                        | {a+rng.randrange(1,2*a)}):
                            tail = [B]+upper+[0]*L
                            lam = [a*b-sum(tail)]+tail
                            if lam[0] < B:
                                continue
                            ans = check(a,g,L,l,lam,[1,a,a-base,rng.randrange(1,a)])
                            stats = [x+y for x,y in zip(stats,ans)]
                            cases += 1
    # Include negative z_i, below-t rows among the last L, and
    # prefix lengths comparable to or greater than a.
    negatives = 0
    for L in (1,2,3):
        for g in (1,3,9):
            _, t, _, _, F = parameters(L,g,4)
            a = t+F+1200
            b = a+g
            for h in (1,2,3):
                for gap in (1,20,125):
                    B = b+gap+50
                    tail = [B]+[b+gap]*h + [t+12]*(a-L-2-h) + [t-1]*L
                    lam = [a*b-sum(tail)]+tail
                    for l in (1,3,4,8,a+2):
                        ans = check(a,g,L,l,lam,[1,a//2,a-t,a-t+1,a])
                        stats = [x+y for x,y in zip(stats,ans)]
                        negatives += 1
                        cases += 1
    print("including diagrams with negative individual deficits",negatives)
    assert min(stats)>0
    print("prefix comparisons", cases)
    print("successes %d, ties at first/second strict tests %d/%d,"
          " positive endpoint at most l %d" % tuple(stats))


if __name__ == "__main__":
    run()
