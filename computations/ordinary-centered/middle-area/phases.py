"""Check the angle differences in (14) on prime and composite modular grids."""
from collections import Counter
from itertools import product
from math import cos, pi
assert __debug__


def mean_loss(q, vals):
    return sum(1-cos(2*pi*v/q) for v in vals)/len(vals)


def main():
    counts=Counter()
    for q in (2,3,4,5,6,8,9):
        for i0 in (0,1,2,9):
            for angles in product(range(q), repeat=5):
                x,b,c,z,y=angles
                if not any(angles):
                    continue
                base=[(j*x+(u+1)*b+v*c+z+i0*y)%q for j in (3,4,5)
                      for u,v in ((0,0),(1,0),(0,1))]
                families=[[(h+d)%q for h in base] for d in (0,b,c,y)]
                assert any(any(row) for row in families)
                counts["nonzero phase vectors"]+=1
                if not any(any(row) for row in families[:3]):
                    counts["invisible without next y level"]+=1
                if not any(any(row[:3]) for row in families):
                    counts["invisible without scalar shift"]+=1
                if q<=6:
                    avg=mean_loss(q,base)
                    for d,row in zip((b,c,y),families[1:]):
                        assert (1-cos(2*pi*d/q))<=2*(avg+mean_loss(q,row))+1e-10
                        counts["numerical chord comparisons"]+=1
    for k,v in counts.items():
        print(k,v)
        assert v>0


if __name__=="__main__":
    main()
