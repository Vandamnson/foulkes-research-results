"""Test the paired-site signs and the pole cancellation, using integers."""
from itertools import combinations
from math import prod
from functools import cache

assert __debug__


@cache
def monomials(x,b):
    if b<0:
        return ()
    if len(x)==1:
        return (x[0]**b,)
    return tuple(x[0]**j*t for j in range(b+1) for t in monomials(x[1:],b-j))


def direct(x,y,F,c,n):
    # Actual factors of the site product through count n.
    q=[1]+[0]*n
    for j in range(min(F,len(y))+1):
        symmetric=(c+j)%2==0
        for sub in combinations(y,j):
            u=prod(sub)
            for t in monomials(x,F-j):
                w=u*t
                for i in (range(1,n+1) if symmetric else range(n,0,-1)):
                    q[i]+=w*q[i-1]
    return q


def powers(x,y,F,c,n,toggle=True):
    # Newton sums computed with complete and elementary recurrences.
    q=[1]
    power=[0]
    for h in range(1,n+1):
        full=[1]+[0]*F
        elem=[1]+[0]*F
        for t in x:
            for v in range(1,F+1):
                full[v]+=t**h*full[v-1]
        for t in y:
            for v in range(F,0,-1):
                elem[v]+=t**h*elem[v-1]
        power.append(sum((-1)**((c+toggle*j)*(h-1))*elem[j]*full[F-j]
                         for j in range(F+1)))
        v=sum(power[i]*q[h-i] for i in range(1,h+1))
        assert v%h==0
        q.append(v//h)
    return q


def main():
    both=poles=control=0
    n=5
    for m in (1,2,3,5,7,10):
        old=poles
        y=tuple((j%4)+1 for j in range(m))
        for x in ((2,3,5),(2,3,5,7)):
            for F in (m+1,m+3):
                for c in range(2):
                    got=direct(x,y,F,c,n)
                    assert got==powers(x,y,F,c,n)
                    both+=n
                    for i,xi in enumerate(x):
                        u=y[:-1]+(-xi,)
                        a=powers(x,u,F,c,n)
                        b=powers(x[:i]+x[i+1:],y[:-1],F,c,n)
                        assert a==b
                        if m<=5:
                            assert a==direct(x,u,F,c,n)
                            both+=n
                        poles+=n
                        bad=powers(x,u,F,c,n,False)
                        assert bad[1]==b[1]
                        control+=sum(s!=t for s,t in zip(bad,b))
        print("columns",m,"pole coefficients",poles-old)
    print("direct vs Newton coefficients",both)
    print("after deleting a restored scalar and its column",poles)
    print("wrong parity changes pole coefficient",control)
    assert 0<control<poles


if __name__=="__main__":
    main()
