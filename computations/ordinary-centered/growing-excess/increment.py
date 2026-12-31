"""Check the target increment by ordinary plethysm and exact kernel ranks."""
from pathlib import Path
import sys
from collections import Counter
from itertools import combinations_with_replacement

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "all-fixed-excess"))
from kernels import dimension, inversions
from itertools import permutations
from functools import cache


def removals(weight, degree, step):
    if not weight:
        if not degree:
            yield ()
        return
    w, rest = weight[0], weight[1:]
    for z in range(min(w//step,degree)+1):
        for t in removals(rest,degree-z,step):
            yield (w-step*z,)+t


@cache
def coefficient(a,b,weight):
    # The cycle containing a distinguished position has uniform
    # length 1,...,b. Each unbroken cycle repeats one site monomial.
    if b<=1 or len(weight)<=1:
        return 1
    total = 0
    for d in range(1,b+1):
        for tail in removals(weight,a,d):
            tail = tuple(sorted((x for x in tail if x),reverse=True))
            total += coefficient(a,b-d,tail)
    assert total%b==0
    return total//b


def ordinary(a,b,label):
    assert sum(label)==a*b
    label = tuple(v for v in label if v)
    total = 0
    for p in permutations(range(len(label))):
        w = tuple(t+p[i]-i for i,t in enumerate(label))
        if min(w)>=0:
            t = tuple(sorted((x for x in w if x),reverse=True))
            total += (-1)**inversions(p)*coefficient(a,b,t)
    assert total>=0
    return total


def cases(a,b):
    # Vary the number of parts strictly below lambda_2.
    for q in range(b,a*b//2+1):
        for height in range(a-1):
            if height+b-a>3:
                continue
            for seq in combinations_with_replacement(range(1,q+1),height):
                lam = (q,)*(a-1-height)+tuple(q-v for v in seq)
                first = a*b-sum(lam)
                if first>=q:
                    theta = (q,)*(b-a)+tuple(reversed(seq))
                    yield (first,)+lam, theta


def test(a,b):
    stats = Counter()
    for lam,theta in cases(a,b):
        q = lam[1]
        s = q-a
        N = lam[0]-q
        if a>=4 and sum(theta)>14:
            continue
        if a*b>25 and sum(theta)>11:
            continue
        target = ordinary(a,b,lam)
        previous = ordinary(a,b-1,(lam[0]-a,)+lam[1:]) if N>=a else 0
        cap = dimension(((b,s,q-1,q%2),),theta)
        assert cap == target-previous, (a,b,lam,theta,cap,target,previous)
        stats['all'] += 1
        stats['previous+'] += int(previous>0)
        stats['gain+'] += int(cap>0)
        stats['both+'] += int(previous>0 and cap>0)
        stats['odd'] += int(q%2)
    if stats:
        print(a,b,dict(sorted(stats.items())),flush=True)
    return stats


if __name__=='__main__':
    total = Counter()
    for n in range(2,6):
        for m in range(n+1,n+4):
            total.update(test(n,m))
    print("combined",dict(sorted(total.items())))
    assert min(total.values())>0
