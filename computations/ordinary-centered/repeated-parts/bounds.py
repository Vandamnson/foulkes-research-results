"""Discrete endpoint checks, collisions of splittings, and example family."""
from collections import Counter, defaultdict
from itertools import product


def threshold(q, K, even, adjacent=False):
    d = q+1
    m = d+d%2
    if adjacent:
        assert q == 1
        b = 749+264*K
    elif even:
        b = 13*q+(21*m+2)*(m+6*K+72*q+3)
    else:
        b = min(2*d+2,38)*d*(6*K+43*q+4)+d*(d-1)
    b += (b%2 == int(even))
    return b


def endpoints(q,K,adjacent):
    d = q+1
    m = d+d%2
    b = threshold(q,K,False,adjacent)
    w = 6*K+43*q+4
    assert b >= min(2*d+2,38)*d*w+d*(d-1)
    if 2*d+2>38:
        assert b-(2*d+2)*w >= d*(d-1)
        assert b+1 >= (38*w+1)*d
    b = threshold(q,K,True,adjacent)
    for e in {0,1 if adjacent else 13*q-1}:
        for M in {b-e,b+K}:
            u = M-b+e
            for l in {1+int(u>0),1+u}:
                p = q+l
                L = m+2*u+K+3*p+4*q
                B = M-b+2*p-2
                assert L>=12 and M>=(21*m+2)*L
                assert M<=2*(b-p) and b>=2*p and b>=(21*m+1)*L
                assert p+B<L and 2*B+u+2*(p-d)<=2*L
                assert M-2*L>=21*d*L
                assert b-M//2-m>=4*u and b-M//2>=2*m
                assert (m-1)*21*L+4*u<M
                end = m*max(1,(K+2*m-1)//m)
                assert K+m<=end<=L-2*u
                assert M-2*end<=b-end-m
                assert 21*L-2*(L-1)>2*(L-1+L-1)
                assert 21*L-2*L-2*(6*L+2)-1>6*L+3
    assert 6*(21*m+2) <= 456*q and 6*38*d <= 456*q


def collisions(L):
    # Force collisions between different donors for a fixed target.
    # A target has L twos, the marked pair, and L-1 possible residues.
    parts = tuple(range(22*L,23*L-1))
    inputs = [tuple(sorted((x+2*L+9,)+tuple(y for y in parts if y!=x)))
              for x in parts]
    outputs = defaultdict(set)
    counts = []
    for old in inputs:
        k = old[-1]
        assert k>=21*L and len(old)<L
        assert all(k-2*i>2*(i+old[:-1].count(2)) for i in range(L))
        count = 0
        for s in range(4,6*L+3,2):
            r = k-2*L-2*s-1
            if {s,s+1,r}.intersection(old[:-1]):
                continue
            new = tuple(sorted(old[:-1]+(2,)*L+(s,s+1,r)))
            assert sum(old)==sum(new)
            assert new.count(s)==new.count(s+1)==1
            assert r>6*L+3
            outputs[new,s].add(old)
            count += 1
        assert count>L
        counts.append(count)
    indegrees = Counter(len(v) for v in outputs.values())
    assert max(indegrees)==L-1
    print('L, inputs, min choices, max preimages:', L,len(inputs),min(counts),max(indegrees))


if __name__ == '__main__':
    n = 0
    for q,K in product(list(range(1,65))+[1000,10**8],
                       list(range(81))+[10**6,10**40]):
        endpoints(q,K,False)
        if q==1:
            endpoints(q,K,True)
        n += 1+(q==1)
    print('threshold tests at paired parities:', n)
    for L in [12,17,32,64]:
        collisions(L)
    for s in (1,2,10,1000,10**8):
        b = 1600*s
        a = b-1
        d = b//2+s
        assert a-d>=s+1
        assert (b+2)*d+b*(a-d-s-1)+(b-2)*s==a*b
        assert b+2*s==2*d and b>=threshold(1,2*s,True,True)
        assert b<10**12*(2*s+4)**2
        print('family s b M:', s,b,b+2*s)
