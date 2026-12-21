"""One transverse variable. Check the tagged endpoints by two independent counts."""
from collections import defaultdict
from fractions import Fraction as F
from math import prod

assert __debug__


def direct(n, f, cut, q, maxp):
    # Each weight in Sym^f on three letters contributes one geometric series.
    # Track whether a forbidden large site occurs, the number of occupied
    # positions, and the total transverse degree.
    table = [defaultdict(int) for _ in range(n+1)]
    table[0][0, 0, False] = F(1)
    for i in range(f+1):
        for v in range(f-i+1):
            val = q**v
            for l in range(1, n+1):
                for (t, p, high), m in table[l-1].items():
                    if i+p <= maxp:
                        table[l][t+int(i>0), p+i, high or i>cut] += val*m
    out = defaultdict(int)
    for (t, p, high), m in table[n].items():
        for j, coeff in enumerate((1, -1-1/q, 1/q)):
            if p+j <= maxp:
                out[p+j, t+j, high] += coeff*m
    return out


def interpolated(a, b, cut, q, x, maxp):
    # Evaluate P by the logarithmic derivative in the occupied count.
    table = [defaultdict(int) for _ in range(cut+1)]
    table[0][0] = F(1)
    for j in range(1, cut+1):
        for k in range(1, j+1):
            for i in range(1, min(cut, maxp//k)+1):
                power = (1-(x*q**(1-i))**k)/(1-q**k)
                for p, val in table[j-k].items():
                    if p+i*k <= maxp:
                        table[j][p+i*k] += val*power/j
    out = defaultdict(int)
    G = prod((1-q**(b+i))/(1-q**i) for i in range(1,a+1))
    weight = G
    for j in range(cut+1):
        for p, m in table[j].items():
            for l, coeff in enumerate((1, -1-1/q, 1/q)):
                if p+l <= maxp and j+l <= cut:
                    out[p+l,j+l] += weight*m*coeff
        weight *= (1-q**(a-j))*(1-q**(b-j))/((1-q**(a+b-j))*(1-x*q**(-j)))
    return out


if __name__ == "__main__":
    checks = 0
    print("a b cutoff q entries nonzero-largest-site-above-cut nonzero-tag-above-cut")
    for a,b,J,q in [(4,5,3,F(2,3)),(6,8,4,F(3,4)),(7,8,6,F(1,2)),
                    (9,12,7,F(5,7)),(10,11,9,F(3,5))]:
        m = 2*a-1
        count = large = past = 0
        for n,f in ((a,b),(b,a)):
            direct_values = direct(n,f,J,q,m)
            estimate = interpolated(a,b,J,q,q**f,m)
            for i in range(m+1):
                for j in range(J+1):
                    assert direct_values[i,j,False] == estimate[i,j]
                    count += 1
            for (p,j,high), val in direct_values.items():
                if high and val:
                    large += 1
                elif j>J and val:
                    past += 1
        assert large and past
        print(a,b,J,q,count,large,past)
        checks += count
    print("exact comparisons",checks)
