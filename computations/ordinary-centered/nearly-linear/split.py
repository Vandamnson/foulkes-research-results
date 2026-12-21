"""Exact checks of the reserved-row division and of the hook-ratio estimate."""
from fractions import Fraction as F
from functools import cache
from itertools import accumulate
from math import isqrt, prod
from random import Random
from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "linear-area"))
from support import parts

assert __debug__


def split(total, n, forbidden):
    # Use integer comparisons on n times the actual deviation.
    assert n >= 3
    used = set(forbidden)
    answer = []
    deviation = 0
    for _ in range(n-2):
        side = 1 if deviation <= 0 else -1
        j = (total+n-1)//n if side == 1 else total//n
        while j in used:
            j += side
        assert 8*abs(n*j-total) <= total
        deviation += n*j-total
        assert 8*abs(deviation) <= total
        answer.append(j)
        used.add(j)
    left = total-sum(answer)
    for i in range((7*total+8*n-1)//(8*n), (9*total)//(8*n)+1):
        j = left-i
        if i not in used and j not in used and i != j:
            answer.extend([i, j])
            break
    assert len(answer) == len(set(answer)) == n
    assert not set(answer).intersection(forbidden)
    assert sum(answer) == total
    assert all(total <= 2*n*j <= 4*total for j in answer)
    return answer


def test_split():
    rng = Random(37513)
    cases = 0
    for n in (8, 17, 41, 99, 193, 250):
        a = n**4
        for j in range(125):
            ns = min(j % 7, n//4)
            removed = [rng.randint(1, 4) for _ in range(ns)]
            total = rng.randrange(a//5, a//3) if n >= 41 else rng.randrange(200*n*n, 400*n*n)
            occupied = {total//n+i for i in range(-n//3, n//3+1)}
            occupied.update(rng.randint(total//(2*n), (2*total)//n) for _ in range(n))
            old = [total-sum(removed)]+removed+[0]*(n-ns-1)
            new = split(total, n, occupied)
            assert all(u >= v for u, v in zip(accumulate(sorted(old, reverse=True)),
                                               accumulate(sorted(new, reverse=True))))
            cases += 1
    print("integer splits with occupied indices", cases)
    # Test the scale inequalities with a value that is large enough to put
    # log(a)^8 underneath a^(1/4). Do not materialize lists of that length.
    a = 2**512
    H = 355  # ceil(512 log 2)
    B = a*a//(H*H)
    delta = a//8
    p = a-delta
    n = isqrt(isqrt(a))
    l = H**8
    h = a//H
    # One tall component and a long held row, plus a marked pair.
    s = p-h-2
    E = h*(h+1)//2
    Enew = (h-l)*(h-l+1)//2
    total = s+l
    assert B//2 < E < B and E-Enew >= a*H**3//2
    assert h-l >= a//H**5 and 2*(l+1)*total < n*s
    assert total >= 1000*n*n and l*100 < n
    print("a = 2^512, high column deletion and degree bounds pass")


@cache
def hook(shape, q):
    return prod(1/(1-q**(w-k+sum(x > k for x in shape[j+1:])))
                for j, w in enumerate(shape) for k in range(w))


def test_hook():
    count = 0
    for q in (F(1, 3), F(3, 5), F(12, 13)):
        for n in range(1, 14):
            for shape in parts(n):
                for l in range(1, min(n, 5)+1):
                    new = list(shape)
                    for _ in range(l):
                        new[-1] -= 1
                        if new[-1] == 0:
                            new.pop()
                    new = tuple(new)
                    N = 9
                    ratio = hook(shape, q)/(hook(new, q)*hook((1,), q)**N)
                    assert ratio <= (1-q)**(N-l)
                    count += 1
    print("hook comparisons", count)


if __name__ == "__main__":
    test_split()
    test_hook()
