"""Check the joint recurrence when the block array excludes all fixed points."""
from collections import Counter
from functools import cache
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/"fixed-sites"))
import recurrence
assert __debug__


if __name__=="__main__":
    original=recurrence.blocks

    @cache
    def filtered(p,q):
        return {k:v for k,v in original(p,q).items() if 1 not in k[0]+k[1]}

    recurrence.blocks=filtered
    tally=Counter()
    for m in range(1,7):
        for h in range(1,min(4,7-m)+1):
            recurrence.test(m,h,tally)
    for k in ("recurrences","permutation entries","attachments","mixed",
              "repeated lengths","collisions","collisions creating fixed points"):
        print(k,tally[k])
        assert tally[k]>0
    assert tally["mixed singleton"]==0
