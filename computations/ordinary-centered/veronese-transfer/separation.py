"""Compare two maps into the same output on scalar polynomials and on joint kernels."""
from collections import Counter
from functools import cache
from math import factorial, prod
from operators import change, derivative, joint, multiply, pair, power, rank, operators, apply
from mixed import partitions


def multisets(d,l):
    if l>=0:
        for m in partitions(d,l,d):
            if len(m)==l:
                yield tuple(sorted(m))


@cache
def centered(L,T):
    # Group the ordered expansion by the permutation orbit of its exponent list.
    P={}
    for pattern in partitions(T-1,L,T-1):
        exps=pattern+(0,)*(L-len(pattern))
        perm=factorial(L)//prod(factorial(v) for v in Counter(exps).values())
        multi=factorial(T-1)//prod(factorial(x) for x in exps)
        total=sum((L-1)**x*(-1)**(T-1-x) for x in exps)
        if total:
            P[tuple(sorted(x+1 for x in exps))]=total*perm*multi
    assert not derivative(P)
    assert P[(1,)*(L-1)+(T,)]==L*((L-1)**(T-1)+(L-1)*(-1)**(T-1))
    assert all(len(x)==L and sum(x)==L+T-1 for x in P)
    return P


def maps(n):
    F,G=pair(6)
    for h in range(n+1):
        old=multiply(power(F,n-h),power(G,h))
        new=centered(2*n+h,4*n+1-h)
        yield old,new


def symbolic(n):
    # A fixed primitive with j fewer brackets than the largest input.
    # The multiplier of that primitive has bracket count j-h at position h.
    ops=list(maps(n))
    total=dropped=0
    for weight in range(7):
        for j in range(n+weight+1):
            A,B=[],[]
            for h,(old,new) in enumerate(ops):
                for m in multisets(weight,j-h):
                    A.append(multiply(old,{m:1}))
                    B.append(multiply(new,{m:1}))
            assert rank(B)==len(A)
            loss=len(A)-rank(A)
            assert loss==int(weight==6 and 3<=j<=n+2)
            total+=len(A)
            dropped+=loss
    print("scalar n",n,"inputs",total,"old loss",dropped,"new loss",0)


def exact():
    # Smaller q with the same operators for n=2. All input weights
    # tested have first row 22, exactly six above the donor 16.
    for wt in [(22,), (22,1)]:
        A,B=[],[]
        for h,(old,new) in enumerate(maps(2)):
            for v in joint(16,4-h,9,wt):
                for op,ls in [(old,A),(new,B)]:
                    col=change(op,v)
                    assert col and not apply(operators,col)
                    assert all(sum(x)==4 and len(m)==8 for x,m in col)
                    ls.append(col)
        a,b=rank(A),rank(B)
        assert a+1==b==len(A)
        print("joint highest weight",wt,"inputs",len(A),"old rank",a,"new rank",b)


if __name__=="__main__":
    for n in (2,3,4):
        symbolic(n)
    exact()
