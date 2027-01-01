"""Exhaustive low-degree permutation test for the ordinary interval separation.

The first m labels stand for the receivers. For the target profiles, check
all alternate receiver placements, including errors from rational transfers.
"""
from itertools import combinations, combinations_with_replacement, product


def check(size,m,q,v,top):
    count=pos=neg=unguarded=0
    for receivers in product(range(v+1),repeat=m):
        for rest in combinations_with_replacement(range(top+1),size-m):
            original = receivers+rest
            target = tuple(t+q for t in receivers)+rest
            fixed = {i for i,t in enumerate(original) if q<=t<=q+v}
            for alt in combinations(sorted(set(range(size))-fixed),m):
                count += 1
                before = [t-q*(i in alt) for i,t in enumerate(target)]
                if min(before)>=0 and alt!=tuple(range(m)):
                    pos += 1
                    assert sum(before)==sum(original)
                    assert sum(t*t for t in before)<sum(t*t for t in original)
                # Each transferred negative raises the required input receiver
                # degree on a nonempty subset. Test the minimum such correction.
                if min(before)>=0:
                    before[alt[0]] += 1
                else:
                    before = [max(t,0) for t in before]
                assert sum(before)>sum(original)
                neg += 1
                unguarded += sum(t*t for t in before)>=sum(t*t for t in original)
    assert pos and neg and unguarded
    print((size,m,q,v,top),'placements',count,'squares lower',pos,
          'aggregate higher',neg,'need aggregate order',unguarded)


if __name__=='__main__':
    for data in ((5,1,3,1,6),(6,2,5,1,8),(7,3,5,2,9)):
        check(*data)
