"""Independent sparse rank checks on the universal moment equations of Section 5."""
from math import comb
from itertools import combinations_with_replacement

p = 1009
assert __debug__ and all(p % i for i in range(2, 32))


def moment_rank(N, b, d):
    # Use translation-invariant coefficients, written with v_b = 0.
    # Translation of all v preserves the system of consecutive moments.
    basis = {}
    count = 0
    for i in range(b):
        for mon in combinations_with_replacement(range(b-1), d):
            count += 1
            col = {(r, tuple(sorted(mon+(i,)*r))): 1
                   for r in range(N-1) if r == 0 or i < b-1}
            while col:
                lead = max(col)
                u = col[lead]
                if lead not in basis:
                    inv = pow(u, -1, p)
                    basis[lead] = {m: c*inv % p for m, c in col.items()}
                    break
                for m, c in basis[lead].items():
                    val = (col.get(m, 0)-u*c) % p
                    if val:
                        col[m] = val
                    else:
                        col.pop(m, None)
    assert count == b*comb(b+d-2, d)
    return count, len(basis)


print("N variables degree columns rank nullity")
for N, b in [(N, b) for N in range(3, 6) for b in range(N, N+3)]+[(6, 6)]:
    threshold = comb(N-1, 2)
    for d in [threshold-1, threshold]:
        count, rank = moment_rank(N, b, d)
        print(N, b, d, count, rank, count-rank)
        assert (rank == count) == (d < threshold)
