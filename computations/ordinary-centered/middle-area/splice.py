"""Verify the one-color recurrence with no singleton blocks in the array."""
from collections import Counter
from functools import cache
from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).resolve().parents[1]/'fixed-sites'))
import recurrence
assert __debug__


if __name__=="__main__":
    original=recurrence.blocks

    @cache
    def no_singletons(p,q):
        assert q==0
        return {k:v for k,v in original(p,q).items() if 1 not in k[0]}

    recurrence.blocks=no_singletons
    counts=Counter()
    for r in range(1,7):
        recurrence.test(r,0,counts)
    for k in ("recurrences","permutation entries","attachments","repeated lengths",
              "collisions","collisions creating fixed points"):
        assert counts[k]>0
        print(k,counts[k])
