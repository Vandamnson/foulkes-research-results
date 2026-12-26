"""Binary residual estimates and cubic orbit counts in the small dimensions."""
from collections import Counter
from itertools import combinations_with_replacement as multiset


def binary(n, r):
    # Second-letter weights on Sym^n(Sym^2), then tensor by Sym^r.
    char = Counter(i+2*j for i in range(n+1) for j in range(n-i+1))
    assert all(char[x]-char[x-1] == int(not x % 2) for x in range(n+1))
    prod = Counter()
    for i, a in char.items():
        for j in range(r+1):
            prod[i+j] += a
    pieces = [prod[j]-prod[j-1] for j in range((2*n+r)//2+1)]
    assert all(0 <= x <= r+1 for x in pieces)
    return max(pieces)


def orbit(f, m):
    count = 0
    for roots in multiset(range(m), f):
        if roots[0] or not roots[-1]:
            continue
        freq = Counter(roots)
        dim = f*f-sum(x*x for x in freq.values())
        r = max(freq.values())
        codim = []
        for d in [2, 3, 4]:
            chars = Counter(sum(samples) % m for samples in multiset(roots, d))
            codim.append(sum(chars.values())-max(chars.values()))
        q, c, u = codim
        assert c + f-r > dim and u > dim
        assert 3*q+u > dim+f*f-f if f == 3 else True
        assert 6*c >= f*(f+3)*(f-r)
        count += 1
    return count


if __name__ == "__main__":
    top = max(binary(n, r) for n in range(80) for r in range(34))
    print("binary character products", 80*34, "peak multiplicity", top)
    print("finite-order spectra tested",
          sum(orbit(f, m) for f in range(3, 8) for m in range(2, 9)))
