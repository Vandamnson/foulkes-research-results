"""Labelled simultaneous wedge kernels, by letter content, over F_1009."""
from itertools import combinations, combinations_with_replacement, product

assert __debug__
MOD = 1009


def rank(vectors):
    pivots = {}
    size = 0
    for col in vectors:
        size += 1
        while col:
            row = max(col)
            a = col[row]
            if row not in pivots:
                b = pow(a, -1, MOD)
                pivots[row] = {r: b*x % MOD for r, x in col.items()}
                break
            for r, x in pivots[row].items():
                y = (col.get(r, 0)-a*x) % MOD
                if y:
                    col[r] = y
                else:
                    col.pop(r, None)
    return size, size-len(pivots)


def wedge_columns(v, n, low, high, weight):
    # Bit (j*v+i) is the copy of basis letter i in position j.
    placements = [[sum(1 << (j*v+i) for j in J)
                   for J in combinations(range(n), r)]
                  for i, r in enumerate(weight)]
    mask = (1 << v)-1
    for pieces in product(*placements):
        m = sum(pieces)
        deg = [(m >> (v*j) & mask).bit_count() for j in range(n)]
        if not all(lo <= x <= hi for lo, x, hi in zip(low, deg, high)):
            continue
        col = {}
        for j, (x, hi) in enumerate(zip(deg, high)):
            if x == hi:
                continue
            for i in range(v):
                bit = 1 << (v*j+i)
                if m & bit:
                    continue
                col[(i, m | bit)] = (-1)**(m & (bit-1)).bit_count()
        yield col


def run(v, n, defect, extra, limit):
    low = [1+int(j < defect) for j in range(n)]
    high = [v-2+extra+int(j < defect) for j in range(n)]
    cutoff = v+n-1+defect
    skipped, blocks, tested, null, edge = 0, 0, 0, 0, 0
    for weight in combinations_with_replacement(range(n+1), v):
        D = sum(weight)
        if D > limit or D < sum(low):
            continue
        # A single copy of an absent letter at any extendible
        # site is a unique donor, hence this weight is injective.
        if weight[0] == 0 and D < sum(high):
            skipped += 1
            continue
        m, k = rank(wedge_columns(v, n, low, high, weight))
        if not m:
            continue
        blocks += 1
        tested += m
        if D <= 2*v-4 and D < cutoff:
            assert not k, (v, n, low, high, weight, k)
            null += k
        else:
            edge += k
    print(v, n, defect, extra, limit, skipped, blocks, tested, null, edge)
    return blocks, tested, null, edge


if __name__ == "__main__":
    print("v n defect upper-extra limit absent tested-blocks columns forbidden-null outside-null")
    data = [run(v, n, c, extra, limit)
            for v, n, limit in [(5,3,7), (6,3,9), (7,3,10), (6,4,8)]
            for c, extra in [(0,0), (1,0), (0,1)]]
    totals = list(map(sum, zip(*data)))
    assert totals[-1] > 0
    print("totals", *totals)
