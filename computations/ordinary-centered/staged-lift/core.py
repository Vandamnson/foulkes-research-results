"""Integer checks of the two derivatives, tagged determinants and polarization."""
from itertools import permutations, product, combinations
from functools import cache
from math import factorial,prod
from collections import Counter
assert __debug__


@cache
def det(cols):
    if not cols: return 1
    if len(set(cols))<len(cols): return 0
    return sum((-1)**i*x[0]*det(tuple(y[1:] for y in cols[:i]+cols[i+1:]))
               for i,x in enumerate(cols) if x[0])


def value(cols):
    d=len(cols[0])
    if d%2==0: return det(cols)**d
    sign=(-1)**(d*(d-1)//2)
    return sign*prod(det(cols[:i]+cols[i+1:]) for i in range(d+1))


def basis(d):
    return tuple(tuple(int(i==j) for j in range(d)) for i in range(d))


def point(d,i):
    return tuple(i**j for j in range(d))


def derivatives(d):
    m=d+d%2
    B=basis(d)
    D=sum(value(c) for c in product(B,repeat=m))
    assert D==(0 if d%2 else factorial(d))
    for v in (tuple(range(2,d+2)),tuple(range(-2,d-2)),point(d,3),B[0]):
        grad=m*sum(value(c+(v,)) for c in product(B,repeat=m-1))
        expected=prod(v) if d%2 else sum(x**d for x in v)
        assert grad==factorial(m)*expected
    sample=tuple(point(d,i+1) for i in range(m))
    assert value(sample) and all(value(c)==value(sample) for c in permutations(sample))
    print("dimension",d,"Fermat value",D,"derivative and",factorial(m),"orders agree")


def squarefree(vectors,R):
    # Polarize (u1...ud)^R up to a strictly positive normalization.
    d=len(vectors[0])
    dp={(0,)*d:1}
    for v in vectors:
        nxt=Counter()
        for x,n in dp.items():
            for j,y in enumerate(v):
                if y and x[j]<R:
                    nxt[x[:j]+(x[j]+1,)+x[j+1:]]+=n*y
        dp=nxt
    return dp.get((R,)*d,0)


def odd(d,p,e):
    k=len(p)
    tags=(-k)%d
    R=(k+tags)//d+1
    result=0
    for order in permutations(range(k)):
        active=tuple(point(d,i+2) for i in order)
        fixed=(point(d,1),)*e+sum(((v,)*(a-d+1) for v,a in zip(active,p)),())
        assert len(fixed)+tags==d*R
        z=0
        for extra in product(basis(d),repeat=tags):
            w=active+extra
            factor=prod(det(w[i:i+d])**(d-1) for i in range(0,len(w),d))
            if not factor: continue
            term=factor*squarefree(fixed+extra,R)
            assert term>=0
            z+=term
        assert z>0
        result+=z
    print("odd",d,"degrees",p,"auxiliary",e,"tags",tags,"positive in every order")
    return result


def leftover(V,w,caps,R):
    # Actual polarization at G = 10^60 G0 plus the added evaluations.
    # Ignore the positive common combinatorial factors of the differential.
    d=len(V[0])
    zero=(0,)*len(w)
    terms=[x for x in product(*(range(min(d,b)+1) for b in caps)) if sum(x)==d]
    gradient=Counter()
    for c in combinations(V,d-1):
        linear=[det(c+(v,)) for v in w]
        weight=10**(60*sum(v in V[:d] for v in c))
        for x in terms:
            gradient[x]+=weight*prod(u**i for u,i in zip(linear,x))*(
                factorial(d)//prod(factorial(i) for i in x))
    dp={zero:1}
    for _ in range(R):
        nxt=Counter()
        for x,n in dp.items():
            for y,t in gradient.items():
                a=tuple(i+j for i,j in zip(x,y))
                if all(i<=j for i,j in zip(a,caps)): nxt[a]+=n*t
        dp=nxt
    return dp[caps]


def even(d,p,e):
    k=len(p)
    q=[min(d,2*(a//2)) for a in p]
    while sum(q)%(2*d):
        q[next(i for i,v in enumerate(q) if v)]-=2
    R=k+1-sum(q)//d
    assert sum(a-x for a,x in zip(p,q))+e==d*R
    t=(d+sum(q)//d)//2
    slots=[i for i,x in enumerate(q+[d]*d) for _ in range(x//2)]
    cols=[slots[i::t] for i in range(t)]
    assert all(len(c)==len(set(c))==d for c in cols)
    # Evaluate the squared determinants at a sum of real point evaluations.
    # Positive weights on those evaluations do not change positivity.
    V=basis(d)+tuple(point(d,i+2) for i in range(d))
    for order in permutations(range(k)):
        active=tuple(point(d,10+i) for i in order)
        assert all(value(x+(point(d,1),))>=0 for x in permutations(V,d-1))
        term=0
        for extra in product(V,repeat=d):
            w=active+extra
            term+=prod(det(tuple(w[i] for i in c))**2 for c in cols)
        assert term>0
        # Verify the leftover polarization at the Fermat specialization.
        positions=(point(d,1),)*e+sum(((v,)*(a-x) for v,a,x in zip(active,p,q)),())
        assert len(positions)==d*R and all(min(v)>0 for v in positions)
        assert prod(v[0] for v in positions)>0
        caps=tuple(a-x for a,x in zip(p,q))+(e,)
        assert leftover(V,active+(point(d,1),),caps,R)>0
    print("even",d,"degrees",p,"auxiliary",e,"tags",d,"squares and perturbed remainder positive")


if __name__=="__main__":
    for d in range(2,6): derivatives(d)
    for args in [(3,(),3),(3,(6,),0),(3,(2,2,4,4),3),(5,(4,6,6),4)]:
        odd(*args)
    for args in [(2,(1,1,3,3),2),(4,(),4),(4,(8,),0),(4,(3,5,5),3)]:
        even(*args)
