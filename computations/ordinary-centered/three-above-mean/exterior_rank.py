"""Check the two maps of Fermion.md (2) directly in monomial bases."""
from itertools import combinations, combinations_with_replacement
from math import comb, isqrt

P = 1000003
assert __debug__ and all(P % j for j in range(2, isqrt(P)+1))


def rank_test(r, k, j):
    # y is the exponent of the second variable on degree r-1 monomials.
    # Use the ordered exterior basis indexed by y*k + alpha.
    basis = range(r*k)
    target = 2*k*comb(r*k, j)
    pivots = {}

    def add_column(terms):
        col = {}
        for key, value in terms:
            col[key] = (col.get(key, 0)+value) % P
        while col:
            pivot = min(col)
            value = col[pivot]
            if not value:
                del col[pivot]
            elif pivot not in pivots:
                inverse = pow(value, -1, P)
                pivots[pivot] = {a: b*inverse % P for a,b in col.items() if b}
                return
            else:
                for a,b in pivots[pivot].items():
                    col[a] = (col.get(a, 0)-value*b) % P

    for word in combinations(basis, j+1):
        for dual in range(r+1):
            terms = []
            for t, symbol in enumerate(word):
                y, alpha = divmod(symbol, k)
                i = dual-y
                if i in (0,1):
                    terms.append(((i, alpha, word[:t]+word[t+1:]), (-1)**t))
            add_column(terms)
    first = len(pivots)
    if j:
        for word in combinations(basis, j-1):
            for a,b in combinations_with_replacement(range(k), 2):
                for z in range(r-1):
                    terms = []
                    for alpha,beta in [(a,b), (b,a)]:
                        for i in (0,1):
                            symbol = (z+i)*k + beta
                            if symbol not in word:
                                t = sum(f < symbol for f in word)
                                out = word[:t]+(symbol,)+word[t:]
                                terms.append(((i, alpha, out), (-1)**t))
                    add_column(terms)
    assert len(pivots) == target, (r, k, j, len(pivots), target)
    return first, target


if __name__ == "__main__":
    total = count = defects = 0
    for r,k in [(2,1),(2,2),(2,3),(2,4),(3,2),(3,3),(4,2),(5,2),(7,1)]:
        rows = [rank_test(r,k,j) for j in range(r*k+1)]
        total += sum(size for first,size in rows)
        count += len(rows)
        defects += sum(first < size for first,size in rows)
        print("r", r, "k", k, "first and combined ranks", rows)
    print(count, "tests with", total, "target dimensions")
    print(defects, "tests require a contribution from the second summand")
