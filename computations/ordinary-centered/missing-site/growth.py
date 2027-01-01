"""Reproduction checks for Scalar.md. Standard library only."""
from collections import Counter
from fractions import Fraction as F
from functools import lru_cache
from math import factorial


def diagrams(n, ceiling=None):
    if n == 0:
        yield ()
        return
    for first in range(min(n, ceiling if ceiling else n), 0, -1):
        for rest in diagrams(n-first, first):
            yield (first,)+rest


def corners(shape):
    for row, line in enumerate(shape):
        if row+1 < len(shape) and shape[row+1] == line:
            continue
        smaller = list(shape)
        smaller[row] -= 1
        if not smaller[-1]:
            smaller.pop()
        yield (row, line-1), tuple(smaller)


@lru_cache(None)
def tableaux(shape):
    if not shape:
        return ((),)
    return tuple(old+(corner,) for corner,smaller in corners(shape)
                 for old in tableaux(smaller))


def des(T):
    return {i for i in range(1,len(T)) if T[i][0]>T[i-1][0]}


def slide(hole,T):
    positions = {cell:i+1 for i,cell in enumerate(T)}
    while hole != (0,0):
        i,j = hole
        a,b = (i-1,j),(i,j-1)
        other = max((a,b),key=lambda p:positions.get(p,-1))
        positions[hole] = positions.pop(other)
        hole = other
    positions[(0,0)] = 0
    return tuple(sorted(positions, key=positions.get))


def check_tableaux():
    count = 0
    for n in range(1,12):
        for shape in diagrams(n):
            found = set()
            for hole, smaller in corners(shape):
                for T in tableaux(smaller):
                    R = slide(hole,T)
                    assert R not in found
                    assert des(R)-{1} == {i+1 for i in des(T)}
                    assert sum(des(R)) <= sum(des(T))+len(des(T))+1
                    found.add(R)
            assert found == set(tableaux(shape))
            count += len(found)
    print("slides checked",count)


def semistandard_counter(shape,M):
    A = [(i,j) for i,w in enumerate(shape) for j in range(w)]
    D = {}
    cnt = Counter()
    def visit(s,cost):
        if s == len(A):
            cnt[cost] += 1
            return
        i,j = A[s]
        lo = max(D.get((i,j-1),0),1+D.get((i-1,j),-1))
        for x in range(lo,M+1):
            D[i,j] = x
            visit(s+1,cost+x)
    visit(0,0)
    return cnt


def check_counts():
    count=0
    for n in range(1,9):
        M = 5
        for shape in diagrams(n):
            counts = semistandard_counter(shape,M)
            # Terms of weight at most M are unaffected by the entry cutoff.
            p = [1]+[0]*M
            for d in range(1,n+1):
                for j in range(d,M+1):
                    p[j] += p[j-d]
            pred = [0]*(M+1)
            for T in tableaux(shape):
                maj=sum(des(T))
                for j in range(maj,M+1):
                    pred[j] += p[j-maj]
            assert all(pred[j] == counts[j] for j in range(M+1))
            count += 1
    print("semistandard shapes checked",count)


def parts(n,ceil=None):
    if n == 0:
        yield ()
        return
    for a in range(min(n,ceil if ceil else n),1,-1):
        for rem in parts(n-a,a):
            yield (a,)+rem


def check_padding():
    checked = set()
    for m in range(41):
        for p in parts(m):
            a,b,*rest = p+(2,2)
            u = (a+b)//2+1
            odd = (a+b)%2
            filler = (2,2) if odd else (3,)
            q = tuple(sorted(rest+[u,u]+list(filler),reverse=True))
            assert q[0]==q[1] and q[-1]>=2 and sum(q)==m+9
            key = q,b,odd
            assert key not in checked
            checked.add(key)
            back = list(q[2:])
            for x in filler:
                back.remove(x)
            back.extend((2*(q[0]-1)+odd-b,b))
            back.remove(2)
            back.remove(2)
            assert tuple(sorted(back,reverse=True)) == p
    print("padding inputs checked",len(checked))


def series(kinds,B):
    coeff = [1]+[0]*B
    for d in kinds:
        for i in range(d,B+1):
            coeff[i] += coeff[i-d]
    return coeff


def multiply(lhs,rhs,B):
    return [sum(lhs[k]*rhs[i-k] for k in range(i+1)) for i in range(B+1)]


def check_low_factors():
    B = 90
    Q = series(range(2,B+1),B)
    for c in range(2,21):
        direct = series(list(range(1,B+1))+list(range(1,c+2))+[1],B)
        retained = series(range(2,c),B)
        A = multiply(retained,Q,B)
        extra = series([1,1,1,c,c+1],B)
        assert direct == multiply(A,extra,B)
    print("ordinary-pair factorizations checked for 2 <= c <= 20 through degree",B)


def exp_lower(v):
    assert v>0
    return sum(v**i/factorial(i) for i in range(100))


def check_numbers():
    # All bounds are rational. Use a finite positive Taylor sum below exp(v),
    # 1-x below exp(-x), and sqrt(2) < 1.415.
    L,w=19,512
    base=F(1003,1000)
    lo=F(39,40)
    integral=F(41,40)*lo-F(279,40)/exp_lower(F(239,40))
    assert integral>F(98,100)
    assert sum(F(1,m*m) for m in range(1,11))>F(154,100)
    assert lo*F(154,100)*F(98,100)/F(144,100)>1+F(1,w*w)
    assert exp_lower(F(6,5))>3
    assert 1+F(5*w,12)<=F(42*w,100)
    assert F(601,100)+F(6,5)*(F(1415,1000)+F(2,w))<8
    def scaled(a,b):
        # Upper bound for 2^(a/2) times exp(-b).
        return 2**(a//2)*(F(1415,1000) if a%2 else 1)/exp_lower(F(b,100))
    high=F(127,100)*scaled(2*L,120*L-800)+F(201,100)*scaled(3*L,420*L-800)
    large=54*base**3*scaled(5*L,240*L-601)
    middle=18*base**5*scaled(7*L,360*L-601)
    tiny=36*base**4*scaled(8*L,360*L-604)
    assert F(1188,1000)*w-F(601,100)>600 and exp_lower(F(6))>400
    omitted=F(6*2**(w+8*L),400**100)
    assert high<F(26,100) and max(large,middle,tiny,omitted)<F(1,10)
    print("integral lower bound exceeds .98")
    print("high ratio below .26, lower-support ratios each below .1")


if __name__=="__main__":
    assert __debug__
    check_tableaux()
    check_counts()
    check_padding()
    check_low_factors()
    check_numbers()
