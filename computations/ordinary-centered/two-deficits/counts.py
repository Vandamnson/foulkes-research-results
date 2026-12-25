"""Character checks for two missing rows at odd b using the preceding Newton routine."""
from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'cubic-projection'))
from counts import multiplicity, exterior, reductions


def check(a, b, alpha, beta):
    assert b % 2 == 1 and b > a
    assert sum(alpha) == 2*b+sum(beta)
    assert len(alpha)+len(beta)+2 <= a
    S = multiplicity(a, (b, b)+beta, alpha, 0)
    T = multiplicity(b, (b,)*(b-a+2)+beta, alpha, b-a)
    assert 0 <= S <= T
    print('a b', a, b, 'excess', alpha, 'additional deficits', beta, 'S T', S, T)
    exterior.cache_clear()
    reductions.cache_clear()


if __name__ == '__main__':
    for a in (4, 6, 8, 10):
        check(a, a+1, (2*(a+1),), ())
    check(5, 7, (14,), ())
    check(4, 5, (11,), (1,))
    check(6, 7, (15,), (1,))
    check(6, 7, (16,), (2,))
    check(6, 7, (10, 4), ())
    check(6, 7, (10, 5), (1,))
    check(6, 7, (10, 6), (2,))
