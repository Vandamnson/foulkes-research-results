"""Check two unbounded short ranges by finite polynomial certificates."""
from fractions import Fraction as F
from math import comb, lcm
from itertools import combinations
import sys

sys.path.insert(0, "../binary-concavity")
from narrow import polynomial_part, envelope, difference, value


def concavity(n):
    poly = polynomial_part(n)
    bound = envelope(n,poly)
    parts = [(i, sum(a)) for i in range((n+1)//2)
             for a in combinations(range(1,n+1),i)]
    assert all(s < n*(n+1)//2-2 for _,s in parts)

    def lower(x,y):
        p = x+y
        K = F(n*p-x,2)
        return -sum((-1)**i*value(poly,K-i*p-s)+value(bound,K-i*p+s)
                    for i,s in parts)

    for x,y in ((256,0),(0,256)):
        values = [[lower(x+i,y+j) for j in range(n-2)] for i in range(n-2)]
        assert values[0][0] > 0
        assert all(difference(values,i,j) >= 0
                   for i in range(n-2) for j in range(n-2-i))

    count = 0
    for p in range(259,511):
        total = n*p
        q = [1]+[0]*(total//2)
        for k in range(1,n+1):
            for i in range(k,len(q)):
                q[i] += q[i-k]
            for i in range(len(q)-1,p+k-1,-1):
                q[i] -= q[i-p-k]
        for x in range(total%2,p+1,2):
            k = (total-x)//2
            assert 2*q[k-1] > q[k]+q[k-2], (n,p,x)
            count += 1
    print(f"n={n}, two polynomial checks and {count} finite comparisons")


def diagonal():
    limit = 130 + 2*lcm(*range(1,8))*8
    den = [[1]+[0]*(7*limit)]
    for j in range(1,8):
        row = den[-1].copy()
        for k in range(j,len(row)):
            row[k] += row[k-j]
        den.append(row)

    subsets = [[(r,sum(s)) for r in range(j+1)
                for s in combinations(range(1,j+1),r)] for j in range(8)]

    def w(h,j,x):
        # Weight 2x in B_j, L=2h-1.
        p = 2*h-1-j
        k = j*p//2-x
        return sum((-1)**r*den[j][k-r*p-s] for r,s in subsets[j] if k>=r*p+s)

    for j in range(2,8):
        period = 2*lcm(*range(1,j+1))
        for start in range(130,130+period):
            diffs = [[],[]]
            for h in range(start,start+(j+1)*period,period):
                center = w(h,j-1,0)
                diffs[0].append(w(h,j,(h+1)//2)-w(h,j,h)-center)
                diffs[1].append(w(h,j,h)-w(h,j,h+h//2)-center)
            for values in diffs:
                while len(values)>1:
                    assert values[0] >= 0, (j,start,values)
                    values = [v-u for u,v in zip(values,values[1:])]
                assert values == [0]
        print(f"j={j}, {2*period} diagonal polynomial checks")


if __name__ == "__main__":
    for n in range(5,9):
        concavity(n)
    diagonal()
