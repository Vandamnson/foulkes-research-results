"""Integer certificates for the finite interval in Section 9."""
from itertools import accumulate
from math import isqrt, comb

assert __debug__


def no_ones(n):
    pent = [(j*(3*j+s)//2, 1 if j % 2 else -1)
            for j in range(1, isqrt(n)+2) for s in (-1, 1)]
    p = [1]
    for i in range(1, n+1):
        v = 0
        for h, sign in pent:
            if h > i:
                break
            v += p[i-h] if sign > 0 else -p[i-h]
        p.append(v)
    return [1]+[x-y for x, y in zip(p[1:], p)]


def inverse(v, d):
    # Divide by 1-q-q^d.
    out = list(v)
    for j in range(1, len(v)):
        out[j] += out[j-1]+(out[j-d] if j >= d else 0)
    return out


def cost(a, p, Q):
    step, delay = a-2*p, a-3*p-1
    assert 0 <= 4*p <= a and delay >= 2
    v = Q[:]
    for _ in range(4):
        v = list(accumulate(v))
    v = inverse(inverse(v, step), step)
    out = [0]*len(v)
    for j in range(len(v)-delay):
        out[delay+j] = 4*(3*(v[j]-(v[j-1] if j else 0)) -
                          (2*v[j-step] if j >= step else 0))
    return out


def direct(a, p, Q):
    # Independent binomial expansion of the sum in (28).
    out = [0]*len(Q)
    r = 2
    while (start := (r-1)*a-(2*r-1)*p-1) < len(Q):
        for i in range(start, len(Q)):
            out[i] += 4*(r+1)*sum(comb(i-start-j+r+2, r+2)*Q[j]
                                   for j in range(i-start+1))
        r += 1
    return out


def main():
    cutoff = 80000
    Q = no_ones(cutoff)
    base = [1]+[0]*900
    for k in range(2, len(base)):
        for j in range(k, len(base)):
            base[j] += base[j-k]
    assert base == Q[:len(base)]
    tested = 0
    for a in range(16, 51, 3):
        for p in range(2, a//4+1):
            assert direct(a, p, Q[:151]) == cost(a, p, Q[:151])
            tested += 151
    print("direct coefficient checks", tested)
    print("a P final_K uniform_final_B first_failed_K floor(1e6*cost/Q) at final_K and next")
    for a in (64, 128, 256, 512, 1024, 2048, 4096):
        for p in (max(2, a//64), a//8, a//4):
            v = cost(a, p, Q)
            stop = next(j for j in range(2, len(Q)) if v[j] >= Q[j])
            end = stop-1
            assert min(v) == 0 and all(v[j] < Q[j] for j in range(2, end+1))
            assert v[0] == v[1] == 0
            print(a, p, end, a+1-p//2+end, stop,
                  v[end]*10**6//Q[end], v[stop]*10**6//Q[stop])
    # A certificate at the worst (smallest) a also applies for all larger a with P fixed.


if __name__ == "__main__":
    main()
