"""Enumerate strip removals and compare with (20), (32), and (35)."""
from fractions import Fraction as Q
from functools import cache
from itertools import product
from math import factorial, prod
from pathlib import Path
import sys

assert __debug__
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "sum-bound"))
from characters import partitions


def transpose(shape):
    return tuple(sum(x > i for x in shape) for i in range(max(shape, default=0)))


@cache
def d(shape):
    col = transpose(shape)
    return Q(1, prod(v-j+col[j]-i-1
                     for i, v in enumerate(shape) for j in range(v)))


def from_shapes(shape):
    col = transpose(shape)
    # Vertical strips remove trailing rows inside each equal length group.
    runs = [(v, shape.count(v)) for v in sorted(set(shape), reverse=True)]
    sums = [Q(0)]*(len(shape)+1)
    content = {}
    for drops in product(*(range(n+1) for _, n in runs)):
        sub = tuple(x for (v, n), j in zip(runs, drops)
                    for x in (v,)*(n-j)+(v-1,)*j if x)
        weight = d(sub)/d(shape)
        sums[sum(drops)] += weight
        if sum(drops) == 1:
            i = next(k for k, (x, y) in enumerate(zip(shape, sub+(0,))) if x != y)
            content[shape[i]-1-i] = weight/sum(shape)
    assert sum(content.values()) == 1
    # Removing one labeled position. This tests atoms of both signs.
    assert sum(x*w for x, w in content.items())*sum(shape) == (
        sum(x*(x-1) for x in shape)-sum(x*(x-1) for x in col))
    return sums, content


def recurrence(shape):
    w = len(shape)
    e, majorant = [1]+[0]*w, [1]+[0]*w
    for l in reversed(transpose(shape)):
        old = e
        e = [sum(old[k]*factorial(l-k)//factorial(l-j) for k in range(j+1))
             if j <= l else 0 for j in range(w+1)]
        for j in range(1, w+1):
            majorant[j] += l*majorant[j-1]
    for j, val in enumerate(e):
        # Rational strengthening of exp(-j(j-1)/(2w)).
        assert val*w**j <= majorant[j]*prod(w-i for i in range(j))
    return e


def hooks():
    # For a hook (a*u,1^(a*v)), its two limiting atoms are u and -v.
    # Marking any fixed number of singletons uses successive deletion ratios.
    u, v, b = Q(3, 50), Q(2, 50), Q(1, 3)

    def R(x):
        return x/(1+b*x)

    print("a  atom error  marked singleton error  signed second moment error")
    for a in (100, 500, 2500, 12500):
        row, leg = int(a*u), int(a*v)
        # The hook dimensions are binomial(row+leg-1,leg).
        probs = {Q(row-1, a): Q(row-1, row+leg-1), -v: Q(leg, row+leg-1)}
        errors = [abs(probs[-v]-v/(u+v))]
        for l in (1, 2):
            actual = (u+v)*sum(p*R(x)**l/x for x, p in probs.items())
            limit = R(u)**l-R(-v)**l
            errors.append(abs(actual-limit))
        assert errors[0] == Q(4, a-10)
        assert max(errors[1:]) < Q(1, a)
        print(a, *(f"{float(x):.8f}" for x in errors))


def check():
    shapes = coefficients = mixed = 0
    for n in range(1, 17):
        for shape in partitions(n, n):
            direct, contents = from_shapes(shape)
            assert recurrence(shape) == direct
            # All shapes include their transposes in this enumeration.
            mixed += min(contents) < 0 < max(contents)
            shapes += 1
            coefficients += len(direct)
    print("nonempty partitions", shapes)
    print("strip coefficients", coefficients)
    print("shapes with both signs of removable content", mixed)
    hooks()


if __name__ == "__main__":
    check()
