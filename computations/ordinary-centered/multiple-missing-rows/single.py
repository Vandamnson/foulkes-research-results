"""Single-marker omission algebra and the count used in Section 6."""
from collections import Counter
from functools import cache
from itertools import combinations
from math import factorial, comb
from random import Random

assert __debug__


def arithmetic():
    count = 0
    for m in range(1,100):
        v = m+1
        for j in range(m+1):
            c = sum((-1)**i*comb(v+i-1,i)*comb(v,j-i) for i in range(j+1))
            assert c == (j == 0)
        for H in range(1,61):
            R, B = H+2, 2*H
            q = 8*v*(4*B+6*m+2*H+16)
            a = q-H-1
            assert a >= 48*v*(v+R)
            assert q > (2*v)*R+H
            assert a*(4*v*R)**R < a**R
            assert 48*R**2 < 12**R
            count += 1
    return count


@cache
def partitions(U,cap):
    # Partition the omitted letters into ordered-by-least-letter nonempty
    # blocks. Empty omissions (full sites) are counted separately.
    if not U:
        return ((),)
    bit = U & -U
    rest = U ^ bit
    out = []
    v = rest
    while True:
        if v.bit_count() < cap:
            out.extend((v|bit,)+tail for tail in partitions(rest^v,cap))
        if not v:
            break
        v = (v-1)&rest
    return tuple(out)


def canonical(blocks):
    odd = [x for x in blocks if x.bit_count() % 2]
    if len(odd) != len(set(odd)):
        return 0, ()
    sign = (-1)**sum(x>y for i,x in enumerate(odd) for y in odd[i+1:])
    return sign,tuple(sorted(blocks))


def falling(i,k):
    if k>i:
        return 0
    return factorial(i)//factorial(i-k)


def telescope():
    # Hodge omission coordinates. For each fixed marker the common
    # scalar is ignored. The Z power uses its divided-power normalization.
    cases = terms = 0
    for q,s in ((5,2),(6,2),(7,3)):
        for m in range(1,5):
            v = m+1
            scale = factorial(2*v)
            for d in range(s):
                for I in combinations(range(q),d):
                    u = ((1 << q)-1) ^ sum(1 << x for x in I)
                    for z in range(m+1):
                        old = ((1,2) if z <= m-2 else ())
                        result = Counter()
                        for parts in partitions(u,q-s):
                            assert len(parts)>=2
                            sign,key = canonical(parts+old)
                            if not sign:
                                continue
                            word = [i for block in parts for i in range(q) if block>>i & 1]
                            sign *= (-1)**sum(x>y for i,x in enumerate(word) for y in word[i+1:])
                            for i in range(z+1):
                                full = v+i+1-len(parts)
                                if full < 0:
                                    continue
                                value = sign*(-1)**i*comb(v+i-1,i)*falling(z,i)
                                value *= scale//factorial(full)
                                result[full+z-i,key] += value
                                terms += 1
                        assert not any(value and num>=v for (num,key),value in result.items())
                        cases += 1
    return cases,terms


def recovery():
    # For fixed old high sets and new disjoint sets enumerate every possible
    # insertion count and high-site reassignment. The companion need not
    # be assumed known, and old high sites can omit letters of A.
    rng = Random(7007)
    readings = attempts = trials = 0
    for m in range(1,7):
        v = m+1
        for H in (1,2,4):
            R = H+2
            q = 8*v*(4*(2*H)+6*m+2*H+16)
            V = set(range(H,q-1))
            for k in range(m+1):
                for r in range(k+1):
                    for d in (0,H):
                        I = set(rng.sample(range(q-1),d))
                        W = [set(rng.sample(range(q-1),rng.randint(1,R)))
                             for _ in range(k-r)]
                        allowed = sorted(V-I-set().union(*W))
                        rng.shuffle(allowed)
                        C = [set(allowed[i*R:(i+1)*R]) for i in range(v+r)]
                        companion = I.union(*C)
                        # Include low decoys missing one letter of each chosen
                        # set, with random additional letters.
                        low = [companion]
                        for _ in range(5):
                            omit = {rng.choice(sorted(c)) for c in C}
                            low.append((companion-omit)|(set(rng.sample(range(q),R))-omit))
                        trials += 1
                        high = C+W
                        assert all(c.isdisjoint(b) for c in C for b in W)
                        for i in range(r+1):
                            for positions in combinations(range(v+k),v+i):
                                holes = [high[u] for u in positions]
                                union = set().union(*holes)
                                if sum(map(len,holes)) != len(union):
                                    continue
                                for l,site in enumerate(low):
                                    attempts += 1
                                    if not union <= site or len(site-union)>H:
                                        continue
                                    assert i==r and positions==tuple(range(v+r))
                                    assert l==0 and site-union==I
                                    readings += 1
    assert readings == trials
    return readings,attempts


if __name__=="__main__":
    print("parameter margins",arithmetic())
    print("telescope examples, terms",*telescope())
    print("recovered readings, alternative-site tests",*recovery())
