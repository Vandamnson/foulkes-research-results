"""Arithmetic checks for Proof.md and Weights.md, using integers only.

These check finite instances of the displayed inequalities, not multiplicities.
In scales() choose z divisible by six to evaluate X^(1/6) exactly. The
onset checks use cleared denominators and include z=40000.
"""
from math import comb, isqrt


def ceil_div(x, y):
    return (x+y-1)//y


def onset(z):
    assert z >= 40000
    # 1/6 - .164 = 1/375 and .335 - 1/3 = 1/600.
    assert ((1 << 60)*z**3)**375 <= 1 << z
    assert ((1 << 30)*z)**600 <= 1 << z
    assert 6*375 < z and 2*600 < z  # derivative bounds from log 2 > 1/2
    # log(2a) <= log_2 a, using log 2 < 7/10.
    assert 7*(z+1) <= 10*z
    # N, C and R, with the floor on C losing at most a factor two.
    assert 2**25 <= 2**60*z**2
    assert 3*60-30-2*18-1 == 113
    assert 256**1000 <= 1 << z
    # P and M+P, the full count 2N/q, and h, all divided by H Z^2.
    assert (z+2)*2**15*z+1 <= 2**16*z*z
    assert 2**26 <= 2**11*z
    assert 2**16+2**15+7+2**11 <= 2**18
    assert 21*2**16 <= 10*2**18
    # Distinct degrees, including exclusions for the final two positions.
    assert 99*256 >= 25000 and 8*100 <= 99*256
    assert 25-2-2*(1+1) >= 8
    assert 9**1500 <= 1 << z  # .334 - 1/3 = 1/1500
    # .099 X^(5/6) >= 7 X^.830 >= X^.830 + 2 + 2(X^.334 + X^(1/6)).
    assert 7*1000 <= 99*(1 << (z//300))
    # Three costs, using H >= 1, s <= H, h >= P and m >= ZP when needed.
    assert 10+25+1+100 <= 3*(2**14-1)
    assert 1000*(10+25+1+100) <= (830-334-335)*2**14*z
    assert 10+32+100 <= 2**14*z
    # Suffix margin and order ratio, using 3e < 9 < 2^4.
    assert 4096 >= 40*2*50
    assert 21*z <= 30*(z-2)
    assert 6*4+2 <= 6*5
    # Record sizes in the weight argument use n^4 <= X^(2/3).
    assert 2**45 < 1 << (z//3)
    assert 32*197 > 400*15


def scales(z):
    assert z % 6 == 0
    y = 1 << (z//6)
    X = y**6
    denom = (1 << 60)*z**3
    H = y//denom  # largest integer sg
    P = ceil_div(y, 2**46*z**2)
    U = y//(2**42*z)
    C = 2**30*y*y*z
    d = C//3
    assert 2**14*y*z <= P*denom <= 2**15*y*z
    assert 2**113*U*U*z**3 <= C
    assert 4096*U*C <= y**3
    assert 2*H+1 <= d <= C-H-1
    assert 1000*d <= y**3//2
    assert 2000*U**2 <= y**3
    # Both definitions of X and the upper endpoint of N at a=X.
    cases = ((X,X), (X,X*y//(2**35*z*z)), (X**2,X))
    count = 0
    for a,N in cases:
        assert min(a,N) == X and X <= N <= X*y
        for s,g in ((1,1), (H,1), (isqrt(H),isqrt(H))):
            b,q = a+g,a+s
            A = s*b+N
            M = z*P+s*g
            assert 1 <= g <= s and s*g <= H
            assert A <= 3*a*y
            assert M+P <= 2**16*H*z*z
            assert M+g+2*P+2*s+4+ceil_div(2*N,q) <= U
            assert 2*N <= 2**26*y*z*q//denom
            assert (C-1)*6*a >= A*y
            assert (b-A//(C-1))*(C-1) > A+q
            assert 2*N <= C*(2*y**5)
            assert M+P+2*y**5 <= 3*y**5
            # Crude and refined bounds in the quotient.
            u = 2*A//C
            low = a-3*y**5
            assert u*y <= 6*a
            assert low-u >= a-9*(a//y)
            assert s*u < low-u
            assert low-u-P >= max(3,s+1)
            assert N+M*s+s <= 4*y**5*(C-s)
            assert P >= s and 1000*(3*s+3) <= z*P
            if N < a:
                assert s+N+M <= 2*X
            for m in (M,M+P-1):
                dstar = z*P-s
                h = m+3*s+3
                n = 21*m//10
                assert m >= 100000 and m >= z*P
                assert m+2 <= h and 1000*h <= 1001*m
                assert (h-dstar)*z <= 2*m
                assert n <= U and n <= 3*dstar
                assert dstar <= m
                # .06 v/h - 2s >= .05 v/h and .02 v/h >= 40 C.
                assert y**3 >= 400*s*h
                assert y**3 >= 4000*h*C
            count += 1
    return count


def weights(z,m,r):
    X = 1 << z
    n = m+r
    C = 2**113*n*n*z**3
    assert n**6 <= X and m >= 100000 and 2 <= r and 10*r <= 11*m
    J = 1 << 32
    q = 31*(n-1)-36
    E = 2*q
    D0 = (n-3)*E
    nr = 0
    for s in (0,1,m):
        # Near the top, take the least admissible gap.
        mr,rr = m-3,r+3
        ell = 2*(mr//2)
        small = s+q
        D = ell*J*(small+1)
        H0 = 2*D0+D
        gap = ceil_div(C,4000*z)
        intervals = (gap-mr*small-1)//H0
        assert H0 <= 2**40*n*n
        assert intervals*H0 >= 2**100*n*n*z*z
        assert intervals >= 2**60*z*z
        p = min(r,1000*z)
        assert rr-4 >= p-2 and p*H0 <= C
        B = rr*p
        t = 2*B//intervals
        assert B <= 2000*m*z and 100*z*t <= m
        assert 1+B*H0 <= X
        assert ell-3 >= m-7 and rr+1 <= 2*m
        assert 32*(ell-3)-5*m-2*m-z*t >= m
        # Many rows. Include a band meeting the upper endpoint r.
        if r <= 1000*z:
            continue
        assert 1+m*s <= X and C-m*s-C//4 >= C//2
        idx = ((r-1)//(1000*z)).bit_length()-1
        for j in sorted({0,idx//2,idx}):
            Y = (1000*z) << j
            k = Y//500
            Q = m//200-k+1
            e = 1+s//k
            L = 2*J*e
            D = Q*100*L
            assert z <= k and Y <= 1000*k and Y < r and 2*k < Y
            assert 400*Q >= m and 200*(Q+k-1) <= m
            assert s//e < k
            assert Y*D <= 2**43*n*n and D+n*E <= 2**44*n*n
            for w in (D,E):
                assert C >= 8*z*(m*s+2*Y*(w+2))
            assert C >= 8*z*E*n
            t = 32*r*Y*z*(D+n*E)//C
            assert 100*z*t <= m*k
            assert 1+r*r*(D+n*E) <= X and 1+D+n*E <= X
            assert max(D,k*L)+D0 <= 2**45*n*n < C
            # Upper bound 6 log2(n!) <= n z from n^6 <= X.
            gain = 32*197*k*Q
            assert gain > 15*k*m
            assert 6*(gain-1-3*k*m-z*(t+2*r)-m) >= n*z
            nr += 1
    return nr



def markers():
    # The earlier stages can leave at most sg markers behind.  Test the
    # recurrence with a smaller reserve and every count list of total <= 26.
    def lists(d,total):
        if d==1:
            yield (total,)
        else:
            for j in range(total+1):
                for tail in lists(d-1,total-j):
                    yield (j,)+tail

    checks = 0
    for s in range(1,7):
        for g in range(1,min(s,4)+1):
            reserve = 2*s+1
            M = reserve+s*g
            for j in range(M+1,27):
                for counts in lists(g,j):
                    prev = 0
                    kept = []
                    for d,n in enumerate(counts,s-g):
                        available = n+prev
                        moved = j-M if d==s-1 else max(available-d,0)
                        assert 0 <= moved <= max(available-d,0)
                        kept.append(available-moved)
                        prev = moved
                    assert sum(kept)==M and sum(kept[:-1])<=s*g
                    # Even if all s substitute recipients lie in the last
                    # group, its unchanged part supplies d_* = reserve-s.
                    assert kept[-1]-s >= reserve-s
                    checks += 1
    return checks

if __name__ == '__main__':
    print('marker recurrences',markers())
    for z in (40000,40001,40002,60000,120000):
        onset(z)
        print('endpoint budgets at log2 X',z)
    for z in (40002,48000,60000):
        print('degree cases at log2 X',z,scales(z))
    for z in (40000,40002,60000):
        big = (1 << (z//6))//21
        rows = [(100000,2),(100000,110000),(10*big,11*big)]
        bands = sum(weights(z,m,r) for m,r in rows)
        print('weight cases at log2 X',z,'single gap',3*len(rows),'dyadic bands',bands)
    checks = 0
    for k in range(1,101):
        for s in range(0,1001,7):
            assert s//(1+s//k)<k and comb(3*k,k)<=2**(3*k)
            checks += 1
    print('spacing and history checks',checks)
