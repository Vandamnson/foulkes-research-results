"""Weighted traces before and after conjugating the moved pairs, in the hook model."""
from math import prod
from fractions import Fraction as Q
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent.parent/'rectangular-labels'))
from cycle import alpha
assert __debug__


def test(N,m,c,j):
    # det^c tensor S_(m-1,1) = det^c tensor (V tensor Sym^(m-1) - Sym^m)
    M=N-2*j
    weights={}
    diag={}
    actual={}
    for marked in (True,False):
        sign=1 if marked else -1
        for v in alpha(m-int(marked),N):
            for mark in range(N if marked else 1):
                w=tuple(x+c+int(marked and i==mark) for i,x in enumerate(v))
                def add(d,z): d[w]=d.get(w,0)+z
                add(weights,sign)
                # In an eigenbasis the last j letters of each sign form the moved block.
                add(diag,sign*(-1)**sum(w[N-j:]))
                if (not marked or mark<M) and all(v[M+t]==v[N-j+t] for t in range(j)):
                    add(actual,sign*(-1)**(c*j))
    assert all(u>=0 for u in weights.values())
    assert sum(diag.values())==sum(actual.values())
    n=N+3
    # A rational diagonal surrogate for the clipped exponential. It also
    # detects why it matters when we restore the last 2j weight factors.
    def W(w):
        d=5*n
        a=m+N*c
        v=[min((n*x-a)**2,abs(n*x-a)*d) for x in w]
        return Q(d*d,d*d+sum(v))
    def trace(A,k):
        return sum(x*W(w[:k]) for w,x in A.items())
    assert trace(actual,M)==trace(diag,M)
    cost=sum(x*abs(W(w)-W(w[:M])) for w,x in weights.items())
    assert abs(trace(actual,N)-trace(diag,M))<=cost
    assert all(abs(actual.get(w,0))<=x for w,x in weights.items())
    return int(trace(actual,N)!=trace(diag,N)),int(trace(actual,N)!=trace(diag,M))


def main():
    tests=conjugation=omission=0
    for N in range(2,8):
        for m in range(2,7):
            for c in (0,1,3):
                for j in range(1,N//2+1):
                    a,b=test(N,m,c,j)
                    tests+=1
                    conjugation+=a
                    omission+=b
    assert conjugation>0 and omission>0
    print('Hook weighted trace identities and norm bounds:',tests)
    print('Using all eigenbasis weights changes',conjugation,'traces.')
    print('Omitting the moved coordinates entirely changes',omission,'traces.')


if __name__=='__main__':
    main()

