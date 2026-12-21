"""Compare the two formulas, the finite interval and independent ordinary counts."""
from rows import evaluate, original, reflected, limits, start
from full import ordinary
from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).resolve().parents[1]/"root-contraction"))
from involution import direct, partial, coeff

assert __debug__


def main():
    profiles = total = oracle = cycle = tested = extras = 0
    for a in range(3, 15):
        for b in range(a+1, a+8):
            for m in range(1, a-1):
                for n in range(1, m+1):
                    B0 = start(a, m, n)
                    left = evaluate(original, a, b, m, n)
                    assert left == evaluate(reflected, a, b, m, n)
                    profiles += 1
                    total += len(left)-2
                    assert min(left) >= 0
                    assert not any(left[:B0]) and left[B0] == 1
                    if m >= 2:
                        K, L = limits(a, b, m, n)
                        assert min(left[B0:B0+K+1]) > 0
                        assert min(left[:B0+L+1]) >= 0
                        tested += len(left[B0:B0+K+1])
                    if a <= 10 and b <= a+4:
                        tail = (2,)*n+(1,)*(m-n)
                        v, w = direct(b, a, tail), direct(a, b, tail)
                        for j in range(2, len(left)):
                            assert left[j] == v[j]-v[j-1]-w[j]+w[j-1]
                        oracle += len(left)-2
                        if a <= 8 and b <= 10:
                            assert v == ordinary(b, a, tail)
                            assert w == ordinary(a, b, tail)
                            cycle += len(left)-2
                    exceptions = [j for j in range(B0, len(left)) if not left[j]]
                    if n >= 2:
                        assert not exceptions
                    if a >= 10:
                        predicted = []
                        if b == a+1 and m == 1:
                            predicted.append(B0+1)
                        if b == a+1 and n == 1 and m == a-2 and a % 4 == 1:
                            predicted.append(len(left)-1)
                            assert 2*predicted[-1] == a*b-m-n
                        assert exceptions == predicted
                        extras += len(predicted)
            coeff.cache_clear()
            partial.cache_clear()
    print("profiles", profiles, "legal pairs of top rows", total)
    print("strict interval tests for m >= 2", tested)
    print("involution checks", oracle, "ordinary cycle checks", cycle)
    print("exceptional equalities in tested range a >= 10", extras)


if __name__ == "__main__":
    main()
