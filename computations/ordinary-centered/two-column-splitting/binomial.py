"""Find all possible failures of the raw Gaussian differences up to L=257."""
from collections import Counter
from math import comb


def binomials(L):
    # Rows as vectors of U_0, U_2, ... multiplicities. L is odd.
    assert L % 2
    prev = [1]
    yield [1]
    for j in range(1, L//2 + 1):
        degree = j*(L-j)
        row = prev + [0]*(L+1-2*j)
        for i in range(degree, L-j, -1):
            row[i] -= row[i-(L-j+1)]
        for i in range(j, degree+1):
            row[i] += row[i-j]
        assert row == row[::-1] and sum(row) == comb(L, j)
        prev = row
        v = [row[i] - row[i-1] for i in range(degree//2, 0, -1)] + [1]
        assert min(v) >= 0
        yield v


def dominates(v, w):
    return all(a >= b for a, b in zip(v, w)) and len(v) >= len(w)


def difference(v, w):
    return [a-b for a, b in zip(v, w)] + v[len(w):]


def string_multiple(v, t):
    # Coefficients of U_j, j>=0 of parity t-1, in [t] times sum v_i U_{2i}.
    top = 2*(len(v)-1) + t-1
    partial = [0]
    for a in v:
        partial.append(partial[-1]+a)
    return [partial[min(len(v), (j+t-1)//2+1)] - partial[abs(j-t+1)//2]
            for j in range((t-1) % 2, top+1, 2)]


def needs_gaussian(v):
    # The negative part is supported at zero and is offset at weights two and four.
    return min(v[1:]) >= 0 and min(v[1:3]) >= -v[0]


def verify(limit=257):
    exceptional = []
    counts = Counter()
    for L in range(5, limit+1, 2):
        rows = list(binomials(L))
        for J in range(2, len(rows)):
            # From index 9 onward, distances two and three generate all distances.
            for K in (J-2, J-3):
                if K >= 9:
                    assert dominates(rows[J], rows[K]), (L, K, J)
                    counts['comparisons from index 9'] += 1
            if J >= 13:
                # Use 11 as intermediate index for K<=8.
                continue
            for K in range(min(J-1, 9)):
                counts['comparisons from indices below 9'] += 1
                if dominates(rows[J], rows[K]):
                    continue
                assert J != 11 or L < 27, (L, K, J)
                i = (J-K)//2 if (J-K) % 2 == 0 else (L-K-J)//2
                x = K+i
                d = L-2*x
                assert i >= 1 and d >= 3 and J == min(K+2*i, L-K-2*i)
                v = difference(rows[J], rows[K])
                counts['raw differences with a negative coefficient'] += 1
                if i == 1:
                    # A sufficient finite test for t >= 2. For longer lengths
                    # all weights of the raw difference are nonnegative.
                    for t in range(2, 2*len(v)):
                        w = string_multiple(v, t)
                        if min(w) < 0:
                            assert t % 2 == 1 and needs_gaussian(w), (L, x, i, t)
                            counts['extra factor needed at i=1'] += 1
                elif needs_gaussian(v):
                    counts['offset at two and four'] += 1
                else:
                    assert K == 0 and min(v[1:]) >= 0 and min(v[1], v[4]) >= -v[0]
                    assert d == 3 and i % 2 == 1 and i >= 3
                    exceptional.append((L, x, i, i))
    return counts, exceptional


if __name__ == '__main__':
    stats, cases = verify()
    print('Odd L through 257')
    for key, val in sorted(stats.items()):
        print(key, val)
    print('Offset using weights two and eight', len(cases))
    print('First and last (L,x,i,t)', cases[0], cases[-1])
