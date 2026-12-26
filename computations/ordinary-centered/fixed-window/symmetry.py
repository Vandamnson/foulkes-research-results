"""Finite-order cubic tests with diagonal roots of unity, and cut bounds."""
from collections import Counter
from itertools import combinations_with_replacement as multisets
from math import comb


def cases(f, mod):
    num = 0
    for w in multisets(range(mod), f):
        if w[0] or w[-1] == 0:
            continue
        n = Counter(w)
        orbit = f*f - sum(j*j for j in n.values())
        counts = Counter((i+j+k) % mod for i, j, k in multisets(w, 3))
        # Enumerating repeated letters by positions counts eigenvalue
        # multiplicities in the symmetric power, not just distinct weights.
        N = comb(f+2, 3)
        assert sum(counts.values()) == N
        B = N-max(counts.values())
        assert 6*B > f*orbit
        assert B >= comb(f-1, 2) + f
        if f <= 5:
            # Max dimension of a product of Grassmannians in the eigenblocks.
            bound = comb(f, 2)
            table = {0: 0}
            for b in counts.values():
                more = {}
                for i, val in table.items():
                    for j in range(min(b, bound-i)+1):
                        more[i+j] = max(more.get(i+j, 0), val+j*(b-j))
                table = more
            for k in range(2, bound+1):
                assert k*(N-k)-table[k] > orbit
        num += 1
    return num


def costs(f, k):
    B3 = comb(f-1, 2)+f
    B4 = comb(f, 3)+comb(f-1, 2)+2*f-2
    assert B4 > f*f-f
    if f <= 5:
        assert 2*(comb(f+2, 3)-B3) > comb(f+2, 3)
        for i in range(2, comb(f, 2)+1):
            assert i*(B3-i+1) >= f*f-f
    assert min(B4*comb(k, 2), k*B3+B4*comb(k, 3)) > f*f-f+k*k-k
    assert comb(f+3, 4)*(k-2+comb(k-2, 3)) > k*k-k
    assert comb(f+2, 3)*(1+comb(k-2, 2)) > k*k-k


if __name__ == "__main__":
    for f in range(4, 10):
        n = sum(cases(f, m) for m in range(2, 9))
        print("dimension", f, "normalized lists tested", n)
    for f in range(4, 41):
        for k in range(3, 501):
            costs(f, k)
    print("interior orbit bounds tested", 37*498)
