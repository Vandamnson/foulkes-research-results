"""Check signed transfer selection and the 0,1,2,3 paired cofactors."""
from math import prod
from itertools import product
from random import Random
from functools import cache


def run(a):
    rng=Random(82241+a)
    # First a-1 rows of derivative symbols set to a fixed integer matrix.
    X=[[rng.randrange(-3,4) for _ in range(a)] for _ in range(a-1)]
    @cache
    def minor(cols):
        if len(set(cols))!=len(cols):
            return 0
        if not cols:
            return 1
        r=a-1-len(cols)
        return sum((-1)**i*X[r][k]*minor(cols[:i]+cols[i+1:]) for i,k in enumerate(cols))

    def omission(j,replace=-1,by=-1):
        return (-1)**j*minor(tuple(by if i==replace else i for i in range(a) if i!=j))
    d=[omission(i) for i in range(a)]
    assert all(d[:9])
    for row in X:
        assert sum(u*v for u,v in zip(row,d))==0
    for j in range(4):
        C=[]
        for p in range(0,6,2):
            r=p+1 if p//2<j else 6+p//2
            V=[omission(r,p,h) for h in range(6)]
            assert V[p]==d[r]
            assert all(x==0 or i==p or i==r for i,x in enumerate(V))
            if p//2<j:
                assert V[r]==-d[p]
            C.append(V)
        # Coefficient of all three parameters by finite differences.
        val=0
        for mask in product((0,1),repeat=3):
            V=[sum(u*v[i] for u,v in zip(mask,C)) for i in range(6)]
            val+=(-1)**(3-sum(mask))*prod(
                V[p]*d[p]**2*d[p+1]-V[p+1]*d[p]*d[p+1]**2 for p in [0,2,4])
        ans=prod(2*d[p]**2*d[p+1]**2 if p//2<j
                 else d[p]**2*d[p+1]*d[6+p//2] for p in [0,2,4])
        assert val==ans!=0
    print('a =',a,'all four products agree and are nonzero')


if __name__=='__main__':
    for a in (9,11,13):
        run(a)
