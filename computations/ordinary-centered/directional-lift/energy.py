"""Exact support and row-sum checks for the tensor Casimir estimate."""
from collections import Counter
from itertools import permutations, product


def raise_root(a, i, j):
    b = list(a)
    b[i] += 1
    b[j] -= 1
    return tuple(b)


def large(d, n):
    basis = [tuple(1+int(j==i) for i in range(d)) for j in range(d)]
    gram = Counter()
    for i,j in permutations(range(d),2):
        rows = Counter()
        leaks = {}
        for word in product(range(d), repeat=n):
            for pos, l in enumerate(word):
                a = basis[l]
                z = raise_root(a,i,j)
                c2 = (a[i]+1)*a[j]
                assert c2 <= 6 and (z in basis)==(l==j)
                out = word[:pos]+(z,)+word[pos+1:]
                if z in basis:
                    assert z==basis[i] and c2==4
                    r = word[:pos]+(i,)+word[pos+1:]
                    rows[r] += 1
                else:
                    assert out not in leaks
                    leaks[out] = word
                    gram[word] += c2
        # Add absolute row sums of E^* E. All entries are nonnegative.
        for out, mult in rows.items():
            for pos, l in enumerate(out):
                if l==i:
                    pre = out[:pos]+(j,)+out[pos+1:]
                    gram[pre] += 4*mult
    assert len(gram)==d**n
    assert max(gram.values()) <= 4*n*(n+d-1)+6*d*d*n
    return max(gram.values())


def small(d, sites):
    # Choose x_1 as the first letter. -1 sends a transfer to a spectator.
    base = tuple(tuple(t+1+(t-s if j==0 else 0) for j in range(d))
                 for s,t in sites)
    k = len(sites)
    support = set()
    for choices in product(range(-1,k), repeat=d-1):
        out = list(base)
        for i, pos in enumerate(choices,1):
            if pos<0:
                continue
            if out[pos][0]==sites[pos][1]:
                break  # The original x_1 exponent is exhausted.
            out[pos] = raise_root(out[pos], i, 0)
        else:
            support.add(tuple(out))
    maxima = [0]*4
    for i, j in permutations(range(d),2):
        rows = [Counter(), Counter()]
        cols = [Counter(), Counter()]
        for word in support:
            assert sum(a!=b for a,b in zip(base,word)) <= d-1
            for pos, a in enumerate(word):
                if not a[j]:
                    continue
                assert max(a)<=2*d+2 and (a[i]+1)*a[j] <= (2*d+3)**2
                b = raise_root(a,i,j)
                idx = int(a==base[pos])
                out = word[:pos]+(b,)+word[pos+1:]
                assert sum(a!=b for a,b in zip(base,out)) <= d
                rows[idx][out] += 1
                cols[idx][word] += 1
        for t, cnt in enumerate([rows[0],cols[0],rows[1],cols[1]]):
            maxima[t] = max(maxima[t], max(cnt.values(),default=0))
    assert all(a<=b for a,b in zip(maxima,[k,d,d,k]))
    return len(support), maxima


if __name__ == '__main__':
    for d in range(2,6):
        print('dimension, maximum absolute Gram row sums for 1 to 4 slots:',
              d, [large(d,n) for n in range(1,5)])
        sites = [(2,1),(1,2),(1,2),(d+1,d),(0,d),(2,d),(0,2)]
        count, sizes = small(d,sites)
        print('small-site support, exceptional and baseline row/column sizes:',
              count, sizes)
