"""Exact branching identities. Run with Python 3.10+ and assertions on."""
from fractions import Fraction as Q
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / 'balanced-flags'))
from check import pts, dim, info, branch

assert __debug__


def check():
    rows = edges = conditioned = unequal = high = low = 0
    example = {}
    for j in range(3, 10):
        for d in range(0, min(8, 25 // j) + 1):
            for x in pts(j*d, j*d, j):
                rows += 1
                D = dim(x)
                v = info(x)[3]
                mass = first = mad = central = variance_mass = 0
                for y in branch(x):
                    edges += 1
                    weight = dim(y)
                    t = (j-1)*d - sum(y)
                    mass += weight
                    first += t * weight
                    mad += abs(t) * weight
                    if not t:
                        conditioned += 1
                        central += weight
                        variance_mass += info(y)[3] * weight
                assert mass == D and first == 0 and central > 0
                assert j*(j-2)*variance_mass == (j*j-1)*v*central - j*mad
                delta = Q(variance_mass, central) - v
                high += delta > 0
                low += delta < 0
                unequal += delta != 0
                if delta:
                    example.setdefault(delta > 0, (x, v, delta+v))
    print('Conditional identity verified on', rows, 'rows,', edges, 'edges,',
          conditioned, 'central edges')
    print('Mean conditional variance higher on', high, 'lower on', low,
          'unchanged on', rows-unequal)
    for x, before, after in example.values():
        print(x, 'from', before, 'to', after)


if __name__ == '__main__':
    check()

