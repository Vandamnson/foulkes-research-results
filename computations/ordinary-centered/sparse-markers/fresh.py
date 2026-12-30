"""Coproduct counts and literal tag readings at a maximum spectator choice."""
from collections import Counter
from itertools import combinations, permutations
from math import comb
from random import Random

assert __debug__


def split_counts():
    tests = 0
    # t deficient markers, d-t other nonfull ones, and j-d full ones.
    for j in range(5,15):
        for n in range(4,j):
            p = j-n
            if not p%2:
                continue
            for t in range(n+1):
                for d in range(t,j+1):
                    count = 0
                    for selected in combinations(range(j),n):
                        if set(range(t)) <= set(selected):
                            if sum(i < d for i in selected) == min(d,n):
                                count += 1
                    assert count == comb(d-t,min(d,n)-t)*comb(j-d,n-min(d,n))
                    assert count > 0
                    tests += 1
    return tests


def sign(word):
    return (-1)**sum(x > y for i,x in enumerate(word) for y in word[i+1:])


def sample(rng, partial):
    # Use odd a so that repeated full markers commute and the new small
    # variables alternate. In the even case the repeated full marker
    # assignments are absent.
    H = rng.randint(1,4)
    B = rng.randint(2*H,16)
    a = 2*B+23
    p = rng.choice((1,3,5))
    A = set(range(H))
    n = max(4,(B+1)//2)
    if partial and n>B:
        return (0,0,0)
    j = n+p
    # Nonfull spectators each omit one A letter. In the other branch
    # the spectators exhaust the nonfull markers.
    reserved = n if partial else rng.randint(0,min(B,n-1))
    left = B-reserved
    missed = [0]*(a-n)
    indices = list(range(0 if partial else p, a-n))
    for _ in range(left):
        choices = [i for i in indices if missed[i]<H]
        missed[rng.choice(choices)] += 1
    vletters = list(range(H,H+a))
    marks, small = [], []
    for i,h in enumerate(missed):
        size = h+int(i>=p)
        if i >= p and h == 0:
            options = [tuple(sorted(A))+(x,) for x in vletters]
            small.append(rng.choice([x for x in options if x not in small]))
            continue
        for _ in range(1000):
            slot = tuple(sorted(set(rng.sample(sorted(A),H-h)) |
                                set(rng.sample(vletters,size))))
            if i < p:
                marks.append(slot)
                break
            if slot not in small:
                small.append(slot)
                break
        else:
            raise AssertionError("ran out of small symbols")
    if partial:
        considered = small
        assert sum(len(set(s)-A) for s in marks+small) <= a-p
    else:
        assert all(set(s) == A for s in marks)
        considered = [s for s in small if A <= set(s)]
    free = set(vletters)-set().union(*marks,*considered)
    assert len(free)>=p
    tags = sorted(rng.sample(sorted(free),p))
    outputs = Counter()
    for assignment in permutations(tags):
        reading = [tuple(sorted(slot+(x,))) for slot,x in zip(marks,assignment)]+small
        assert len(set(reading)) == len(reading)
        value = sign(assignment)*sign(reading)
        value *= (-1)**sum(y<x for slot,x in zip(marks,assignment) for y in slot)
        outputs[tuple(sorted(reading))] += value
    assert all(outputs.values())
    for word in outputs:
        recovered,old = [],[]
        for v in word:
            if not partial and not A <= set(v):
                old.append(v)
                continue
            hit = set(tags) & set(v)
            if hit:
                assert len(hit)==1
                recovered.append(tuple(x for x in v if x not in hit))
            else:
                old.append(v)
        assert sorted(recovered)==sorted(marks)
        assert sorted(old)==sorted(small)
    return (1,len(outputs),sum(abs(v) for v in outputs.values()))


if __name__ == "__main__":
    print("spectator patterns", split_counts())
    rng = Random(23178)
    for partial in (True,False):
        data = [sample(rng,partial) for _ in range(600)]
        print("nonfull spectators" if partial else "full first markers",
              "trials, outputs, assignments",*map(sum,zip(*data)))
