"""Move centers, allowing replacement labels in other original petals."""
from collections import Counter
from itertools import product
from random import Random


def check(petals,choice,P,T):
    r = len(petals[0])+1
    q = len(choice)
    assert q>(r+1)*P*T and len(petals)>=q+T+1
    by_label = {}
    for i,y in enumerate(choice):
        assert y!=0 and y not in petals[i]
        by_label.setdefault(y,[]).append(i)
    if len(by_label)>(r+1)*P:
        kept = [petals[idx[0]]|{y} for y,idx in by_label.items()]
        assert max(Counter(x for e in kept for x in e).values())<=2
        matched = []
        while kept:
            first = kept[0]
            matched.append(first)
            size = len(kept)
            kept = [e for e in kept if e.isdisjoint(first)]
            assert size-len(kept)<=r+1
        assert len(matched)>P
        return 'match'
    y,idx = max(by_label.items(),key=lambda p:len(p[1]))
    assert len(idx)>=T
    remaining = [e for e in petals[q:] if y not in e]
    assert len(remaining)>=T
    A = [petals[j] for j in idx[:T]]+remaining[:T]
    assert all(0 not in e and y not in e for e in A)
    assert len(set().union(*A))==2*T*(r-1)
    return 'pair'


def setup(r,P,T):
    q = (r+1)*P*T+1
    petals = [set(range(1+i*(r-1),1+(i+1)*(r-1))) for i in range(q+T+1)]
    last = 1+len(petals)*(r-1)
    return q,petals,last


def main():
    for r in (1,2,3):
        q,p,last = setup(r,1,1)
        bound = min(last+q,12)
        choices = [[j for j in range(1,bound+1) if j not in p[i]] for i in range(q)]
        counts = Counter(check(p,choice,1,1) for choice in product(*choices))
        assert min(counts['match'],counts['pair'])>0
        print('exhaustive rank',r,'labels 1 to',bound,sorted(counts.items()))
    rng = Random(863)
    counts = Counter()
    for r,P,T in product(range(1,10),range(1,6),range(2,8)):
        q,p,last = setup(r,P,T)
        for lim in (1,(r+1)*P + 1,last+q):
            if lim==last+q:
                choice = []
                for i in range(q):
                    y = rng.randint(1,lim)
                    while y in p[i]:
                        y = rng.randint(1,lim)
                    choice.append(y)
            else:
                choice = [last+rng.randrange(lim) for i in range(q)]
            counts[check(p,choice,P,T)] += 1
    print('larger samples',sorted(counts.items()))


main()
