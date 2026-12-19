"""Check the degree transfer using Schur multiplicities and explicit moves."""
from functools import cache
from pathlib import Path
import sys
from itertools import accumulate

sys.path.insert(0,str(Path(__file__).resolve().parents[1]/"sum-bound"))
from characters import decompose, interlace, orbits, partitions


def moves(start, end):
    goal = sorted(end,reverse=True)
    now = sorted(start,reverse=True)+[0]*(len(end)-len(start))
    assert len(now) == len(goal) and sum(now) == sum(goal)
    steps = 0
    while now != goal:
        assert all(x >= y for x,y in zip(accumulate(now),accumulate(goal)))
        i = next(i for i,x in enumerate(now) if x > goal[i])
        j = next(j for j,y in enumerate(now) if j > i and y < goal[j])
        assert now[i] >= now[j]+2
        now[i] -= 1
        now[j] += 1
        now.sort(reverse=True)
        steps += 1
    return steps


@cache
def from_rows(shape, rows):
    if not rows:
        return int(not shape)
    if len(rows) < len(shape) or rows[0] > shape[0]:
        return 0
    if len(rows) == 1:
        return int(rows == shape)
    if len(rows) == 2:
        return int(len(shape) <= 2 and shape[0] >= max(rows))
    d = sum(rows[1:])
    return sum(from_rows(y, rows[1:]) for y in interlace(shape)
               if sum(y) == d)


def toy():
    source = (70,26,2,2,2,2)
    dest = (54,12,11,10,9,8)
    steps = moves(source,dest)
    print("Illustration in Section 6, degree",sum(source),"unit moves",steps)
    print("shape, input with four symmetric twos, ordered input, output")
    four = decompose(list(partitions(8,3)),lambda w: orbits(w,2,2)[4])
    for shape in [(70,26,8),(73,26,5),(74,27,3),(78,22,4),(80,24),(85,17,2)]:
        # Strip the two large rows before recovering the symmetric factor.
        inp = sum(four[y] for z in interlace(shape) if sum(z) == 34
                  for y in interlace(z) if sum(y) == 8)
        raw = from_rows(shape,source)
        out = from_rows(shape,dest)
        assert 0 < inp <= raw <= out
        print(shape,inp,raw,out)


def small():
    pairs = comparisons = 0
    for d in range(3,16):
        lists = list(partitions(d,5))
        for u in lists:
            for v in lists:
                if len(v) < len(u):
                    continue
                if not all(x >= y for x,y in zip(accumulate(u),accumulate(v))):
                    continue
                moves(u,v)
                pairs += 1
                for shape in lists:
                    assert from_rows(shape,u) <= from_rows(shape,v)
                    comparisons += 1
    print("dominated pairs",pairs,"Schur comparisons",comparisons)


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run with assertions enabled")
    toy()
    small()
