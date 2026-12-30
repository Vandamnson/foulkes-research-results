"""Finite sign tests for the coproduct and the two insertion formulas."""
from itertools import product, permutations, combinations, combinations_with_replacement
from math import comb, prod
from collections import defaultdict

assert __debug__


def ordered_symbol(word, q):
    """Return product in sorted order and its Koszul sign."""
    exterior = [x for x in word if (q+x.bit_count()) % 2]
    if len(set(exterior)) != len(exterior):
        return (), 0
    inversions = sum(x > y for i, x in enumerate(exterior)
                     for y in exterior[i+1:])
    return tuple(sorted(word)), (-1)**inversions


def parity(word, q):
    return sum(q+x.bit_count() for x in word) % 2


def differential(word, q, letter):
    before = 0
    for i, mask in enumerate(word):
        if (mask >> letter) & 1:
            new = word[:i] + (mask ^ (1 << letter),) + word[i+1:]
            ordered, sign = ordered_symbol(new, q)
            exponent = before + (mask & ((1 << letter)-1)).bit_count()
            if sign:
                yield ordered, sign * (-1)**exponent
        before += (q+mask.bit_count()) % 2


def split(word, q, p):
    for indices in combinations(range(len(word)), p):
        left = tuple(word[i] for i in indices)
        right = tuple(v for i, v in enumerate(word) if i not in indices)
        assert left+right or not word
        _, sign = ordered_symbol(left+right, q)
        assert sign
        yield left, right, sign


def coproduct_test():
    split_tests = projection_tests = 0
    for q in (3, 4):
        for H in (1, 2):
            symbols = [i for i in range(1 << q) if i.bit_count() <= H]
            for n in range(2, 5):
                for word in combinations_with_replacement(symbols, n):
                    if not ordered_symbol(word, q)[1]:
                        continue
                    m = sum(i.bit_count() == H for i in word)
                    for p in range(1, n):
                        terms = list(split(word, q, p))
                        if m >= p:
                            count = 0
                            for left, right, s in terms:
                                if all(i.bit_count() == H for i in left):
                                    new, t = ordered_symbol(left + right, q)
                                    assert new == word
                                    count += s*t
                            assert count == comb(m, p)
                            projection_tests += 1
                        for x in range(q):
                            difference = defaultdict(int)
                            for u, c in differential(word, q, x):
                                for left, right, s in split(u, q, p):
                                    difference[left, right] += c*s
                            for left, right, s in terms:
                                for u, c in differential(left, q, x):
                                    difference[u, right] -= c*s
                                for v, c in differential(right, q, x):
                                    difference[left, v] -= c*s*(-1)**parity(left, q)
                            assert not any(difference.values())
                            split_tests += 1
    return split_tests, projection_tests


def inversion_sign(seq):
    return (-1)**sum(x > y for i, x in enumerate(seq) for y in seq[i+1:])


def dense_polarization():
    tests = 0
    for q in range(4, 10):
        for p in range(2, min(q-1, 5)+1):
            powers = [(i+1)*q//p-i*q//p for i in range(p)]
            # Distinct assignments of the p exponents in averaged differences.
            for exponents in set(permutations(powers)):
                choices = tuple(site for site, exponent in enumerate(exponents, 1)
                                for _ in range(exponent))
                balanced = defaultdict(int)
                for slots in permutations(range(q), p):
                    selected = tuple(choices[i] for i in slots)
                    if len(set(selected)) < p:
                        continue
                    balanced[selected] += (-1)**p
                assert len(balanced) == prod(range(1, p+1))
                for selected, c in balanced.items():
                    assert c == (-1)**p*prod(exponents)
                    # At fixed omitted letters, relative wedge signs give
                    # the alternating coproduct in those letters.
                    for omitted in combinations(range(q-1), p):
                        sites = [0]*q
                        reference = [0]*q
                        for i, x in enumerate(omitted):
                            sites[x] = selected[i]
                            reference[x] = i+1
                        assert inversion_sign(sites) == (
                            inversion_sign(selected)*inversion_sign(reference))
                        tests += 1
    return tests


def two_core():
    # Use independently polarized bivectors in the three-dimensional
    # subspace, group by two distinguished sites, and verify the surviving
    # tag formula and all adjacent raising equations on the full tensor.
    readings = derivatives = 0
    for q in range(4, 7):
        for d0, ds in ((1, 2), (1, 3), (2, 1)):
            if d0+ds >= q:
                continue
            for n in (2, 3, 4):
                width = n+2
                for outlier in range(n):
                    coeff = tuple(n-1 if i == outlier else -1 for i in range(n))
                    tensor = defaultdict(int)
                    for A in combinations(range(q), d0):
                        for B in combinations(sorted(set(range(q))-set(A)), ds):
                            omitted = sorted(A+B)
                            for subs in product(range(n), repeat=d0+ds):
                                sites = []
                                for x in range(q):
                                    if x in A:
                                        pair = (1, 2+subs[omitted.index(x)])
                                    elif x in B:
                                        pair = (0, 2+subs[omitted.index(x)])
                                    else:
                                        pair = (0, 1)
                                    sites += [width*x+i for i in pair]
                                value = prod(coeff[i] for i in subs)
                                mask = sum(1 << y for y in sites)
                                assert mask.bit_count() == 2*q
                                tensor[mask] += value
                                # Move both core volumes first in slot order,
                                # and retain the other letters in their original order.
                                category = [min(y % width, 2) for y in sites]
                                if not any(subs):
                                    fixed = inversion_sign(category)
                                assert inversion_sign(category) == fixed
                                if q-1 not in omitted:
                                    assert [y//width for y in sites if y%width > 1] == omitted
                                    readings += 1
                    for x in range(1, q):
                        raised = defaultdict(int)
                        for mask, value in tensor.items():
                            for slot in range(width):
                                y = width*x + slot
                                z = y-width
                                if ((mask >> y) & 1) and not ((mask >> z) & 1):
                                    inside = mask & ((1 << y) - (1 << (z+1)))
                                    raised[mask ^ (1 << y) ^ (1 << z)] += (
                                        value*(-1)**inside.bit_count())
                        assert not any(raised.values())
                        derivatives += 1
    return readings, derivatives

if __name__ == "__main__":
    print("coproduct contractions and ordinary projections", *coproduct_test())
    print("singleton prefix signs", dense_polarization())
    print("two-site readings and raising equations", *two_core())
