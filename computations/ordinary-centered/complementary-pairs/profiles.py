"""Compare two choices of width in the exact character recurrence."""
from pathlib import Path
from sys import path
path.insert(0, str(Path(__file__).resolve().parents[1]/"deficit-strips"))
from levels import series
assert __debug__


def check(a, b, l, h, end):
    assert 0 < a < b and l+2 <= len(h)
    assert h[0] <= a-2 and h == tuple(sorted(h, reverse=True))
    start = len(h)
    assert 2*end+sum(h) <= a*b
    old = []
    u, v = h[l:l+2]
    print("a b l h", a, b, l, h, "B", start, "through", end)
    for n in range(a, b+1):
        def get(j):
            mu = h[j:]
            beta = tuple(n-2-i for i in h[:j][::-1])
            f = series(n, a+b-n, j, len(mu), j, end-j+sum(mu))
            return [f(mu, beta, B) for B in range(start, end+1)]
        j = l+1 if l%2 == 0 else l+2*(u+v > n-2)
        r = n-sum(h[j:])-sum(n-2-i for i in h[:j])
        t = sum(h[l+2:])+sum(n-2-i for i in h[:l])
        delta = 2+(u-v if l%2 == 0 else abs(u+v-(n-2)))
        assert delta == r+t
        row = get(j)
        assert min(row) >= 0 and row == get(l+(j == l))
        if old:
            d = [q-p for p, q in zip(old, row)]
            assert min(d) >= 0
            first = next(i for i, z in enumerate(d, start) if z)
            print(" n j R Delta", n, j, r, delta, "first gain", first, "zeros",
                  d.count(0), "last S T", old[-1], row[-1], flush=True)
        old = row
    return (end-start+1)*(b-a)


if __name__ == "__main__":
    total = 0
    for args in [(12, 13, 0, (7, 7, 2, 1), 25), (12, 14, 0, (8, 6, 3, 2), 25),
                 (12, 13, 1, (10, 6, 5, 1), 25), (12, 14, 1, (10, 7, 5, 2), 25),
                 (12, 13, 2, (10, 10, 6, 6, 1), 24), (12, 13, 1, (10, 6, 3, 2), 25)]:
        total += check(*args)
    print("step comparisons", total)
