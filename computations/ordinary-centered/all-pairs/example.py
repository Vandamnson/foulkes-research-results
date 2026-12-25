"""Evaluate six pair sites and check the deficit family and powers."""
from itertools import product


def det(row):
    if len(set(row)) < 3:
        return 0
    return (-1)**sum(a > b for i, a in enumerate(row) for b in row[i+1:])


def invariant(swaps):
    out = 0
    for labels in product(range(3), repeat=6):
        x, y = labels[:3], labels[3:]
        val = det(x)*det(y)
        for sw in swaps:
            u = [y[i] if i in sw else x[i] for i in range(3)]
            v = [x[i] if i in sw else y[i] for i in range(3)]
            val *= det(u)*det(v)
        out += val
    return out


for sw, target in [([(), (), (), ()], 0), ([(0,), (), (), ()], 0),
                   ([(0,), (1,), (), ()], 6)]:
    val = invariant(sw)
    assert val == target
    print("exchanges", sw, "value", val)

count = 0
for g in range(1, 35):
    for s in range(1, 47):
        for n in range(g+s+12+(g+s) % 2, g+s+64, 2):
            a = 6*n-3*g-6-2*s
            b, c = a+g, a+g+2
            h, middle = 2*n, a-3-2*n-s
            assert n % 2 == c % 2 == 0 and middle >= 0
            assert h*(c+3)+middle*c+s*(c-2) == a*b
            assert 3*n+27+s+3+3*(n-g-s-12) == a
            assert 4*(n//2) == h
            assert 2*a+6*n-2*s == 3*c
            count += 1
            if (n, g, s) == (14, 1, 1):
                print("a b c h middle s", a, b, c, h, middle, s)
print(count, "parameter checks")

for n, g, s in [(14, 1, 1), (40, 7, 14), (46, 22, 11), (200, 47, 121)]:
    for v in (0, 1, n, n*n, 10**10, 10**100):
        a = 6*n-3*g-6-2*s+4*v
        b = a+g
        c = b+2
        assert c % 2 == 0 and c-2 >= 4*v
        assert 2*n*(c+3)+(a-3-2*n-s)*c+s*(c-2)+4*v == a*b
        assert 2*a+6*n-2*s+4*v == 3*c
        assert 2*(4*v)+4*v == 3*(4*v)
print("24 extensions with an auxiliary bottom row, including v=10^100")
