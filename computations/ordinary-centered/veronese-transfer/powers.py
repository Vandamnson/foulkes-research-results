"""Injectivity of a repeated insertion. Probe the boundary in both directions."""
from itertools import combinations_with_replacement
from operators import change, compositions, rank


def trial(dim, t, b, z, r):
    blocks = {}
    for x in compositions(r+t*z,dim):
        for slots in combinations_with_replacement(compositions(t,dim),b):
            wt = tuple(map(sum,zip(x,*slots)))
            blocks.setdefault(wt,[]).append((x,slots))
    nullity = 0
    count = 0
    operation = {(t,)*z:1}
    for data in blocks.values():
        count += len(data)
        nullity += len(data)-rank(change(operation,{key:1}) for key in data)
    if r >= b:
        assert nullity == 0,(dim,t,b,z,r)
    assert bool(nullity) == (r < b)
    if r < b:
        focus = (r+t*(z+b)-r-1,r+1)+(0,)*(dim-2)
        source = len(blocks[focus])
        image_basis = set()
        for key in blocks[focus]:
            image_basis.update(change(operation,{key:1}))
        assert source == len(image_basis)+1
    return count,nullity


if __name__ == "__main__":
    for dim,limit,B,Z in [(2,4,3,3),(3,3,2,2),(4,2,2,1)]:
        total = tested = safe = fails = below = 0
        for t in range(1,limit+1):
            for b in range(B+1):
                for z in range(1,Z+1):
                    for r in sorted({0,max(0,b-1),b,b+1}):
                        size,nullity = trial(dim,t,b,z,r)
                        total += size
                        tested += 1
                        safe += int(r>=b)
                        fails += int(nullity>0)
                        below += int(not nullity and r<b)
        print("dimension",dim,"maps",tested,"columns",total,
              "in range",safe,"below and singular",fails,"below and injective",below)
