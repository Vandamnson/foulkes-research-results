"""Full ranks of projected extraction on small polynomial spaces."""
from collections import defaultdict
from itertools import combinations_with_replacement
from math import comb
from pathlib import Path
import sys

root = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(root/"tangent-transfer"))
sys.path.insert(0, str(root/"gradient-lift"))
from square import extract
from staircase import powers, weight, rank
from three import rank as rational_rank

assert __debug__


def projected(m):
    return {k: x for k,x in extract({m: 1}).items() if any(k[0][2:])}


def full(a,b,h):
    slots = powers(h,b)
    blocks = defaultdict(list)
    count = 0
    for m in combinations_with_replacement(slots,a):
        wt = weight(m)
        count += 1
        if not any(wt[2:]):
            assert not projected(m)
        else:
            blocks[wt].append(m)
    assert count == comb(comb(b+h-1,h-1)+a-1,a)
    for s in blocks.values():
        assert rank(projected(m) for m in s) == len(s)
    r = sum(map(len,blocks.values()))
    assert r + comb(b+a,a) == count
    print((a,b,h),"input",count,"binary",count-r,"rank",r,
          "positive weights", len(blocks), "largest",max(map(len,blocks.values())))


def boundary(b):
    a = b+1
    blocks = defaultdict(list)
    for m in combinations_with_replacement(powers(3,b),a):
        wt = weight(m)
        if wt[2] == 2:
            blocks[wt].append(m)
    # Actual characteristic-zero kernel on the entire transverse weight two.
    ambient = sum(map(len, blocks.values()))
    k = sum(len(s)-rational_rank(projected(m) for m in s) for s in blocks.values())
    assert k > 0
    print("outside",(a,b,3),"weight two input",ambient,"rational kernel",k)


if __name__ == "__main__":
    for h in (3,4):
        for a in range(2, 5 if h==3 else 4):
            for b in (a,a+1):
                full(a,b,h)
    for b in range(2,5):
        boundary(b)
