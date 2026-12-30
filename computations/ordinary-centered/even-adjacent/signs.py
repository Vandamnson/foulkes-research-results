"""Check the signed differential rule on labeled products of linear powers.

Evaluate the determinant signs by full column permutations. A donated
linear factor at the receiver is recorded by its old label. Distinct
factor assignments are checked separately before summation.
"""
from itertools import combinations, combinations_with_replacement, product
from random import Random
from math import factorial


def sign(p):
    return (-1)**sum(x > y for i, x in enumerate(p) for y in p[i+1:])


def check(L, graph):
    b = len(L)
    d = [sum(x in edge for edge in graph)-1 for x in L]
    if min(d) < 0:
        return 0
    cases = 0
    for r in L:
        old = tuple(x for x in L if x != r)
        for z in product(*[(r,) if r in edge else edge for edge in graph]):
            taken = [x for x in z if x != r]
            if len(taken) != len(set(taken)):
                continue
            B = tuple(x for x in old if x not in taken)
            assert len(B) == d[r]
            left, right = 1, (-1)**(d[r]+1)
            omitted = []
            for edge, color in zip(graph, z):
                cols = tuple(x for x in L if x not in edge)
                used = tuple(color if x == r else x for x in cols)
                # Direct expansion uses the signed differential, then
                # reorders its column arguments after receiver substitution.
                left *= sign(edge+cols)*sign(used)
                rest = tuple(x for x in edge if x != color)
                omitted.extend(rest)
                assert sorted(used) == [x for x in old if x not in rest]
                # Predicted expansion uses one bracket sign and the old sign.
                right *= (-1)**edge.index(color)*sign(rest+tuple(sorted(used)))
            assert left == right
            for x in old:
                nu = omitted.count(x)
                assert nu == d[x]+(x in B)
                # One initial donation plus output determinants on x.
                steps = 1+sum(x not in edge for edge in graph)
                assert steps == b-nu+(x in B)
                direct = b*factorial(b-1)//factorial(b-steps)
                reduced = factorial(b)//factorial(nu)*(nu if x in B else 1)
                assert direct == reduced
            cases += 1
    return cases


if __name__ == "__main__":
    rng = Random(410)
    for b in (4, 6, 8):
        L = tuple(range(b))
        for marks in (0, 1):
            pairs = list(combinations(L, 2))
            if b == 4:
                G = (g+mark for g in combinations_with_replacement(pairs, b-marks)
                     for mark in ([( (x,), ) for x in L] if marks else [()]))
            else:
                G = (tuple(tuple(rng.sample(L, 2)) for _ in range(b-marks))
                     + (((rng.choice(L),),) if marks else ()) for _ in range(300))
            total = sum(check(L, g) for g in G)
            assert total > 0
            print("width", b, "marks", marks, "assignments", total)
