"""Run-length checks for the full family and exact complementary labels."""
from math import comb


def test(n,v):
    b = n*(n+1)*v+4
    a,p = b-1,b-2*n+2
    x = n*n*v+2
    assert p>0 and b%2==0
    assert x+n*v==a-1
    assert x*(b+2)+n*v*(b+1-n)==a*b
    assert 2*v*comb(n,2)==n*(n-1)*v
    gamma = [x+i*v for i in reversed(range(n)) for _ in range(2)]
    assert sum(gamma)-(2*n-2)*a==p
    assert sum(gamma)-(2*n-3)*b==2*p
    for h in (0,1,v//2,v,x-1):
        assert b+2+2*h+(b+2)*(x-1-h)+b*(v+h)+(n-1)*v*(b-n)==a*b
        assert all(y%2==0 for y in (b+2+2*h,b+2,b,p))
        assert 1+(x-1-h)+(v+h)+(n-1)*v==a-1
        assert (b+2+2*h)-p-2*n==2*h
    # Order-zero data. Each old skew summand has paired highest weight.
    c = p//2
    N = a-c
    m = [a-r for r in reversed(gamma[::2])]
    assert all(i>=j for i,j in zip(m,m[1:]))
    assert sum(m)==N
    j = m[-1]
    z = N-n*j
    assert j==v+1 and z==comb(n,2)*v
    assert n*j+z+c==a and c>0
    # Degree gain in the binary interpolation estimate.
    assert n+1+4-4-1==n
    if v<=5 and n<=8:
        runs = [(b+2,x)]+[(b+2-2*s,v) for s in range(1,n+1)]+[(0,1)]
        assert all(y%2==0 for y,_ in runs)
        count = pos = height = 0
        for (y,mult),(h,_) in zip(runs,runs[1:]):
            height += mult
            assert height<a and y>=h
            count += height*((y-h)//2)
            pos = (pos+height*((y-h)//2))%a
        assert count==a*b//2 and pos==0


if __name__ == "__main__":
    for n in range(2,72):
        for v in [1,2,3,4,5,20,100,1000,10**30]:
            test(n,v)
    print("630 parameter pairs, including large run lengths")
    print("3150 outlier tests with repeats")
    print("35 cyclic paired-column counts, lower offsets from 2 to 14")
