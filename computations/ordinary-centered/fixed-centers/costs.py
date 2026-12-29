"""Finite tensor cost checks, allowing old split factors and centers."""
from collections import Counter
from itertools import combinations, combinations_with_replacement, product


def test(g, splits, block, free, p):
    # Types of directions: t true, s old split, n square-zero block,
    # f polynomial, a outside the ordinary linear span.
    kinds = "t"*g+"s"*splits+"n"*block+"f"*free+"a"*p
    r = len(kinds)-g
    old = list(range(g, g+r))
    new = list(range(g))
    split_list = list(range(g+splits))

    def cost(monomial):
        counts = Counter(monomial)
        assert not set(monomial).intersection(new)
        failures = sum(max(0, counts[x]-1) for x in old if kinds[x] == "s")
        failures += max(0, sum(kinds[x] == "n" for x in monomial)-1)
        failures += sum(kinds[x] == "a" for x in monomial)
        return min(failures, 2)

    def apply(chosen, monomial, contractions, limit):
        """Extract one letter per contraction and project by an adapted quotient."""
        left = list(monomial)
        for i in contractions:
            if i not in left:
                return 0
            left.remove(i)
        missing = sorted(set(new)-set(chosen))
        selected = sorted(set(chosen)-set(new))
        rename = dict(zip(missing, selected))
        remaining = [rename.get(i, i) for i in left if i not in chosen]
        extras = len(left)-len(remaining)
        # A quotient is fixed on the joint kernel; each surviving
        # chosen coordinate may go to a linear combination in U.
        for images in product(old, repeat=extras):
            assert cost(remaining+list(images)) <= limit
        return 1

    base = variation = cubic = 0
    for number in range(g+1):
        for marks in combinations(new, number):
            for degree in range(1, 4):
                for tensor in combinations_with_replacement(old, degree+g-number):
                    c = cost(tensor)
                    if c == 2:
                        continue
                    full = tensor + marks
                    for chosen in combinations(split_list, g):
                        base += apply(chosen, full, chosen, c)
                        if c == 0:
                            for j in range(g):
                                for x in set(full):
                                    changed = chosen[:j]+(x,)+chosen[j+1:]
                                    variation += apply(chosen, full, changed, 1)
            for tensor in combinations_with_replacement(old, 3-number):
                for x in split_list:
                    # Each missing copy in a cubic needs a derivative.
                    assert cost(tensor)+3-(tensor+marks).count(x) >= 2
                    cubic += 1
    return base, variation, cubic


def budget():
    count = 0
    for g in range(1, 20):
        for t in range(20):
            assert g*t+g < g*t+g+1
            for missing in range(1, g+1):
                for e in range(missing+1):
                    for f in range(missing-e+1):
                        # When g=1 and e=1 the true branch is zero;
                        # the other branches spend an additional derivative.
                        charged = max(g-1, 1)*e
                        assert f < -2*e+charged+2*missing
                        count += 1
    return count


if __name__ == "__main__":
    print("g cases base_contractions changed_contractions cubic_inputs")
    for gap in (1, 2, 3):
        checks = [test(gap, s, b, 1, p) for s, b, p in product((0, 1, 2), (0, 2), (0, 1))]
        print(gap, len(checks), *map(sum, zip(*checks)))
    print("receiver budgets", budget())
