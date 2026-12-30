"""Arithmetic checks for the split and site bounds in Proof.md. No representation-theoretic verification."""
from math import comb
from random import Random

assert __debug__


def ceil_div(x, d):
    return (x+d-1)//d


def bounds(a, B, H, j, t, beta, gamma, w, d, wmax):
    assert a >= 2*B+22 and 1 <= H <= B//2
    assert 0 <= t <= d <= j <= a and 2 <= j and t <= beta <= B
    assert d-t+beta <= B and 0 <= w <= a-j
    assert t+gamma <= beta and 2*gamma <= beta
    n0 = max(4, t, ceil_div(B-w-beta+t, 2))
    p = (j-n0-((j-n0-1) % 2)) if j > n0 else 0
    n = j-p
    q = a+H+1
    D = 2*(n+gamma)
    N = a-B+beta
    Q = n-t
    assert n >= min(4, j) and n >= t and N >= D
    assert n <= n0+1 and D <= B+2*n
    tag = 0
    if p:
        assert 1 <= p <= a-4 and p <= j-t and p % 2
        if p >= 2:
            assert ceil_div(q,p)+H < q-p
        if d >= n:
            assert a-n-w+B-beta-n+t <= a
            tag = 1
        else:
            assert p <= j-d and a-j+p <= a
            tag = 2
    if 2*n+w+beta-t <= B+3:
        assert N-w >= D
    else:
        assert Q <= 5 and 2*N-a+j > 3*(2*Q-1)
    K = H+2
    if n >= 6:
        K = min(K,2*B-D+6)
        assert D <= 2*B+2
    assert wmax <= K
    M = min(D,max(K, 2*ceil_div(D,2*(n//2))))
    R = D if p else D//2+1
    m = min(H,2*H-beta) if n == 2 else H
    assert (n//2)*(M-M%2) >= D
    margin = q-R-(ceil_div(q-D,n)+M+m)
    assert margin > 0
    return tag, margin


def profiles(B,H):
    states = {(0,0,0):2}
    for b in range(1,B+1):
        for v in range(1, min(H,b)+1):
            for (t,beta,gamma),m in list(states.items()):
                if beta == b-v:
                    key = (t+1,b,gamma+v//2)
                    states[key] = max(states.get(key,0),m,2+2*(v//2))
    return states


def checks():
    count = [0,0,0]
    margin = 1000
    for B in list(range(2,16))+[22,23,26,31,32]:
        a = 2*B+22
        assert comb(a-B,B)>a
        for H in sorted({1,B//2,max(1,B//3)}):
            for (t,beta,gamma),wmax in profiles(B,H).items():
                for j in range(max(2,t),a+1):
                    if j+beta <= B and not t:
                        ws = set(range(B-j+2)) | {a-j}
                    else:
                        ws = {0,a-j,max(0,B-j-beta),max(0,B-j-beta+1)}
                    for w in ws:
                        for d in {t, min(j,t+B-beta)}:
                            tag,m = bounds(a,B,H,j,t,beta,gamma,w,d,wmax)
                            count[tag] += 1
                            margin = min(margin,m)
    print("boundary and sparse cases by unsplit, nonfull spectators and full first markers",count,"minimum margin",margin)


def stress():
    seed = Random(7420)
    count = [0,0,0]
    margin = 1000
    for _ in range(100000):
        B = seed.randint(2,10000)
        H = seed.randint(1,B//2)
        a = 2*B+22+seed.choice([0,0,1,2,B])
        w = seed.choice([0,seed.randint(0,B-2)])
        j = seed.randint(2,seed.choice([a-w, B-w]))
        beta = t = gamma = 0
        wmax = 2
        maxbeta = seed.choice([B, max(0,B-j-w)])
        for _ in range(seed.randint(0,min(j,20))):
            if beta >= maxbeta:
                break
            v = seed.randint(1,min(H,maxbeta-beta))
            t += 1
            beta += v
            gamma += v//2
            wmax = max(wmax,2+2*(v//2))
        d = seed.randint(t,min(j,t+B-beta))
        tag,m = bounds(a,B,H,j,t,beta,gamma,w,d,wmax)
        count[tag] += 1
        margin = min(margin,m)
    print("seeded larger cases by unsplit, nonfull spectators and full first markers",count,"minimum margin",margin)


if __name__ == '__main__':
    checks()
    stress()
