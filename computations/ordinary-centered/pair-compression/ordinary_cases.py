"""Direct ordinary plethysms against mixed characters at site differences t-2."""
from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).resolve().parents[1]/"paired-sites"))
from ordinary import ordinary, mixed, symmetric, reductions


def check(a, b, r, parts):
    lam = parts+(0,)*(a-len(parts))
    c = b+r-2
    g = b-a
    assert sum(lam) == a*b and lam == tuple(sorted(lam, reverse=True))
    assert c % 2 == 0 and lam[a-r] < c
    x = tuple(t-c for t in lam if t > c)
    y = tuple(c-t for t in reversed(lam) if t < c)
    S, T = ordinary(a, b, parts), ordinary(b, a, parts)
    assert S == mixed(a, y, x, r-2)
    assert T == mixed(b, (c,)*g+y, x, g+r-2)
    assert 0 <= S <= T
    h = len(x)
    print("a b r", a, b, r, "lambda", parts, "J h H", sum(x), h,
          sum(max(0, z-3) for z in x), "S T", S, T)
    symmetric.cache_clear()
    reductions.cache_clear()


if __name__ == "__main__":
    check(3, 4, 2, (9, 3))
    check(3, 4, 2, (8, 2, 2))
    check(4, 5, 3, (11, 5, 4))
    check(4, 5, 3, (10, 4, 4, 2))
    check(4, 6, 2, (10, 8, 4, 2))
    check(4, 6, 2, (10, 6, 5, 3))
    check(5, 6, 4, (9, 7, 7, 7))
    check(5, 6, 4, (10, 7, 7, 6))
    check(5, 6, 4, (12, 7, 6, 5))
