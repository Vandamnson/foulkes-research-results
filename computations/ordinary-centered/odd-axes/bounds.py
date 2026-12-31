"""Integer checks for the finite reductions and Pieri data in Proof.md."""
from math import isqrt


def prime(p):
    return p >= 2 and all(p % j for j in range(2, isqrt(p)+1))


def threshold(g):
    if g in (2, 3):
        return {2: 5, 3: 7}[g]
    return 3 * next(m for m in range(g, 2*g+1)
                    if m % 2 == 0 and (prime(m-1) or prime(m+1)))


def ceil_div(x, y):
    return -(-x // y)


def pieri(g, v, H):
    r = g+1
    C = H+r+v
    assert C % 2 == 0
    if not v:
        assert H >= 4*r
        return
    if g % 2:
        mu = [2*g]*(v//2) + [g]*(v%2)
        rho = mu.copy()
        rho[-1] += v%2
        rho[0] += r+v-v%2
        assert all(x % 2 == 0 for x in rho)
    elif v % 2 == 0:
        k = v//2
        mu = [2*r]*(k-1) + [2*r-v]
        rho = [3*r] + [2*r]*(k-1)
        assert C-3*r-1 >= r
    elif v <= r:
        k = (v+1)//2
        mu = [2*r]*(k-1) + [r-v]
        rho = [2*r]*k
        assert C-2*r >= r
    else:
        k = (v-1)//2
        mu = [2*r]*(k-1) + [3*r-v]
        rho = [4*r] + [2*r]*(k-1)
        assert C-4*r >= r
    assert sum(mu) == g*v and sum(rho) == g*v+r+v
    assert rho[0] <= C and len(rho) <= r
    assert all(x >= y >= z for x, y, z in zip(rho, mu, rho[1:]+[0]))
    if g % 2 == 0:
        weights = [2*g]*(v//2) + [g]*(v%2)
        assert all(sum(mu[:j]) >= sum(weights[:j]) for j in range(1,len(weights)+1))


def required(g, w):
    r = g+1
    if g in (2, 4):
        p = r+1
        L = ceil_div(2*w,p)
        M = max(0, ceil_div(w-L, 2))
        assert 2*M+1+L >= w+1
        return w + g*w + p*L + 2*r*M + r+1
    d = (r-2)//2 if r%2 == 0 else (r-(r-1).bit_length()-1)//2
    L = ceil_div(w, d)
    if r%2:
        L += L%2
    s = ceil_div(w,g)
    M = max(0, ceil_div(2*s+1-L, 2))
    assert 2*s+1 <= L+2*M <= max(L, 2*s+2)
    if g != 6:
        assert w < 3*r and s <= 3 and L <= 8
    low = 18 if (g,w) == (6,11) else 4*r
    bound = w + r*(L+2*M) + low
    H = low + (1-bound-g)%2
    pieri(g, w%(2*g), H)
    return bound


if __name__ == '__main__':
    print("g n W maximum_required_a first_a_of_correct_parity")
    count = 0
    for g in range(2, 301):
        n = threshold(g)
        W = n-g-1
        if g >= 25:
            assert 5*W < 13*g
        bound = max(required(g,w) for w in range(1,W+1))
        first = (16 if g in (4,6) else 15)*(g+1)
        first += (1-first-g)%2
        assert n <= first and bound <= first
        if g <= 25:
            print(g,n,W,bound,first)
        count += W
    print("Parameter pairs checked through g=300",count)
