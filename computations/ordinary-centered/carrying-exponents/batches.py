"""Check Orbits sections 3-4 with no occupied exponent below T."""
from collections import Counter
from fractions import Fraction
from math import isqrt
from random import Random


def ceil(x):
    return -(-x.numerator//x.denominator)


def trial(T, k, seed):
    # The mark can hold most of the scalar degree.
    rng = Random(seed)
    E = 100000*T
    a = E*100
    q = a-1-E
    K = a*k
    D = K+1-E//2
    d = (3*k+1)//2+20*T
    t = d-2*T
    h = d+2*T
    old = Counter(range(T,T+h))
    old[T] += a-2-h
    marked = D-sum(i*z for i,z in old.items())
    assert marked >= 0 and min(old) >= T
    split = T//4
    work = old.copy()
    work[T] -= split
    work.update(range(split))
    assert work[T] > 0
    exc = T//1000
    F = set(rng.sample(sorted(set(work)-{T,d+1,d+2*T}),exc-2)) | {d+1,d+2*T}
    assert len(F) == exc
    B = [i for i in range(T,d) if i not in F]
    rng.shuffle(B)
    # f1 <= alpha < 1.1 f1 by squaring so the test is exact.
    alpha2 = Fraction(T*T,10**10*K)
    steps = [Fraction(9,10)]
    while steps[-1]**2 > alpha2:
        steps.append(steps[-1]*Fraction(10,11))
    assert steps[-1]**2 <= alpha2 < (steps[-1]*Fraction(11,10))**2
    levels = [Fraction(0)]+steps[::-1]+[Fraction(1)]
    sizes = [ceil(len(B)*(u-v)) for v,u in zip(levels,levels[1:-1])]
    sizes.append(len(B)-sum(sizes))
    assert min(sizes)>=0
    for size,v,u in zip(sizes,levels,levels[1:]):
        assert ceil(t*(u-v))<=size
    # There is one high block, and a randomly permuted grid on it.
    assert max(old) < d+t
    grid = list(range(t))
    rng.shuffle(grid)
    phase = Fraction(rng.randrange(997),997)
    end = [ceil(t*u-phase) for u in levels]
    assert end[0] == 0 and end[-1] == t
    offset = 0
    code, batch = {}, {}
    for stage,(p,r,s) in enumerate(zip(end,end[1:],sizes)):
        assert r-p<=s
        for j in range(s):
            y = B[offset+j]
            batch[y] = stage
            if j<r-p:
                code[d+grid[p+j]] = y
        offset += s
    assert offset==len(B) and len(code)==t and len(set(code.values()))==t

    inverse = {dst:orig for orig,dst in code.items()}
    labels = Counter()
    fresh = iter(x for x in range(d,d+T) if x not in F)
    fixed = {x if x<d+T else next(fresh):x for x in sorted(F)}
    assert len(fixed)==len(F)
    for i,x in fixed.items():
        labels[i,0] += work[x]
    for i,z in work.items():
        if i not in F:
            dest = i if i<d else code[i]
            assert dest not in fixed
            labels[dest,int(i>=d)] += z
    out = Counter()
    decoded = Counter()
    W = 0
    for (dst,col),count in labels.items():
        out[dst] += count
        decoded[inverse[dst] if col else fixed.get(dst,dst)] += count
        if col:
            W += count
            assert dst in batch
    assert decoded == work
    assert W<=K//t and 3*W<=2*a
    assert not (set(out)&{d+T,d+T+1})
    out[d+T]=out[d+T+1]=1
    assert sum(out.values())==a and max(out)<=d+6*T
    assert sum(i*z for i,z in out.items())<=K-2
    for i in range(split):
        assert decoded.pop(i)==1
    decoded[T]+=split
    assert decoded==old
    assert q>=19*a//20
    print("T, k, occupied, exceptional, stages, high indices decoded",
          T,k,h,exc,len(sizes),W)


if __name__ == "__main__":
    for j in range(3):
        trial(5000, (3+j)*5000, 53517+j)
