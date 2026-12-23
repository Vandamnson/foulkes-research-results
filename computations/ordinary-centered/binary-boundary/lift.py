"""Check alternating lifts and actual Koszul ranks for binary jet modules."""
from collections import Counter, defaultdict
from functools import cache
from itertools import combinations
from math import comb, factorial
from pathlib import Path
import sys

base = Path(__file__).resolve().parents[1]
sys.path.insert(0,str(base/"binary-syzygies"))
from relations import rank

assert __debug__


def fall(n,r):
    return factorial(n)//factorial(n-r) if n>=r else 0


@cache
def tv(D,c,x,y,e):
    # Order-e transvectant of monomials indexed by second exponents x,y.
    return sum((-1)**i*comb(e,i)*fall(D-x,e-i)*fall(x,i)
               *fall(c-y,i)*fall(y,e-i) for i in range(e+1))


def witness(D,c,e,l):
    # Expand [X,Y]^e [X,Z]^l and its exchange and project at every r<=e.
    scale = sum((-1)**i*comb(e,i)*tv(D,c,i,e-i,e) for i in range(e+1))
    assert scale
    out = Counter()
    for i in range(e+1):
        for j in range(l+1):
            x,y,z = i+j,e-i,l-j
            val = (-1)**x*comb(e,i)*comb(l,j)
            for r in range(e+1):
                out[r,z] += val*tv(D,c,x,y,r)
                out[r,y] -= val*tv(D,c,x,z,r)
    expected = Counter({(e,l-j):scale*(-1)**j*comb(l,j) for j in range(l+1)})
    assert {k:v for k,v in out.items() if v} == expected


def jet(q,c):
    # One generator U_D at m and its products with one free site modulo
    # [X,Y]^(q-1). Higher products are set to zero. The first projection
    # keeps the successive transvectants of orders 0 through q-2.
    m = 2*q+1
    p = (m-2)*q
    D = m*c-p
    assert D>=c+q
    rows = defaultdict(list)
    for y,z in combinations(range(c+1),2):
        for x in range(D+1):
            col = {}
            for d in range(q-1):
                for j,v in ((z,tv(D,c,x,y,d)), (y,-tv(D,c,x,z,d))):
                    if v:
                        col[d,j] = v
            rows[x+y+z].append(col)
    mult = {}
    for w in range((D+2*c)//2+1):
        mult[w] = rank(rows[w])
    # Multiplicities of the quotient by the computed image of d_2.
    quotient = Counter()
    for d in range(q-1):
        for l in range(c+1):
            quotient[d+l] += 1
    for w,v in mult.items():
        quotient[w] -= v-mult.get(w-1,0)
    assert min(quotient.values())>=0
    # In this model the quotient is symmetric in two free arguments
    # after truncating both at order q-1 relative to the cluster.
    expected = Counter(i+j for i in range(q-1) for j in range(i,q-1))
    clean = {k:v for k,v in quotient.items() if v}
    assert clean==expected and max(clean)<=2*q-2
    return clean,sum(mult.values()),sum(map(len,rows.values()))


def main():
    lifts = tests = matrix_rank = columns = 0
    for q in range(3,10):
        for c in range(2*q-2,2*q+4):
            D = (2*q+1)*c-(2*q-1)*q
            for e in range(q-1):
                for l in range(q+1,c+1):
                    witness(D,c,e,l)
                    lifts += 1
    for q in range(3,7):
        previous = None
        for c in range(2*q-2,2*q+1):
            ans,ran,cols = jet(q,c)
            if previous is not None:
                assert ans==previous
            previous = ans
            matrix_rank += ran
            columns += cols
            tests += 1
        print("q",q,"first relation multiplicities",sorted(previous.items()))
    print("alternating lifts at every lower or equal offset",lifts)
    print("jet modules with ranks checked through the middle weight",tests)
    print("total columns through the middle",columns)
    print("sum of exact ranks",matrix_rank)


if __name__ == "__main__":
    main()
