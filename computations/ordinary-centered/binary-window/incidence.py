"""Check both expansions and the weight windows on actual transverse slices."""
from functools import cache
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1]/"common-roots"))
from cluster import G, wedge, add, mul, hw
from mixed import direct, grass
from full import clean
assert __debug__


@cache
def factor(s, i, u, k, l):
    if not i:
        return (1,)
    delta = u+k+i
    # Resolve the exterior power of the kernel to the right.
    out = ()
    for j in range(l+1):
        p = mul(wedge(s, l-j), mul(G(s-i, j), G(i, delta-j-i-1)))
        out = add(out, p, (-1)**j)
    assert all(x > 0 for x in hw(out).values())
    assert max(hw(out), default=-1) <= l*(s-l+1)+i*(u+k-1)
    return clean(out)


def test(a, g, h, r, alpha):
    b, L, m = a+g, a-h, h+g
    q = r+alpha[0]
    p = (L-2)*r+sum(alpha)
    assert len(alpha) < m
    assert r+2*alpha[0]+sum(alpha)+m*r+2*(r == 2) <= a
    lower = q+a*m
    window = (m+h)**2//4

    @cache
    def K(s, c):
        beta = (r,)*(s-L)
        x = clean(direct(s, c, r, alpha, beta))
        assert x == clean(grass(s, c, r, alpha, beta))
        return x

    @cache
    def Q(s, c):
        out = ()
        for j in range(s-L+1):
            out = add(out, mul(wedge(c, j), K(s-j, c)), (-1)**j)
        return clean(out)

    source = target = ()
    layers = neg = checked = individual = 0
    for s in range(L, b+1):
        u, k = a-s, b-s
        right = mul(Q(s, a), G(a, k))
        target = add(target, right)
        if u < 0:
            for t, mult in hw(right).items():
                if mult < 0:
                    assert a*b-p-t <= 2*lower
            continue
        left = mul(Q(s, b), G(b, u))
        source = add(source, left)
        init = last = ()
        for i in range(k+1):
            z = ()
            for l in range(i+1):
                z = add(z, mul(Q(s, a+k-l), factor(s, i, u, k, l)), (-1)**(i-l))
            z = clean(z)
            layers += 1
            radius = (u+i)*(k-i)
            for t, mult in hw(z).items():
                checked += 1
                if mult < 0:
                    neg += 1
                    if neg == 1:
                        print('first negative Z at a b s i t', a, b, s, i, t,
                              'coefficient', mult, 'radius', radius, flush=True)
                    assert a*b-p-t+radius <= 2*lower
            y = mul(z, G(u+i, k-i))
            x = mul(z, G(k+i, u-i)) if i <= u else ()
            init, last = add(init, x), add(last, y)
            for t, mult in hw(add(y, x, -1)).items():
                if a*b-p-t > 2*lower and (t >= window or g % 2 == 0):
                    individual += 1
                    assert mult > 0
        assert clean(init) == clean(left) and clean(last) == clean(right)
    assert clean(source) == K(a, b)
    assert clean(target) == K(b, a)
    old, new = hw(source), hw(target)
    pairs = []
    for B in range(lower+1, (a*b-p)//2+1):
        t = a*b-p-2*B
        if t >= window or g % 2 == 0:
            y, x = new.get(t, 0), old.get(t, 0)
            assert y >= x >= 0
            pairs.append((x, y))
    assert pairs
    print("a b h r excess", a, b, h, r, alpha, "layers", layers, "Z entries", checked,
          "negative", neg, "layer differences", individual, "comparisons", len(pairs),
          "at B", lower+1, pairs[0], flush=True)


if __name__ == "__main__":
    for case in [(11, 1, 1, 2, (1,)), (13, 1, 2, 2, (1,)), (15, 1, 3, 2, (1,)),
                 (13, 2, 1, 2, (1,)), (14, 1, 2, 2, (1, 1)), (15, 1, 1, 4, (1,))]:
        test(*case)
