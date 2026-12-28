"""Audit the finite comparisons by truncated numerator and denominator products."""
from centers import limits, run


def main():
    hi = limits()
    rectangles, comparisons, drops, ties = run(hi)
    expected = {(n, p, j): s for s, data in ((-1, drops), (0, ties))
                for (n, p), js in data.items() for j in js}
    total = nonpositive = count = 0
    for n, last in hi.items():
        if last < n:
            continue
        # Coefficients of (1-q)^2 / prod_{r=1}^n (1-q^r).
        base = [1, -2, 1] + [0]*(n*last//2 - 2)
        for r in range(1, n+1):
            for l in range(r, len(base)):
                base[l] += base[l-r]
        for p in range(n, last+1):
            count += 1
            stop = n*p//2
            seq = base[:stop+1]
            for r in range(p+1, p+n+1):
                for l in range(stop, r-1, -1):
                    seq[l] -= seq[l-r]
            for k in range(stop+1):
                j = n*p - 2*k
                if 2*j + 4 > n+p:
                    continue
                total += 1
                if seq[k] >= 0:
                    nonpositive += 1
                # The coefficient of this product is the negative of the difference.
                assert (seq[k] < 0) - (seq[k] > 0) == expected.get((n, p, j), 1)
    assert (count, total, nonpositive) == (rectangles, comparisons, len(expected))
    print("Product verification passed.")
    print(f"{count} rectangles, {total} comparisons, {nonpositive} nonpositive.")


if __name__ == "__main__":
    main()
