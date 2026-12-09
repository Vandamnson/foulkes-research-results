"""Independent ordinary multiplicities via complement duality and wreath class sums."""
from collections import Counter, defaultdict
from functools import cache
from math import factorial, prod
from pathlib import Path
import sys

@cache
def parts(size, largest=None):
    if size == 0:
        return ((),)
    cap = min(size, largest) if largest is not None else size
    return tuple((i,) + tail for i in range(cap, 0, -1)
                 for tail in parts(size-i, i))

def class_size(cycles):
    centralizer = prod(k**count * factorial(count)
                      for k, count in Counter(cycles).items())
    return factorial(sum(cycles)) // centralizer

@cache
def wreath_distribution(n, t, alternating):
    """Signed class counts of S_t wr S_n in its imprimitive permutation action."""
    if not t:
        return {(): 0 if alternating and n>1 else factorial(n)}
    inner = [(p, class_size(p)) for p in parts(t)]
    result = defaultdict(int)
    for outer in parts(n):
        coefficient = class_size(outer) * factorial(t)**(n - len(outer))
        if alternating and (n-len(outer)) % 2:
            coefficient = -coefficient
        distribution = {(): coefficient}
        for k in outer:
            following = defaultdict(int)
            for p, weight in inner:
                scaled = tuple(k*i for i in p)
                for q, value in distribution.items():
                    following[tuple(sorted(q + scaled, reverse=True))] += value * weight
            distribution = following
        for cycles, value in distribution.items():
            result[cycles] += value
    return {p:v for p,v in result.items() if v}

@cache
def character(beads, cycles):
    """Murnaghan--Nakayama by moving one beta-set bead for each cycle."""
    if not cycles:
        return 1
    if cycles[0] == 1:
        # Hook-length dimensions avoid repeated one-step branching.
        size = sum(cycles)
        numer = factorial(size) * prod(beads[j]-beads[i]
                    for i in range(len(beads)) for j in range(i+1,len(beads)))
        return numer // prod(factorial(x) for x in beads)
    answer = 0
    jump = cycles[0]
    occupied = set(beads)
    for i, bead in enumerate(beads):
        dest = bead-jump
        if dest<0 or dest in occupied:
            continue
        sign = (-1)**sum(dest<x<bead for x in beads)
        nxt = tuple(sorted(beads[:i]+beads[i+1:]+(dest,)))
        answer += sign * character(nxt, cycles[1:])
    return answer

def complement_plethysm(n, d, shape):
    if len(shape)>n:
        return 0
    top = shape[0]
    t = top-d
    if t < 0:
        return 0
    padded = shape + (0,)*(n-len(shape))
    mu = tuple(top-i for i in reversed(padded) if i != top)
    # Transposition shortens many character computations. The sign of an
    # individual permutation on its imprimitive points remains explicit.
    transpose = bool(mu and mu[0] < len(mu))
    if transpose:
        mu = tuple(sum(x>=i for x in mu) for i in range(1, mu[0]+1))
    beads = tuple(x+i for i,x in enumerate(reversed(mu)))
    degree = sum(mu)
    assert degree == n*t
    total = 0
    for cycles, count in wreath_distribution(n, t, bool(top%2)).items():
        sign = (-1)**(degree-len(cycles)) if transpose else 1
        total += sign*count*character(beads, cycles)
    value, remainder = divmod(total, factorial(t)**n * factorial(n))
    assert remainder == 0 and value >= 0
    character.cache_clear()
    return value

def expected(m, tail):
    # Audit candidate by independently evaluating its compact width identity.
    from audit_width_boundary import invariant
    target = invariant(m,tail)
    for k, part in enumerate(tail,1):
        if part != m:
            break
        target += (-1)**k * invariant(m-k,tail[k:])
        if m%2 == 0:
            break
    return invariant(m-1,tail), target

def check(m, cutoff):
    for c in range(cutoff+1):
        for deficit in parts(c):
            if len(deficit)>m-3 or any(x>=m for x in deficit):
                continue
            tail = (m,)*(m-2-len(deficit)) + tuple(m-x for x in reversed(deficit))
            shape = (m+c,) + tail
            s = complement_plethysm(m-1,m,shape)
            t = complement_plethysm(m,m-1,shape)
            assert (s,t) == expected(m,tail), (shape,s,t)
            print(f'm={m} L={m+c} deficits={deficit} ordinary=({s},{t})', flush=True)

if __name__ == '__main__':
    sys.path.insert(0, str(Path(__file__).resolve().parent))
    check(int(sys.argv[1]),int(sys.argv[2]))
