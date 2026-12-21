"""Transport inequalities and the loss of variation after clipping."""
from itertools import combinations_with_replacement


def hs(high, low):
    return all(h >= l >= hnext for h, l, hnext in zip(high, low, high[1:]+(0,)))


def comparisons(x):
    return sum((len(x)-1-2*i)*v for i, v in enumerate(x))


def square(x):
    return sum(v*v for v in x)


def sides(x):
    return sum(max(0, v)**2 for v in x), sum(min(0, v)**2 for v in x)


total = up_only = mixed = 0
for n in range(3, 8):
    rows = [tuple(reversed(v)) for v in combinations_with_replacement(range(5), n)]
    # Enumerate endpoints with any single addition, removal, or one of each.
    for ref in rows:
        attainable = {ref: (0, 0)}
        for middle in rows:
            if middle == ref:
                continue
            if hs(ref, middle):
                attainable[middle] = (0, 1)
            if hs(middle, ref):
                attainable[middle] = (1, 0)
                for end in rows:
                    if hs(middle, end):
                        attainable.setdefault(end, (1, 1))
        d = sum(ref)
        centered = [n*v-d for v in ref]
        pos, neg = sides(centered)
        lo, hi = centered[-1], centered[0]
        for actual, (plus, minus) in attainable.items():
            # Positions in units of 1/n, centered at the reference mean.
            clamped = [min(hi, max(lo, n*v-d)) for v in actual]
            assert all(clamped[i] >= centered[i+minus] for i in range(n-minus))
            assert all(clamped[i] <= centered[i-plus] for i in range(plus, n))
            newpos, newneg = sides(clamped)
            assert newpos >= pos-minus*hi**2
            assert newneg >= neg-plus*lo**2
            distance = sum(abs(x-y) for x, y in zip(centered, clamped))
            assert distance <= (plus+minus)*(hi-lo)
            linear_change = comparisons(centered)-comparisons(clamped)
            assert abs(linear_change) <= (n-1)*distance
            loss = n*(square(centered)-square(clamped)+linear_change)+sum(clamped)**2
            assert loss <= n*(minus*hi**2+plus*lo**2+(n-1)*distance)+distance**2
            total += 1
            up_only += plus == 1 and minus == 0
            mixed += plus == minus == 1
print("Endpoint comparisons including equality:", total)
print("One addition, one of each:", up_only, mixed)

# Exponents of log b apart from the fixed constants in the proof.
# Fractional exponents in the variance bound measured in quarters.
w, out, steps, eta = 4, 3, 1, -1
assert out+steps == w and out+2*eta == 1
assert 4*w-2*5 > 4 and 4*steps-5 < 0
assert w-2 > 1  # W/H^2 times log b times a large fixed constant
assert 2+1 < w  # k log b absorbed in small-support estimate
print("Propagation and support exponents checked")
