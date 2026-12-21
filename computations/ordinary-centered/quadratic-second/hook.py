"""Finite coefficients for the example in Section 13. Exact integer arithmetic."""
from collections import Counter
from functools import cache
from math import comb, exp, log, log1p, fsum
from character import extractor

assert __debug__


def hook(n, f, p, k, B):
    # Positive ordinary exponent p and transposed remainder exponent k.
    # The pure denominator and numerator each use a triangular set of sites.
    # Pack the binary polynomial in base x, with room for signed crossings.
    bound = 8*(k+1)**3*comb((f+1)**2+n, n)
    bits = bound.bit_length()+2
    x = 1 << bits
    # At most k+1 negative powers of x are applied at the end.
    mask = (1 << (bits*(B+k+2)))-1
    cap = p+k

    @cache
    def gaussian(i, j):
        if i < 0 or j < 0:
            return 0
        if i*j == 0:
            return 1
        return (gaussian(i-1, j)+(gaussian(i, j-1) << (i*bits))) & mask

    @cache
    def group(i, j, r):
        m = f-i-j
        if j:
            return (gaussian(m+1-r, r) << (bits*comb(r, 2))) & mask
        return gaussian(m, r)

    # Positive exponents in decreasing order keep intermediate tables small.
    state = {(0, 0, 0): 1}
    for i in range(min(f, cap), -1, -1):
        for j in (1, 0):
            if i+j == 0:
                continue
            temp = Counter(state)
            for (count, u, v), val in state.items():
                top = min(n-count, (cap-u)//i if i else n, k-v if j else n)
                for r in range(1, top+1):
                    if term := group(i, j, r):
                        temp[count+r, u+i*r, v+j*r] += val*term & mask
            state = temp

    # Crossings (1-T)(1-T/x)/((1+X)(1+X/x)(1+X/T)).
    data = Counter()
    for (count, u, v), val in state.items():
        if u >= p-2:
            data[u, v] += val*group(0, 0, n-count) & mask
    total = 0
    for i in range(k+1):
        for j in range(k+1-i):
            v = k-i-j
            for b, w in ((0, x), (1, -1-x), (2, 1)):
                total += (-1)**(i+j)*data[p+i-b, v]*w*sum(x**(k-l) for l in range(j+1))
    raw = (1-x)*total
    shift = (B+k+1)*bits
    result = ((raw+(1 << (shift-1))) >> shift) % x
    assert result <= bound
    return result


def profile():
    w, z = log(2), 1/3
    tail = fsum(log1p(z*2**(-i))-log1p(-z*2**(-i)) for i in range(1, 70))
    t = tail/w
    h = log1p(z)/w
    H = 2*fsum(z**l/l**2 for l in range(1, 70, 2))/w
    v = (H-tail)/w
    ratio = z*exp(tail)
    assert 0 < ratio < 1 and 0 < v < .5 and 0 < h < 1
    print("t h v limit", *(f"{c:.10f}" for c in (t, h, v, ratio)), flush=True)
    print("a p k B S T ratio", flush=True)
    for a in (5, 6, 7, 8, 10, 12, 14, 16, 20, 24, 28):
        b = a+1
        p, k, B = round(t*a), round(h*a), round(v*a*a)
        assert 1+k+2 <= a and a*b-p-k >= 2*B and B >= p
        S, T = (hook(n, f, p, k, B) for n, f in ((a, b), (b, a)))
        if a <= 8:
            for n, f, m in ((a, b, S), (b, a, T)):
                read = extractor(f, 0, (1, 0, 1, 0))
                assert m == read(n, (B, p, k))
        assert 0 <= S <= T
        print(a, p, k, B, S, T, f"{S/T:.8f}" if T else "undefined", flush=True)


if __name__ == "__main__":
    profile()
