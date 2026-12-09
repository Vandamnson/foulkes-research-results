"""Finite remainder of odd-gaussian.txt, using integer arithmetic only."""
from math import comb

def check():
    rows = [[1]]
    pairs = shifts = comparisons = 0
    for n in range(1, 10*59):
        if n <= 59:
            rows.append([1])
        for r in range(min(n-1,59),0,-1):
            # Ordinary q-binomial Pascal recurrence.
            lo, hi = rows[r], rows[r-1]
            a = lo + [0]*r
            for k,b in enumerate(hi, n-r):
                a[k] += b
            rows[r] = a
            if not (30 <= r < 60 and 2*r <= n < 10*r):
                continue
            assert len(a)==r*(n-r)+1 and a==a[::-1] and sum(a)==comb(n,r)
            # mu[l] is the multiplicity of the bracket of length l.
            mu = [0]*(2*n+1)
            for l in range(1+(r*(n-r)%2),2*n+1,2):
                k=(r*(n-r)+1-l)//2
                mu[l]=a[k]-a[k-1]
                assert mu[l]>=0
            # For a fixed l the required reflected lengths are
            # l+2, l+4, ..., 2*n-l. Their minima update by parity.
            low=[None,None]
            for l in range(n-1,0,-1):
                h=l%2
                v=min(mu[l+2],mu[2*n-l])
                low[h]=v if low[h] is None else min(low[h],v)
                assert low[h]>=mu[l],(n,r,l)
                comparisons+=n-l
            shifts+=n
            pairs+=1
    assert pairs==sum(8*r for r in range(30,60))
    print(f'{pairs} Gaussian rectangles, {shifts} shifts, {comparisons} reflected length comparisons')
if __name__=='__main__':
    if not __debug__:
        raise RuntimeError('Run with assertions enabled')
    check()
