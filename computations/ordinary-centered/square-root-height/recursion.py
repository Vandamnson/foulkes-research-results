"""Follow the reduced recursion and verify the support implication separately."""
from collections import Counter
from itertools import product
from math import comb
assert __debug__


def params(L, K):
    c = L*(L+1)
    C = c+L
    D = C+c
    T = D*(K-1)
    B = 2*T+C
    A = min(K, L)*(B+1)
    return c, C, D, T, B, A


def visit(L, K, p, m, a, g, f, s, log, full):
    c, C, D, T, B, A = params(L, K)
    b = a+g
    r = g-f
    u = min(p, m)
    assert 1<=p<=L and 1<=m<=K and 0<=r<=g<a
    assert a>=max(16*L*L, A+D*K) and s+u*(B+1)<=A
    assert s>=T or s==r==0
    assert a-p>=K and a-s-L-T>=c and s+g+B<=b
    log["groups"] += 1
    qs = range(1, f+1)
    if not full and f>8:
        qs = sorted(i for i in {1,2,p,f-1,f,g-p,g-L,g-L-1,g-L+1} if 1<=i<=f)
    for q in qs:
        rp = g-q
        sigma = s+B+rp
        assert rp>=r and sigma+1==s+B+g-(q-1) and sigma>=s+r
        assert B>=T and sigma+L+q<=b
        log["rounds"] += 1
        S = 1
        for j in range(p-1, -1, -1):
            assert S==1+(p-j-1)*B
            assert sigma+S<=g+A and s+B+S<=A
            if p-j==m:
                assert j+1==p-m+1 and m<=p
                log["stopped"] += 1
                break
            assert a-p+max(0,rp-p)>=sigma+S+T
            assert b-sigma>=a-A and a-s-B>=C+p
            if j==0:
                assert m>p and s+B+S<=s+u*(B+1)
                assert b-sigma-L-q+1>=p and C*(K-1)<=T
                log["ended"] += 1
                break
            d = p-j
            sp = s+B+S
            assert sp==s+1+d*B and sp>=T
            assert min(j,m-d)==u-d and sp+(u-d)*(B+1)<=s+u*(B+1)
            assert sp+rp==sigma+S and sp+rp+B<=b
            assert b-sigma-C-(q-1)==a-s-B-C+1>=p
            for h in range(j+1):
                assert h*(j+1)<=c
                assert C+h-j+(j+q-h)==C+q<=b-sigma
                assert b-sigma-C+j-h-(j+q-h-1)==a-s-B-C+1>=p
                for v in range(h+1):
                    assert 0<=C+h-j-v<=D*K
                    log["projection degrees"] += 1
            log["returns"] += 1
            if full:
                visit(L,K,j,m-d,a,g,q,sp,log,True)
            S += B
    if f:
        assert sigma==s+B+r


def support():
    # Four exponent intervals with endpoints sigma, sigma+S, g+A.
    # Enumerate ordered tuples and use all active entries >=sigma+S
    # when testing the child, so all such choices are covered by symmetry.
    count = Counter()
    for p in range(1,9):
        for w in product(range(4),repeat=p):
            for m in range(1,p+2):
                count["tuples"] += 1
                if 0 in w or sum(v<3 for v in w)>=m:
                    continue
                for j in range(max(0,p-m),p):
                    if sum(v>=2 for v in w)>=j+1:
                        count["already excluded"] += 1
                        continue
                    assert p-j<m
                    if j==0 or any(v<2 for v in w[:j]):
                        continue
                    assert all(v==1 for v in w[j:])
                    assert sum(v<3 for v in w[:j])<m-(p-j)
                    count["forced returns"] += 1
    print("support",sorted(count.items()))


def root(L, K, p, a, g):
    c, C, D, T, B, A = params(L, K)
    assert A<=L+comb(L+1,2)*B
    if p<K:
        assert p*B<=A<=a
    else:
        assert K*B<=a and K*(a-A+1)<=K*(a+g+1)-B*comb(K+1,2)


if __name__=="__main__":
    support()
    for full in (True, False):
        log = Counter()
        for L in range(2,7 if full else 19):
            for K in sorted({1,2,L-1,L,L+1,7} if full else {1,3,L-1,L,L+1,64,999}):
                c, C, D, T, B, A = params(L, K)
                a = max(16*L*L, A+D*K)
                log["cost equalities"] += (a==A+D*K)
                for g in ((1,3,7) if full else (1,a//2,a-1)):
                    for p in ([L] if full else range(1,L+1)):
                        root(L,K,p,a,g)
                        for m in ([K] if full else sorted({1,K,max(1,K-L+p)})):
                            s = 0 if full else A-min(p,m)*(B+1)
                            for f in ([g] if full or s<T else [g,g//2]):
                                log["starts"] += 1
                                visit(L,K,p,m,a,g,f,s,log,full)
        assert log["rounds"]==log["stopped"]+log["ended"]
        if full:
            assert log["groups"]==log["returns"]+log["starts"]
        print("complete" if full else "boundary",sorted(log.items()))
