"""Integer inequalities, reversals and placement tests at the boundaries."""
from random import Random

assert __debug__
rand = Random(20261230)


def lemma(L,M,P,q,R):
    assert 16*R <= L and 16*(P+1) <= L and 8 <= q <= R
    assert 2*R <= 3*(q-1)
    e = q-2
    assert 0 <= R-e < e and R-1 <= 2*(e-1)
    assert 3*(R+P)+4*5*L < M and M-R > 5*L+4


def sweep(D, h, a, d, G, j0):
    M = a+D
    assert 1 <= G <= D and 0 <= j0 < G
    assert 1 <= h <= 2*D and M <= d <= h*M
    c = (640*d+a-1)//a
    B = D+max(D,c)
    assert B <= 2561*D and a >= 2**24*B
    L, P, U = a//32, d//(c+1), 16*B
    V = 1024*U
    J = V+D+3
    n, i = a+j0, a+G-j0
    N, H = n+1, M-i
    delta = i-N
    assert i-1 == a+(G-1-j0) and N == a+G-(G-1-j0)
    assert max(H,abs(delta)) < D and h <= B and 20*P <= L
    assert L >= 2**19*B and 640 <= c <= B <= L//4
    assert d+M <= (L-P-h-2)*c and 32*L <= a < i < 33*L
    assert 30*(J+1) < L and a-3*(J+1) > c+4
    assert a-J > V+1 and J+1+delta > V+1
    for l in (U+1,J,rand.randint(U+1,J)):
        r = l+1+delta
        r1 = (r-1)//4
        r2 = r-1-r1
        assert r > 15*B and H+r <= J+1+2*D
        lemma(L,M,P,r2,H+r)
        lemma(L,M,P,r1,H+1+r1)
        for k in {0,J-l,min(J-l,r2-r1),rand.randint(0,J-l)}:
            eps = int(k+r1 == r2)
            x,y = k+r1-eps,r2+eps
            assert eps <= k and c < min(x,y) and max(x,y) < 5*L
            assert x != y < r and x+y-r+1 == k
    for l in (1,U,rand.randint(2,U)):
        for case in (1,2):
            if case == 2 and l < 2:
                continue
            if case == 1:
                k = v = rand.choice([512*U,4*L-l-1])
            else:
                v = rand.choice([V+1,i-1])
                k = rand.choice([0,512*U-1])
            assert H+2 < v < i and k+l < 4*L
            for p in (64*U,96*U,rand.randint(64*U,96*U)):
                rem = v-2-3*p
                assert rem >= 224*U-2 > U
                if case == 1:
                    y,kp = 0,rem
                else:
                    sigma = p//8
                    y,kp = rem-sigma,k+sigma
                    assert y >= 724*U-1 > k and y+2+3*p+sigma == v
                assert 12*p <= 100*kp and kp < 4*L
                lp = l+p+2
                r = lp+delta
                assert lp <= 98*U < J
                for b0 in {0,l-case,rand.randint(0,l-case)}:
                    rp = r-b0
                    r1,r2 = rp//4,rp-rp//4
                    assert 99*p <= 100*rp <= 103*p and rp > 63*U
                    assert 3*rp-200 >= 180*U
                    lemma(L,M,P,r2,H+r)
                    lemma(L,M,P,r1,H+b0+r1)
                    for z in ((80*rp+99)//100,(83*rp)//100):
                        x = rp+kp-z
                        assert c < r1 <= x < 5*L and c < r2 <= z < r
                        assert max(x,z) < i-4*U
                        assert x+z-rp == kp and 80*rp <= 100*z <= 83*rp
    assert 31*18*U**3 > 10*(2*U+1)*U*(U+2)


if __name__ == "__main__":
    count = 0
    for D in (1,2,3,19,320,641,10**5,10**9):
        for h in {1,2*D,max(1,D-1)}:
            for frac in (0,1,2,3):
                a = (2**36)*D+frac
                M = a+D
                d = M+(h-1)*(1+frac*(M-1)//3)
                for G in {D,1,max(1,D//2)}:
                    for j0 in {0,G-1,G//2}:
                        sweep(D,h,a,d,G,j0)
                        count += 1
        B = D+max(D,641)
        a = (2**24)*B
        assert (640*(a+D)+a-1)//a == 641
        sweep(D,1,a,a+D,D,D-1)
        count += 1
    for _ in range(2000):
        D = rand.randrange(1,10**7)
        h = rand.randint(1,2*D)
        a = 2**36*D+rand.randrange(10**11)
        G = rand.randint(1,D)
        M = a+D
        sweep(D,h,a,rand.randint(M+h-1,h*M),G,rand.randrange(G))
        count += 1
    print("Parameter tuples checked, including endpoints",count)
