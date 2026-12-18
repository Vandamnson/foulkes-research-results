"""Evaluate the odd constant-tail seed and audit small ordinary comparisons."""
from math import factorial,prod
from itertools import permutations
from full import ordinary, G, clean, includes


def orderings(counts,prefix=()):
    if not any(counts):
        yield prefix
    for i,n in enumerate(counts):
        if n:
            c=counts[:i]+(n-1,)+counts[i+1:]
            yield from orderings(c,prefix+(i,))


def det(x):
    # determinant relative to the independent directions used as basis
    if len(set(x))!=len(x):
        return 0
    return (-1)**sum(i>j for ix,i in enumerate(x) for j in x[ix+1:])


def delta(x):
    # Binary projections are (1,i).
    return prod(j-i for ix,i in enumerate(x) for j in x[ix+1:])


def seed(a,q):
    r=q-1
    k=a-r
    total=0
    used=0
    for w in orderings((1,)*k+(2,)*r):
        C,P,R=w[:k],w[k:a],w[a:]
        D=det(C+P)**r*det(C+R)
        if D:
            used+=1
            total+=D*delta(C)*delta(R)*prod((y-x)**k for x,y in zip(P,R))
    assert used==factorial(k)*factorial(r)**2
    per=sum(prod((y-x)**k for x,y in enumerate(p)) for p in permutations(range(r)))
    expected=delta(tuple(range(k)))*delta(tuple(range(r)))*factorial(k)*factorial(r)*per
    assert total==expected and total
    print('a q orderings nonzero-determinants sum',a,q, factorial(a+r)//2**r,used,total)


def direct():
    count=0
    for a in range(3,7):
        for q in range(1,9):
            if q*(a-2)>14:
                continue
            start=q+(a-1)*(q%2)
            nu=(q,)*(a-2)
            for b in range(max(a,start-1),max(a,start)+3):
                if q>b:
                    continue
                src=ordinary(a,b,nu)
                dst=ordinary(b,a,nu)
                assert clean(src)==G(a,b-start),(a,b,q)
                assert includes(dst,src),(a,b,q)
                count+=1
    print('source formulas and ordinary comparisons',count)


if __name__=='__main__':
    for a in range(3,8):
        for q in range(1,a+2,2):
            if a+q-1<=9:
                seed(a,q)
    direct()
    # A nonconstant example in Section 5 at the first nonzero degree.
    from full import hw
    nu=(6,6,5,5)
    src=ordinary(6,8,nu)
    dst=ordinary(8,6,nu)
    assert hw(src)=={4:1,0:1} and includes(dst,src)
    print('a=6 b=8 tail',nu,'source',hw(src),'target',hw(dst))
