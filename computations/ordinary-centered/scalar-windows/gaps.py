"""Count small centered scalar lists and reverse both constructions in Section 8."""
from collections import Counter
from random import Random
from cancellations import A, partitions


def quotient():
    # One Y letter. At a fixed scalar list each equal-exponent group
    # contributes a partition of the remaining Y degree after its minimum.
    stats = Counter()
    for v in range(2,7):
        for s in range(v+2,22):
            for p in range(1,8):
                dim = Counter()
                for lam in partitions(s,v):
                    x = lam+(0,)*(v-len(lam))
                    assert x[0]>=2
                    counts = Counter(x)
                    r = p-sum(max(0,2-i) for i in x)
                    if r<0:
                        continue
                    # Cancel the Y mean by removing one of the factors of weight 1.
                    weights = [i for size in counts.values() for i in range(1,size+1)]
                    weights.remove(1)
                    f = [1]+[0]*r
                    for w in weights:
                        for j in range(w,r+1):
                            f[j] += f[j-w]
                    dim[x[0]-x[1]] += f[-1]
                    for marker,c in counts.items():
                        if marker<=2 or c!=1:
                            continue
                        # Set the distinguished Y degree to zero before restriction.
                        rest = [i for y,size in counts.items() if y!=marker
                                for i in range(1,size+1)]
                        assert sorted(rest)==sorted(weights)
                        stats["unique eliminations"] += 1
                total = A(v,s,(p,))
                assert sum(dim.values())==total
                stats["quotients"] += 1
                for t in range(1,min(s-v,7)):
                    gain = total-A(v,s-t,(p,))
                    lower = sum(d for gap,d in dim.items() if gap<t)
                    assert gain>=lower>=0
                    stats["bounds"] += 1
                    stats["positive bounds"] += int(lower>0)
    for key in sorted(stats):
        print(key,stats[key])


def shift(pairs):
    return sorted(((i+int(k<=1),k) for i,k in pairs if i+k),reverse=True)


def reverse(out,I,L,V,offset,large,gap):
    # I is supplied only in the large case. The output is an unordered multiset.
    pairs = sorted(out,reverse=True)
    if not large:
        I = pairs[0][0]
    assert sum(i==I for i,k in pairs)==1
    pairs.remove((I,0))
    K = offset+sum(k>=2 for i,k in pairs)-V//8
    if large:
        oldsum = pairs[0][0]+pairs[1][0]-K+I
        assert not (oldsum-gap)%2
        pairs[:2] = [((oldsum+gap)//2,pairs[0][1]),((oldsum-gap)//2,pairs[1][1])]
    else:
        pairs[0] = (pairs[0][0]+I-K,pairs[0][1])
    assert pairs==sorted(pairs,reverse=True)
    old = [(i-int(k<=1),k) for i,k in pairs]
    return Counter(old+[(0,0)]*(L-len(pairs)))


def test():
    rng = Random(20419)
    V,t,L,offset = 640,17,704,-19
    stats = Counter()
    for large in [False,True]:
        for _ in range(140):
            peak = rng.randrange(90,260) if large else rng.randrange(45,76)
            data = [(peak,rng.randrange(4)),(peak-rng.randrange(10),rng.randrange(4))]
            data += [(rng.randrange(13),rng.randrange(2,24)) for _ in range(V)]
            data += [(rng.randrange(11),rng.randrange(2)) for _ in range(L-len(data))]
            x = shift(data)
            K = offset+sum(k>=2 for i,k in x)-V//8
            assert K>=3*V/4
            gap = x[0][0]-x[1][0]
            assert 0<=gap<=V//64+1
            assert large==(x[0][0]>=V//8)
            choices = [None]
            if large:
                used = {i for i,k in x}
                choices = [i for i in range(V//40,V//20+1) if i not in used]
            for I in choices:
                total = K+x[0][0]+(x[1][0]-I if large else 0)
                count = 0
                for delta in range(1,t):
                    if (total-delta)%2:
                        continue
                    a,b = (total+delta)//2,(total-delta)//2
                    assert a>b>x[0][0]
                    if large:
                        out = [(a,x[0][1]),(b,x[1][1]),(I,0)]+x[2:]
                    else:
                        out = [(a,0),(b,x[0][1])]+x[1:]
                    assert sum(i for i,k in out)==K+sum(i for i,k in x)
                    assert all(i+k>=2 for i,k in out)
                    assert reverse(out,I,L,V,offset,large,gap if large else None)==Counter(data)
                    count += 1
                assert 3*count>=t
                stats["large" if large else "small"] += count
    print("Recovered records at small and large maxima",stats["small"],stats["large"])


if __name__=="__main__":
    quotient()
    test()
