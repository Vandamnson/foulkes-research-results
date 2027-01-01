"""Integer tests of Direct Sections 3 to 6 and the family in Proof."""
from fractions import Fraction as Q
from math import ceil, isqrt
from random import Random
from bisect import bisect_right


def family():
    count = 0
    # An eventually legal subfamily, D=2u, a=(2u)^2+1 and 0<=r<=a.
    # Rows are recorded in runs to cover very large parameters.
    for u in list(range(5,205))+[10**j for j in (4,6,12,20,40)]:
        d = 2*u
        a = d*d+1
        b = a+1
        for r in (0,1,a//3,a):
            q,n,w = a-1+4*r,a+1-d,a-1-d
            B = 2*a-2+(a-3)*d//2-2*r
            assert min(w,d)>0 and q>=n>=w
            assert (B>=q)==(6*r<=a-1+(a-3)*d//2)
            if B<q:
                assert (u,r)==(5,a)
                continue
            assert 2*B+q+n+(a-4)*w==a*b
            assert all(z%2==0 for z in (B,q,n,w,b))
            assert q-w+n-w==d+2+4*r
            assert 2*(B-a)>a*(a-1-q)
            count += 1
    print("First two rows equal, positive-source parity and size tests",count)


def block():
    rng = Random(47568)
    # Choose square K and k so that all grid boundaries are rational.
    a = 10**14
    k = 10**10
    K = a*k
    T = 100000
    assert isqrt(K)**2==K
    alpha = Q(T,10**6*isqrt(K))
    levels = [Q(9,10)]
    while levels[-1]>alpha:
        levels.append(levels[-1]*Q(10,11))
    levels = [Q(0)]+levels[::-1]+[Q(1)]
    assert alpha*Q(10,11)<levels[1]<=alpha
    P = ceil(Q(101*T,100))
    sizes = [ceil(T*(y-x)) for x,y in zip(levels,levels[1:])]
    assert sum(sizes)<=P
    starts = [0]
    for s in sizes:
        starts.append(starts[-1]+s)
    count = 0
    for deficient,j in ((True,0),(False,0),(False,3),(False,67893)):
        offset = 2*T if deficient else 4*T+j*P
        permutations = {}
        recover = {}
        for color in (0,1,7,1001):
            phase = Q(rng.randrange(10**5),10**5)
            # Number of ranks r=0,...,T-1 with (r+phase)/T < f.
            cuts = [ceil(T*f-phase) for f in levels]
            assert cuts[0]==0 and cuts[-1]==T
            order = list(range(T))
            rng.shuffle(order)
            for rank,index in enumerate(order):
                s = bisect_right(cuts,rank)-1
                pos = offset+starts[s]+rank-cuts[s]
                assert pos<offset+starts[s+1]<=offset+P
                x = index+j*T
                if deficient:
                    assert pos<4*T
                else:
                    assert pos>=4*T and 100*pos<=102*x+600*T
                    low = max(1000*T,ceil(Q(5*(x+1),4)))
                    assert low<=2*k and pos<=88*low//100
                assert permutations.setdefault(pos,s)==s
                assert (pos,color) not in recover
                recover[pos,color] = (x,deficient,color)
                count += 1
        assert len(set(recover.values()))==len(recover)
    print("Exact grid positions with a unique batch and tag decoder",count)


def donors():
    count = 0
    for T in (100,1001,3219,4000,10001):
        a = 1000000*T
        k = 10000*T
        t = T//100
        for q in (a-10001*T,a-2*T,a-1,a,a+1,3*a,17*a):
            e = a-q
            m = (max(0,2*T-e)+t-1)//t
            R = m*t
            d = (a-2-m)*t
            assert 2*T<=e+R<=a
            # The proof uses 2m<=a-2 eventually. Some stress tests here
            # are too small for disjoint donor sets. Check that crossover.
            assert (2*m<=a-2)==(max(0,2*T-e)<=t*((a-2)//2))
            if 2*m>a-2:
                assert T<4000
                continue
            for D in (max(e,1000*T),19*k//10,2*k,a):
                w = D-e
                assert 0<=w<=q and (not m or w>=R+t)
                scalar = 88*min(D,2*k)//100
                T1 = k//40 if 10*D>=19*k else 0
                assert D-2*t-scalar-2*T-T1>=0
                for h in (3,4,max(3,T//40)):
                    b = a+h-2
                    assert 10*(b*h+2*d)<=b*(2*T-h)
                    assert (b*(2*T-h)-b*h-2*d)%2==0
                count += 1
    print("Donor weights, effective caps and marker budgets",count)


if __name__=="__main__":
    family()
    block()
    donors()
