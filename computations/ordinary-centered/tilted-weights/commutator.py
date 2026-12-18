"""Integral action on tensor words for the two transfer identities.
Check identities on basis words, using reducible tensor space to test all sectors.
"""
from functools import cache
from collections import Counter
from itertools import product
from fractions import Fraction as Q
assert __debug__


def run(N,m):
    def add(out,terms,a=1):
        for u,b in terms.items(): out[u]+=a*b
    def act(op,w):
        v=Counter()
        for u,b in w.items():
            if b: add(v,op(u),b)
        return v
    def bracket(A,B,w):
        c=act(A,B(w))
        add(c,act(B,A(w)),-1)
        return c
    @cache
    def E(i,j,w):
        a=Counter()
        for p,z in enumerate(w):
            if j==z: a[w[:p]+(i,)+w[p+1:]]+=1
        return a
    @cache
    def D(i,j,w):
        a=Counter()
        for t in range(N): add(a,act(lambda u:E(t,i,u),E(j,t,w)))
        return a
    @cache
    def T(w,cut):
        a=Counter()
        for i in range(2 if cut else 0,N):
            for j in range(2 if cut else 0,i):
                if w.count(i)!=w.count(j): continue
                a[tuple(j if z==i else i if z==j else z for z in w)]+=1
        return a
    @cache
    def T0(w): return T(w,True)
    A=lambda w:E(0,1,w)
    B=lambda w:E(1,0,w)
    C=lambda w:D(0,1,w)
    total=active=full=zero=0
    left=[[Q(0)]*4 for _ in range(2)]
    right=[[Q(0)]*4 for _ in range(2)]
    for w in product(range(N),repeat=m):
        total+=1
        assert bracket(A,B,w)==Counter({w:w.count(0)-w.count(1)})
        test=D(0,0,w).copy()
        add(test,D(1,1,w),-1)
        assert bracket(A,C,w)==test
        assert bracket(A,T0,w)==bracket(C,T0,w)==Counter()
        assert bracket(T0,lambda u:T(u,False),w)==Counter()
        active+=int(any(test.values()))
        full+=int(any(bracket(A,lambda u:T(u,False),w).values()))
        zero+=int(any(T0(w).values()))
        coeff=Q(3,2)**(w.count(0)-w.count(1))
        for s,U in enumerate([B,C]):
            l=act(A,U(w))
            r=act(U,A(w))
            for k in range(4):
                left[s][k]+=coeff*l[w]
                right[s][k]+=coeff*r[w]
                l=act(T0,l)
                r=act(T0,r)
    assert active and full and zero
    for s in range(2):
        for k in range(4):
            assert left[s][k]==Q(9,4)*right[s][k]
    return total,active,full,zero,sum(int(bool(x)) for y in left for x in y)


if __name__=='__main__':
    rows=[run(n,m) for n,m in [(4,2),(4,3),(4,4),(4,5),(5,3),(5,4)]]
    total,active,full,zero,nz=map(sum,zip(*rows))
    print('Basis words:',total,'nonzero second commutator:',active)
    print('Full transposition sum fails to commute on',full,'words')
    print('Reduced sum active on',zero,'words, all commute')
    print('Cyclic identities:',len(rows)*8,'nonzero:',nz)
