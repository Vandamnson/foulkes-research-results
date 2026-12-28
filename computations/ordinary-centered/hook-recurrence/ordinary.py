"""Compare the proposed characters with full symmetric powers."""
import sys
from collections import Counter
from neighbor import corner, genuine, plus, step, times, U
sys.path.insert(0, "../polarized-quotient")
sys.path.insert(0, "../root-contraction")
from mixed import coefficient
from involution import direct, partial, coeff


def main():
    counts = Counter()
    for a in range(3, 12):
        for b in range(a+1, a+9):
            for k in range(1, a-1):
                nu = (2,)+(1,)*(k-1)
                actual = plus(direct(b, a, nu), direct(a, b, nu), -1)
                pred = times(U(k), corner(a, b, k+1))
                if (b-a) % 2:
                    v, w = step(a, b, k+1)
                    assert genuine(v) and genuine(w)
                    assert pred == plus(v, w)
                    assert len(w) == len(pred)-2*(b-a-1)
                    counts["odd gap formulas"] += 1
                assert actual == pred and genuine(pred), (a, b, k)
                assert len(pred) == a*b-2*a-k*k and pred[0] == 1
                counts["characters"] += 1
                counts["full height"] += (k == a-2)
                counts["characters with even weights"] += len(pred) % 2
                counts["legal top pairs"] += (a*b-k-1)//2-1
                if a <= 7 and b <= 10 and k <= 4:
                    for q in range(2, (a*b-k-1)//2+1):
                        v = coefficient(b, a, (q,)+nu)-coefficient(a, b, (q,)+nu)
                        i = q-a-k*(k-1)//2
                        assert v == (pred[i]-(pred[i-1] if i else 0) if i >= 0 else 0)
                        counts["full Weyl comparisons"] += 1
            partial.cache_clear()
            coeff.cache_clear()
    for key, n in sorted(counts.items()):
        print(key, n)
    a, b, k = 4, 7, 2
    v, w = step(a, b, k+1)
    print("example a=4, b=7, k=2, dimensions of the two terms", sum(v), sum(w))
    u = plus(v, w)
    print("multiplicities from the first nonzero row to the middle",
          [u[i]-(u[i-1] if i else 0) for i in range((len(u)+1)//2)])


if __name__ == "__main__":
    main()
