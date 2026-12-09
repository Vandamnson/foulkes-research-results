"""Rigorous coefficient bounds for full.cpp, via contingency-table double cosets."""
from collections import Counter
from math import comb, factorial, gcd, isqrt, prod

def partitions(n,limit):
    if n==0: yield ()
    for i in range(1,min(n,limit)+1):
        for t in partitions(n-i,i):yield (i,)+t

def row_orbits(cycles,margin):
    # Rows fixed by sigma^j determine the number of row orbits of size j.
    n=sum(cycles); counts=[0]*(n+1)
    for j in range(1,n+1):
        fixed=[1]+[0]*margin
        for c in cycles:
            g=gcd(c,j);length=c//g
            for _ in range(g):
                for i in range(length,margin+1):fixed[i]+=fixed[i-length]
        short=sum(k*counts[k] for k in range(1,j) if j%k==0)
        counts[j],rem=divmod(fixed[margin]-short,j)
        assert not rem
    return counts

def upper(n,d):
    # Sum of squared multiplicities = number of row/column orbits of square
    # contingency tables of size n with margins d. Apply Burnside on columns,
    # bounding each fixed set of row multisets by ignoring column margins or
    # by dropping the last sorted row (recoverable from the column margins).
    distinct=comb(n+d-1,d)
    drop_last=comb(distinct+n-2,n-1)
    numerator=0
    for cycle in partitions(n,n):
        multisets=[1]+[0]*n
        for size,count in enumerate(row_orbits(cycle,d)):
            if count:
                multisets=[sum(multisets[j-size*k]*comb(count+k-1,k)
                               for k in range(j//size+1)) for j in range(n+1)]
        centralizer=prod(k**m*factorial(m) for k,m in Counter(cycle).items())
        numerator+=factorial(n)//centralizer*min(multisets[n],drop_last)
    return isqrt(numerator//factorial(n))

if __name__=='__main__':
    checks={15:[1,2,6,12,19,27,37,48,60,73],
            10:[1,2,5,9,15,21,29,37,46,56,66,76,87,99,111]}
    for inner,bits in checks.items():
        for outer,b in enumerate(bits,1):
            bound=upper(outer,inner)
            assert bound.bit_length()==b and outer*bound<2**128
            print(outer,inner,bound,b)
