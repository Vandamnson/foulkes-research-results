"""Test endpoint exponents including lists beyond the number of sites."""
from functools import cache
from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).resolve().parents[1]/"common-roots"))
from cluster import parts

assert __debug__


@cache
def lists(size,top):
    if not size:
        return ((),)
    return tuple(s+((i,tau),)
                 for i in range(1,min(size,top)+1)
                 for count in range(1,size//i+1)
                 for tau in parts(count)
                 for s in lists(size-count*i,i-1))


def endpoint(a):
    tested = zero = negative = eligible = exceptions = 0
    for p in range(1,min(16,2*a-1)+1):
        for alpha in lists(p,a):
            # Exterior X and Y degrees are set to zero. Y increases p
            # and the downward shift equally. X only weakens (28).
            one = dict(alpha).get(1,())
            w = max(2,alpha[-1][0],max(one,default=0))
            if w>a:
                continue
            j = sum(sum(tau) for i,tau in alpha)
            E = sum(r*x for i,tau in alpha for r,x in enumerate(tau))
            shifts = sorted((i-1+r-c for i,tau in alpha
                             for r,x in enumerate(tau) for c in range(x)),reverse=True)
            assert len(shifts) == j
            for n,f in ((a,a+1),(a+1,a)):
                tested += 1
                M = list(range(n-j+1,n+1))
                Q = [f-v for v in shifts]
                if j>=2:
                    assert E+sum(M[:2]) >= 2*n-p-w+3
                    assert E+sum(Q[:2]) >= 2*a-p+1
                assert E+M[0]+Q[0] >= 2*a-p+1
                assert E+n+f-j+1 >= 2*a-p+2
                if min(M[0],Q[0])>0:
                    continue
                zero += 1
                negative += min(M[0],Q[0])<0
                assert 0 in M or 0 in Q
                if 0 in M:
                    M.remove(0)
                else:
                    Q.remove(0)
                if not M or len(M)<2:
                    continue
                # Pair of smallest remaining M exponents. Test every
                # admissible width for the third line of (26).
                for width in range(max(4,w),min(a,(2*a+4-p)//2)+1):
                    eligible += 1
                    B = 2*a+4-p-width
                    if E+sum(M[:2])>B:
                        continue
                    assert E+sum(M[:2])==B and B==width
                    assert n==a and j==a+2 and M[:2]==[-1,1]
                    assert one==(width,width)
                    assert all(i==2 and len(tau)==1 for i,tau in alpha[1:])
                    exceptions += 1
    return tested,zero,negative,eligible,exceptions


if __name__=="__main__":
    print("a orientations vanishing negative-exponent candidate-widths tied")
    rows = []
    for a in range(4,13):
        row=endpoint(a)
        rows.append(row)
        print(a,*row)
    print("total",*(sum(col) for col in zip(*rows)))
    assert any(row[-1] for row in rows)
