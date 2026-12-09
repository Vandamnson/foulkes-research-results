"""Exact remaining central multiplicities for adjacent exterior powers."""
from math import comb

def check():
    rows = [[1]]
    pairs = lengths = 0
    for n in range(1, 460):
        if n <= 76:
            rows.append([1])
        for r in range(min(n-1,76),0,-1):
            if r > 46 and n > 304:
                continue
            a = rows[r] + [0]*r
            for k,b in enumerate(rows[r-1],n-r):
                a[k] += b
            rows[r] = a
        if n % 2 == 0:
            continue
        for r in range(32,min(76,n//2)+1):
            if n >= (10 if r<=46 else 4)*r:
                continue
            a,b = rows[r],rows[r-1]
            h = r*(n-r)
            assert len(a)==h+1 and sum(a)==comb(n,r)
            assert len(b)==(r-1)*(n-r+1)+1 and sum(b)==comb(n,r-1)
            for j in range(1,2*n+6,2):
                k = (h+1-j)//2
                m = k-((n+1)//2-r)
                assert m>0 and a[k]-a[k-1]>b[m]-b[m-1], (n,r,j)
                lengths += 1
            pairs += 1
    assert pairs == sum((4 if r<=46 else 1)*r for r in range(32,77))
    print(pairs, 'odd Gaussian pairs,', lengths, 'strictly positive multiplicities')

if __name__=='__main__':
    if not __debug__:
        raise RuntimeError('Run with assertions enabled')
    check()
