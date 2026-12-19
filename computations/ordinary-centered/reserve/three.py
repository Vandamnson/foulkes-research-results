"""Checks for the three-box result. Complement in width b+3 and transpose."""
from collections import Counter
from itertools import combinations, permutations
from math import comb
from coefficients import sign, partitions, ordinary
from restriction import P, kernel
from random import Random


def six(a,odd):
    # For odd b the complement twist is even and omega gives an exterior
    # power. For even b it gives a symmetric power of the third exterior.
    base = a+8
    def pack(row):
        return sum(x*base**i for i,x in enumerate(row))
    M = [Counter() for _ in range(a+1)]
    M[0][0] = 1
    for triple in combinations(range(6),3):
        val = sum(base**i for i in triple)
        for k in (range(a,0,-1) if odd else range(1,a+1)):
            for key,v in M[k-1].items():
                M[k][key+val] += v
    shifts = [(tuple(i-j for j,i in enumerate(pi)),sign(pi)) for pi in permutations(range(6))]
    assert sum(M[a].values())==(comb(20,a) if odd else comb(19+a,a))
    def extract(nu):
        total = 0
        for w,e in shifts:
            wt = tuple(x+y for x,y in zip(nu,w))
            if min(wt)>=0 and max(wt)<=a:
                total += e*M[a][pack(wt)]
        return total
    return extract


def sources():
    for a,odd in [(5,False),(7,False),(9,False),(12,False),(5,True),(7,True)]:
        b = a+1 if (a+1)%2==odd else a+2
        extract = six(a,odd)
        checked = cross = nonzero = strict = 0
        for nu in partitions(3*a,6,a):
            raw = nu+(0,)*(6-len(nu))
            eps = tuple(3-sum(i<=j for j in raw) for i in range(a,0,-1))
            rho = tuple(-x for x in reversed(eps) if x<0)
            delta = tuple(x for x in eps if x>0)
            S = extract(raw)
            assert S>=0
            checked += 1
            nonzero += S>0
            if a<=7:
                tail = tuple(b+x for x in eps[1:])
                assert S==ordinary(a,b,tail)
                cross += 1
            if odd:
                continue
            u,z = rho.count(3),rho.count(1)
            bound = (u-z)//2+1 if rho==delta and u>=z else 0
            assert S<=bound
            if a>=sum(rho):
                assert S==bound
            strict += S<bound
        print('a b checked positive second-extraction strict-even-bound',a,b,checked,nonzero,cross,strict)


def test_columns(n,t,s):
    # Full column rank for a basis det(Y_I)^3, |I|=s,
    # on t independent constraints at n=s+2t. Here s=2.
    assert s==2 and n==s+2*t
    V = kernel(n,t)
    rng = Random(t)
    basis = {}
    for _ in range(comb(n,s)+5):
        y = []
        for _ in range(s):
            a = [rng.randrange(P) for _ in range(n-t)]
            y.append([sum(x*z for x,z in zip(a,v))%P for v in V])
        row = [pow(y[0][i]*y[1][j]-y[0][j]*y[1][i],3,P)
               for i,j in combinations(range(n),s)]
        for j in range(len(row)):
            k = row[j]
            if not k:
                continue
            if j not in basis:
                basis[j] = [x*pow(k,-1,P)%P for x in row]
                break
            row = [(x-k*z)%P for x,z in zip(row,basis[j])]
    print('cubes of minors n t s rank',n,t,s,len(basis))
    assert len(basis)==comb(n,s)


def partitions_in_box():
    count = 0
    for d in range(2,23):
        D = d+d%2
        for s in range(1,71):
            h = (s+D-1)//D
            pairs = [min(D,s-j*D) for j in range(h)]
            sums = []
            for k in range(s//2+1):
                left = k
                indices = []
                for u in pairs:
                    j = min(u//2,left)
                    left -= j
                    indices.extend([u-j,j])
                assert left==0 and sum(indices)==s and max(indices)<=D
                sums.append(sum(x*x for x in indices))
            assert all(x>y for x,y in zip(sums,sums[1:]))
            count += 1
    print('two-colour constructions',count)


if __name__=='__main__':
    assert __debug__
    for t in (3,4,6,8):
        test_columns(2+2*t,t,2)
    partitions_in_box()
    sources()
