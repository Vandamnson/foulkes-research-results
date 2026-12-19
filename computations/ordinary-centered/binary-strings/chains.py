"""Products of short sl2 strings. Direct rank certificates for the projection."""
from functools import cache
from itertools import combinations_with_replacement
from math import comb, prod, isqrt
assert __debug__
P = 1000003
assert all(P % d for d in range(2,isqrt(P)+1))


def rank(rows):
    basis = {}
    for row in rows:
        row = {i:c % P for i,c in enumerate(row) if c % P}
        while row:
            i = min(row)
            v = row[i]
            if i not in basis:
                inv = pow(v,-1,P)
                basis[i] = {j:w*inv % P for j,w in row.items()}
                break
            for j,w in basis[i].items():
                z = (row.get(j,0)-v*w) % P
                if z:
                    row[j] = z
                else:
                    row.pop(j,None)
    return len(basis)


@cache
def slice_points(caps,k):
    if not caps:
        return ((),) if k == 0 else ()
    return tuple((j,)+tail for j in range(max(0,k-sum(caps[1:])),min(k,caps[0])+1)
                 for tail in slice_points(caps[1:],k-j))


def check(caps,d,k):
    n = sum(caps)
    assert d <= k <= n-d
    # Use the actual divided powers, computed by taking all binomial products.
    low = slice_points(caps,d)
    mid = slice_points(caps,k)
    keep = [y for y in mid if sum(min(i,b-i) for i,b in zip(y,caps)) <= d+5]
    if len(mid) == len(keep):
        return None
    rows = ([prod(comb(i,j) for i,j in zip(y,a)) for a in low] for y in keep)
    assert rank(rows) == len(low), (caps,d,k)
    return len(low), len(mid), len(keep)


def grid():
    tested = 0
    biggest = (0, (), 0, 0)
    removed = 0
    for l in range(2,5):
        for box in combinations_with_replacement(range(1,7), l):
            n = sum(box)
            for d in range(0, min(4,n//2+1)):
                for k in range(d+6,n//2+1):
                    record = check(box,d,k)
                    if record is None:
                        continue
                    tested += 1
                    low,mid,keep = record
                    removed += mid-keep
                    biggest = max(biggest, (low,box,d,k))
    print(f"modulus={P} nontrivial truncations={tested} positions removed={removed}")
    print("Largest tested rank and parameters",biggest)
    for caps,d,k in [((6,6,6,6),5,12), ((6,4,2,2,2,2),3,9), ((2,)*8,2,8), ((6,)*6,2,18), ((6,)*6,4,18)]:
        a,b,c = check(caps,d,k)
        print(f"box={caps} d={d} slice={k} retained={c}/{b} rank={a}/{a}")


if __name__ == "__main__":
    grid()
