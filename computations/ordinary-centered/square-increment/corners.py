"""Check the proof inequalities at the first even width and nearby widths."""
from math import comb


def check(g,b):
    N=b//2-g//2
    f=2*(g//2)
    c=N-f
    assert N>=10*g+2 and c>=9*g+2 and b==2*c+3*f
    assert N-g-2>=2*g+5 and N>=3*g+5 and b-g>=b//2
    assert N-(2*g+3)+1>=2
    assert b>=5*g
    for s in range(1,g+1):
        W=b-2*s
        bound=2*(g+s)+f+s
        assert W>=3*bound+4 and W>=23
        # h vanishes on fewer than s sites
        outside=N-g-3*s+1
        assert outside>=bound+2
        assert c-g-2*s>=2
        assert N>=g+2+s+2
        assert W>4*s and W>6
        assert b-s>6 and 2*(b-s-2)>b+g
        assert c-s>=3
        assert 2*(b-2)>b+g
        # Recovery of linear coefficients with 2(s+2) neighbors.
        assert 2*(b-s)>=b-1 and 2*(s+2)<b-1
        assert 2*(s+1)+1+g+1<=N
        assert N-2*s-2>=2 and N-g>=2
        assert 3*s+2<=N
        assert b-s-2>g+8
        assert 2*g+3*s<=b


if __name__=='__main__':
    count=0
    for g in range(1,257):
        b0=2*((21*g+5)//2)
        for b in (b0,b0+2,b0+16,2*b0):
            check(g,b)
            count+=g
    print('sizes 1 through 256, all widths of the tail, four b values, tests',count)
