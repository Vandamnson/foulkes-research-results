"""Recover selected lists and compute root norms by direct expansion."""
from collections import Counter
from fractions import Fraction
from itertools import combinations, combinations_with_replacement, permutations, product
from math import factorial, prod


def change(x, i, j):
    z = list(x)
    z[i] += 1
    z[j] -= 1
    return tuple(z)


def sign(p):
    return (-1)**sum(a > b for i, a in enumerate(p) for b in p[i+1:])


def monomial_norm(word):
    return prod(factorial(x) for atom in word for x in atom)


def roots():
    count = nontrivial = 0
    alphabet = [(i, j, 2-i-j) for i in range(3) for j in range(3-i)]
    for n in (2, 3, 4):
        for eps in (0, 1):
            choose = combinations if eps else combinations_with_replacement
            for atoms in choose(alphabet, n):
                vector = Counter()
                for perm in permutations(range(n)):
                    vector[tuple(atoms[i] for i in perm)] += sign(perm)**eps
                norm = sum(c*c*monomial_norm(w) for w, c in vector.items())
                assert norm
                occ = Counter(atoms)
                for i, j in permutations(range(3), 2):
                    got = Counter()
                    for w, c in vector.items():
                        for k, x in enumerate(w):
                            if x[j]:
                                got[w[:k]+(change(x, i, j),)+w[k+1:]] += c*x[j]
                    norm2 = sum(c*c*monomial_norm(w) for w, c in got.items())
                    value = 0
                    for atom, mult in occ.items():
                        if not atom[j]:
                            continue
                        r = occ[change(atom, i, j)]
                        value += mult*(1+(-1)**eps*r)*(atom[i]+1)*atom[j]
                    assert Fraction(norm2, norm) == value
                    count += 1
                    nontrivial += value != 0
    print("Compressed diagonal terms from signed orbits", count, nontrivial)


def shift(atom, l, inc):
    v, y, x = atom
    z = list(v)
    z[l] += inc
    return tuple(z), (y[0]+inc,)+y[1:], x


def decoder():
    count = 0
    for s, g in product(range(-3, 4), range(1, 5)):
        u = s+g
        if u < 0:
            continue
        for odd in (0, 1):
            # Columns encode all three portions, including the g ones.
            base = [((u+i, 0), (1,)*g, (i, 0)) for i in range(1, 19)]
            original = base if odd else base + base[2::2]
            if odd:
                # A whole X-coordinate transfer to Y_1.
                v, y, x = base[0]
                moved = (v, (1+x[0],)+y[1:], (0, 0))
                recorded = [(base[0], moved)]
                fillers = [((s+7, 0), (3,)+(0,)*(g-1), (0, 4))]
            else:
                recorded = []
                # Include a collision with an ordinary degree type to
                # check subtraction of copies before inverting the signs.
                fillers = [base[5]]*19
            recorded += [(t, shift(t, 0, -1)) for t in base[2:4]]
            selected = base[5:15]
            outputs = set()
            for low in combinations(selected, len(selected)//2):
                changes = recorded+[(x, shift(x, 0, -1 if x in low else 1))
                                    for x in selected]
                bag = Counter(original)
                for before, after in changes:
                    bag[before] -= 1
                    bag[after] += 1
                bag.update(fillers)
                seq = tuple(sorted(bag.elements()))
                assert seq not in outputs
                outputs.add(seq)
                assert not odd or max(bag.values()) == 1
                assert all(sum(v) == s+sum(y)+sum(x) for v,y,x in seq)
                undo = Counter(seq)
                undo.subtract(fillers)
                undo.subtract(after for before, after in recorded)
                assert min(undo.values()) >= 0
                recovered, found = [], []
                for atom in undo.elements():
                    old = shift(atom, 0, 1-atom[1][0])
                    recovered.append(old)
                    if not atom[1][0]:
                        found.append(old)
                recovered.extend(before for before, after in recorded)
                assert Counter(recovered) == Counter(original)
                assert set(found) == set(low)
                count += 1
    print("Decodings with repetitions, recorded changes and both signs", count)


def auxiliary():
    count = 0
    for p in range(1, 7):
        f = p+1
        y = tuple(range(1, f))+(-f*(f-1)//2,)
        assert sum(y) == 0 and len(set(y)) == f
        # The annihilator of y has basis beginning with the constant row.
        rows = [(1,)*f]+[tuple(y[-1]*int(j==i)-y[i]*int(j==f-1)
                               for j in range(f)) for i in range(1, p)]
        assert all(sum(a*b for a,b in zip(row, y)) == 0 for row in rows)
        assert all(rows[i][0] == 0 and rows[i][i] != 0 for i in range(1,p))
        for perm in permutations(range(f)):
            vol = prod(y[perm[i]]-y[perm[j]] for i,j in combinations(range(f),2))
            assert vol and vol == sign(perm)*prod(a-b for a,b in combinations(y,2))
            count += 1
    print("Auxiliary annihilator and alternating evaluations", count)


if __name__ == "__main__":
    roots()
    decoder()
    auxiliary()
