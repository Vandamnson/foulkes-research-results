"""Additional exterior checks for the Koszul sum. Exact integer arithmetic."""
import sys
sys.path.insert(0, "../odd-exterior")
from gaussian import G, mul, diff
assert __debug__


def highest(a):
    return {len(a)-1-2*j: a[j]-(a[j-1] if j else 0)
            for j in range((len(a)+1)//2)}


def loss(f):
    return {j: x for j, x in highest(f).items() if x < 0}


def check():
    tests = strings = blocks = 0
    bad = []
    for h in range(2, 23):
        D = 2*h-1
        for x in range(1, h):
            for i in range(1, x):
                f = tuple(diff(G(x+i, D-x-i), G(x-i, D-x+i)))
                tests += 1
                assert min(f) >= 0
                if not loss(f):
                    continue
                assert not loss(mul(f, (1, 1)))
                t = highest(mul(f, (1, 1, 2, 1, 1)))
                if i == 1:
                    for e in range(4, len(f)-1):
                        strings += 1
                        assert not set(loss(mul(f, (1,)*(e+1))))-{0}
                        if t.get(e, 0) < 0:
                            bad.append((h, x, e+1, t[e]))
                else:
                    for s in range(len(f)+4+i):
                        blocks += 1
                        rem = sum(min(0, t.get(s+i-2*j, 0))
                                  for j in range(1, min(i, s)+1))
                        assert t.get(s+i, 0)+rem >= 0
    assert bad == [(6, 5, 5, -1)]
    print("triples", tests, "strings", strings, "blocks", blocks)
    print("exception for the additional inequality (h,x,M,value)", bad)


if __name__ == "__main__":
    check()
