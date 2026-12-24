"""Power comparisons. The older margin and old rank exponent are not used."""
from fractions import Fraction as Q
from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).resolve().parents[1]/"durfee-interval"))
import powers
assert __debug__


def verify():
    # Recheck the unchanged quantitative inequalities of the regular comparison.
    # The last lines printed by ledger describe earlier sufficient hypotheses.
    print("previous ledger, including previous rank for reference")
    powers.ledger()
    C = 10**13
    for sigma in (Q(1, 10), Q(1, 30*C)):
        delta = sigma/10**4
        u = sigma/C
        assert delta == 10**9*u
        assert Q(4, 5)+u < 1 and Q(81, 100)+u < 1
        assert (1-delta)+2*u < 1
        assert 3*u < 1-delta
        assert delta/2 > 2*u
        assert 1-delta > 2*u
        assert u*10**5 < delta/4
        assert 1-delta/8+160*u < 1
        assert 6*delta > 7*u
        assert 1-Q(9)*delta-100*u > 14*delta
        assert Q(1, 5)-delta-110*u > 14*delta
        assert 150*u+150*u < delta/4
        assert Q(1, 5) > delta+u
        print("full rank and width exponent", u)
    for name, margin in {
        "large fugacity tail against log a": 65-61-1,
        "price gap against epsilon": 4-2,
        "scalar negative space": 8-2-4,
        "reserve compared with all errors": 60-4-4-2,
        "old endpoint from width": 61-60,
        "relative count error": Q(60-2, 2)-4,
        "unprimed partition saving": Q(60-4-2, 2)-25,
        "absorb polynomial losses": 25-4-1,
    }.items():
        assert margin > 0
        print(name, margin)


if __name__ == "__main__":
    verify()
