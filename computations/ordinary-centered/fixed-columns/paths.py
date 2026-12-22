"""Finite checks for the removal bound (36) and the minimization of (41)."""
from fractions import Fraction
from functools import cache
from math import comb, factorial, prod
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1]/"sum-bound"))
from characters import partitions
assert __debug__


def down(tau):
    for i, z in enumerate(tau):
        if i+1 == len(tau) or z > tau[i+1]:
            yield tau[:i]+((z-1,) if z > 1 else ())+tau[i+1:]


@cache
def std(tau):
    return sum(map(std, down(tau))) if tau else 1


def removal(q, F, limit):
    @cache
    def qint(i):
        return 1-q**i

    @cache
    def scalar(tau):
        cells = [(i, j) for i, x in enumerate(tau) for j in range(x)]
        hooks = [tau[i]-j+sum(t > j for t in tau[i+1:]) for i, j in cells]
        assert prod(hooks)*std(tau) == factorial(len(cells))
        return (q**sum(i for i, _ in cells)*prod(qint(F+j-i) for i, j in cells)
                /prod(qint(k) for k in hooks))

    nodes = edges = paths = 0
    for h in range(1, limit+1):
        for tau in partitions(h, h):
            factor = q**(1-h)*(1-q)/qint(F-h+1)*h
            total = 0
            for sigma in down(tau):
                ratio = scalar(sigma)/scalar(tau)
                assert ratio <= factor*std(sigma)/std(tau)
                edges += 1
                total += ratio
            assert total <= factor
            nodes += 1
            paths += std(tau)
    print("q", q, "length", F, "nodes", nodes, "edges", edges, "paths to empty", paths)


def energy():
    # DP on all reductions of w from the initial d. A cost increment is
    # (increase in k, decrease in w). A singleton crossing gives (1,1).
    # A group of degree i>=3 gives (i-1,i). The u pairs are added last.
    tests = ties = 0
    for d in range(3, 66, 2):
        frontier = [{0}]
        for loss in range(1, d+1):
            values = {v+1 for v in frontier[loss-1]}
            for i in range(3, loss+1):
                values.update(v+i-1 for v in frontier[loss-i])
            frontier.append(values)
        # Overshooting d is allowed, so also include the final crossing
        # from each strictly smaller loss, stopping when the residual is 0.
        for loss in range(d):
            for i in range(3, d+1):
                if loss+i > d:
                    frontier[d].update(v+i-1 for v in frontier[loss])
        for R in range(max(3, (d-1)//2), 2*d+5):
            target = [comb(R+u, 2)+comb(u, 2)+comb(d-2*u, 2) for u in range(d//2+1)]
            best = min(target)
            good = [u for u, cost in enumerate(target) if cost == best]
            assert len(good) in (1, 2)
            ties += len(good) == 2
            for u in range(d//2+2):
                for loss, add in enumerate(frontier):
                    # For fixed loss, all larger k cost strictly more.
                    cost = (comb(R+u+min(add), 2)+comb(u, 2)
                            +comb(max(0, d-2*u-loss), 2))
                    assert cost >= best
                    assert (cost == best) == (loss == 0 and u in good)
            tests += 1
    print("odd widths 3 through 65, instances", tests, "ties", ties)


if __name__ == "__main__":
    removal(Fraction(15, 16), 48, 12)
    removal(Fraction(63, 64), 103, 14)
    energy()
