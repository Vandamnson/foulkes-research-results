"""Test the ordering of the relaxed projections, and the counting of permutations by length."""
from collections import Counter
from math import factorial,prod
from batch_check import parts,chi,combined,aggregate,mean,wreath,cycle_type,sorted_type


def types(k,d,run):
    if run=='full':return aggregate(k,d)
    if run=='inner':return wreath(k,d)[tuple(range(d))]
    assert run=='outer'
    return Counter(sorted_type(cycle_type(pi)*k) for pi in wreath(k,d))


def checks():
    total=tight=old=external=0
    for k,d,l,h,u in [(2,2,2,2,1),(2,2,3,2,2),(2,3,2,3,0),(3,2,3,2,1),(2,4,2,2,2)]:
        N=k*d+l*h+u
        # Two equal-size batches can be merged only when the block sizes agree.
        full=combined(types(k,d,'full'),types(l,h,'full'))
        inner=combined(types(k,d,'inner'),types(l,h,'inner'))
        outer=combined(types(k,d,'outer'),types(l,h,'outer'))
        split=combined(types(k,d,'full'),types(l,h,'inner'))
        merged=aggregate(k,d+h) if k==l and d+h<=4 else None
        tail=(1,)*u
        for nu in parts(N):
            f=chi(nu,(1,)*N)
            x,y,z,t=(mean(nu,a,tail) for a in (full,inner,outer,split))
            assert 0<=x<=t<=y<=f and x<=z<=f
            if merged is not None:assert 0<=mean(nu,merged,tail)<=x
            total+=1
            tight+=x<y
            old+=x<z
            external+=x<t
    print('shapes',total,'full below internal',tight,'full below external',old,
          'full below partly imposed',external)


def cycle_indices():
    tests=0
    for k,d in [(2,2),(2,3),(2,4),(3,2),(3,3),(4,2)]:
        n=k*d
        values=[0]*n
        for cycle,count in aggregate(k,d).items():values[n-len(cycle)]+=count
        assert values[0]==1 and sum(values)==factorial(k)**d*factorial(d)
        for j,c in enumerate(values):
            assert c<=n**(2*j)
            tests+=1
        for cuts in range(1,10):
            # Bound the absolute sum of the nonidentity terms by the length majorant.
            base=cuts*n*n+1
            numer=sum(c*base**(n-j) for j,c in enumerate(values) if j)
            assert numer*(base-n*n)<=n*n*base**n
            tests+=1
    print('length and geometric bounds',tests)


if __name__=='__main__':
    if not __debug__:raise RuntimeError('enable assertions')
    checks()
    cycle_indices()

