"""Verify the slot identity, power transfer, and highest-vector equations."""
from collections import Counter
from itertools import combinations,combinations_with_replacement, product
from math import comb,prod
from square import unit_adjust
from flags import monomials, reduce_column

if not __debug__:
    raise RuntimeError('Assertions required')


def slot_identity(a,k,i):
    """Expand (7) in labeled commuting variables."""
    other = [x for x in range(a) if x!=i]
    v = Counter()
    for s in combinations(other,k):
        v[tuple(sorted(s+(i,)*(a-k)))] += (-1)**(a-k)
    for j in range(k+1,a+1):
        for s in combinations(range(a),j):
            v[tuple(sorted(s+(i,)*(a-j)))] += (-1)**(a-j)
    assert not any(v.values())


def power(a,k,m,h):
    """Apply z.partial_v repeatedly in ordinary monomial coordinates."""
    bank = {}
    dim = 0
    for v,z in product(monomials(m,h),monomials(k,h)):
        col = {(v,z):1}
        for _ in range(a-k):
            nxt = Counter()
            for (b,t),c in col.items():
                for i,x in enumerate(b):
                    if x:
                        nxt[unit_adjust(b,i,-1),unit_adjust(t,i,1)] += c*x
            col = nxt
        dim += 1
        reduce_column(bank,col)
    assert dim==comb(m+h-1,h-1)*comb(k+h-1,h-1)
    return dim,len(bank)


def expansion(a,word):
    # The ordered insertion here is j! times the symmetric polarization
    # of E_j for a word of length j.
    states = {():1}
    for factor in word:
        nxt = Counter()
        for indices in product(range(a),repeat=len(factor)):
            if len(set(indices))!=len(indices):
                continue
            for key,c in states.items():
                nxt[tuple(sorted(key+tuple(zip(indices,factor))))] += c
        states = nxt
    return states


def euler(a,n,word,z):
    lhs = Counter()
    for key,c in expansion(a,word).items():
        for i in range(a):
            d = sum(slot==i for slot,t in key)
            lhs[tuple(sorted(key+((i,z),)))] += (n-d)*c
    rhs = Counter()
    for key,c in expansion(a,word+((z,),)).items():
        rhs[key] += (n-len(word))*c
    for i,f in enumerate(word):
        for key,c in expansion(a,word[:i]+(f+(z,),)+word[i+1:]).items():
            rhs[key] += c
    assert all(lhs[k]==rhs[k] for k in lhs.keys()|rhs.keys())


if __name__=='__main__':
    runs = 0
    for a in range(2,11):
        for k,i in product(range(a),repeat=2):
            slot_identity(a,k,i)
            runs += 1
    print("slot identities",runs)
    for h,max_a in [(2,9),(3,5)]:
        runs = dim = 0
        for a in range(2,max_a+1):
            for m,k in product(range(a,a+3),range(a)):
                d,r = power(a,k,m,h)
                assert d==r
                dim += d
                runs += 1
        print("directions",h,"tests",runs,"total source rank",dim)
    d,r = power(4,1,3,2)
    assert d>r
    print("below threshold a=4 k=1 m=3 h=2",d,r)
    runs = 0
    factors = ((0,),(1,),(0,0),(0,1),(1,1))
    for a in (2,3,4):
        for size in range(4):
            for fs in combinations_with_replacement(factors,size):
                for z in (0,1):
                    euler(a,a+1,fs,z)
                    runs += 1
    print("highest equations before dropping cubics",runs)
