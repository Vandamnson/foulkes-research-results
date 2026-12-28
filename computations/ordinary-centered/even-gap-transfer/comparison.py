"""Compare each summand at even gaps. Check the odd obstruction separately."""
from collections import Counter
from decomposition import K, parts, hook, occupied, clean, add, hw, mul, G, string


def compare(a, b, m, l, verbose=False):
    x = dict(parts(b, a, m, l))
    y = dict(parts(a, b, m, l))
    f = ()
    for s in sorted(x):
        z = clean(add(x[s], y.get(s, ()), -1))
        assert min(hw(z).values(), default=0) >= 0, (a, b, m, l, s)
        f = add(f, z)
        if verbose:
            print("s" if s else "hook", s or "", "source", sum(y.get(s, ())),
                  "target", sum(x[s]), "largest weight in difference", len(z)-1)
    assert clean(f) == clean(add(K(b, a, m, l), K(a, b, m, l), -1))
    return len(x), len(hw(f))


def main():
    counts = Counter()
    for a in range(3, 13):
        for b in range(a+2, a+9, 2):
            for m in range(1, a-1):
                for l in range(1, m+1):
                    p = m+l
                    h = clean(add(hook(b, a, p), hook(a, b, p), -1))
                    assert min(hw(h).values(), default=0) >= 0
                    k, w = compare(a, b, m, l)
                    counts["pairs of orders and column heights"] += 1
                    counts["pieces"] += k
                    counts["strict rows"] += w
                    counts["legal rows"] += (a*b-p)//2-1
                    if p < a:
                        counts["below earlier area bound"] += 1
    for s, v in sorted(counts.items()):
        print(s, v)
    print("example a=9 b=13 m=4 l=2")
    compare(9, 13, 4, 2, True)
    h = clean(add(hook(7, 4, 3), hook(4, 7, 3), -1))
    assert hw(h)[0] < 0 and min(hw(mul(string(2), h)).values()) > 0
    print("a=4 b=7 p=3, negative bare hook multiplicities",
          {k: v for k, v in hw(h).items() if v < 0})


if __name__ == "__main__":
    main()
