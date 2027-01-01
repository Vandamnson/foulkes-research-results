"""Finite interpolation, dimension and family checks for Small.md and Proof.md."""
from decimal import Decimal, localcontext, ROUND_CEILING
from itertools import combinations, permutations
from fractions import Fraction as Q
from math import prod
from random import Random


def determinant(M):
    if not M:
        return 1
    return sum((-1)**j*x*determinant([r[:j]+r[j+1:] for r in M[1:]])
               for j,x in enumerate(M[0]))


def interp():
    # Evaluate block-orbit tests on integer matrices. No division is
    # needed for a rank witness since we allow non-normalized diagonal.
    rng = Random(778792)
    count = matrices = 0
    for b in range(2,6):
        n = b+2
        rows = [[rng.randrange(-13,14) for j in range(n)] for _ in range(n)]
        for h in range(1,n):
            data = []
            for I in combinations(range(n),h):
                d = determinant([[r[i] for i in I] for r in rows[:h]])
                data.append((I,d*d))
            p = sum(t for I,t in data)
            vals = [sum(t for I,t in data if i in I) for i in range(n)]
            assert p>0 and len(set(vals[:b]))==b
            # Each Lagrange polynomial uses b-1 factors of P_i-cP.
            # For a row with b such polynomials use an extra P^b.
            table = [[prod(vals[i]-vals[l] for l in range(b) if l!=j)
                      for i in range(b)] for j in range(b)]
            orbit = list(permutations(range(b)))
            for pi in orbit:
                total = 0
                for sigma in orbit:
                    value = p**b*prod(table[j][i] for j,i in zip(pi,sigma))
                    assert bool(value)==(pi==sigma)
                    sign = (-1)**sum(x>y for j,x in enumerate(sigma) for y in sigma[j+1:])
                    total += sign*value
                    count += 1
                assert total!=0
            assert b*(b-1)+b==b**2
            matrices += 1
    print("Permutation evaluation matrices and exact entries",matrices,count)


def dim(lam):
    return prod(Q(x-y+j-i,j-i) for i,x in enumerate(lam)
                for j,y in enumerate(lam) if i<j)


def ratios():
    cases = 0
    for n in range(5,13):
        for b in range(2,min(n,7)):
            for h in range(1,n):
                q = 10**6
                a = q+1000
                beta = (q,)*h+tuple(10*(n-i) for i in range(h,n))
                new = tuple(x-(2*b*b if i<h else 0) for i,x in enumerate(beta))
                L = max(1,h-1)
                u = n-1
                assert beta[L+1]<=q-a//2
                assert dim(beta)<2*dim(new)
                assert dim(beta)>=dim(beta[1:])*(1+Q(a,2*u))**(u-L)
                cases += 1
    print("Weyl gain and loss for a removed rectangle",cases)


def example():
    count = 0
    # Decimal functions only choose integer parameters.
    with localcontext() as ctx:
        ctx.prec = 150
        for j in (32,40,64,85,160,240,360):
            a = 2**j+1
            b = a+1
            x = Decimal(a).ln()
            D = 2*int((x*x/2).to_integral_value(rounding=ROUND_CEILING))
            assert D-2<x*x<=D
            q = a-1-D
            A = a*b-2*a-(a-2)*q
            assert A>=2*a>=q>0 and A%2==q%2==b%2==0
            count += 1
            for r in (0,a,int(x*a)):
                B = 2*a-2+(a-3)*D//2-2*r
                q,v,w = a-1+4*r,a+1-D,a-1-D
                assert sum((2*B,q,v,(a-4)*w))==a*b
                assert B>=q>=v>=w>0 and all(z%2==0 for z in (B,q,v,w,b))
                assert q+v-2*w==D+2+4*r
                count += 1
    print("Examples with even parts, dominance and prescribed size",count)


if __name__=="__main__":
    interp()
    ratios()
    example()
