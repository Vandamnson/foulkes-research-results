"""Finite cross-checks of the Wronskian middle maps and their characters."""
from itertools import combinations
from math import comb,isqrt
from check_three_height_one import G, mul, plus, neg, genuine, bracket as b


def middle(t,prime=1009):
    assert all(prime%i for i in range(2,isqrt(prime)+1))
    assert prime>t
    n=2*t-1
    pivots={}
    # In the ordinary monomial basis indexed by Y-exponent,
    # T(e_i,e_j) = t(j-i) e_(i+j-1). Use the insertion formula.
    for I in combinations(range(n),t):
        for i in range(t+1):
            col={}
            for a,m in enumerate(I):
                j=m+1-i
                if 0<=j<=t and i!=j:
                    col[I[:a]+I[a+1:],j]=(-1)**a*t*(j-i)%prime
            while col:
                p=min(col)
                v=col[p]
                if p not in pivots:
                    inv=pow(v,-1,prime)
                    pivots[p]={k:x*inv%prime for k,x in col.items()}
                    break
                for k,z in pivots[p].items():
                    c=(col.get(k,0)-v*z)%prime
                    if c:col[k]=c
                    else:col.pop(k,None)
            else:raise ArithmeticError((t,I,i))
    assert len(pivots)==(t+1)*comb(n,t)
    return len(pivots)


def run():
    if not __debug__:raise RuntimeError('Assertions required')
    for t in range(1,7):
        print('t',t,'full middle rank modulo 1009',middle(t))
    count=0
    for t in range(1,34):
        n=2*t-1
        for k in range(t):
            h=plus(G(n,k+1),neg(G(n,k)))
            assert mul(b(t),h)==mul(b(t-k-1),G(n+1,k+1))
            assert genuine(mul(b(t+1),h))
            count+=1
    print(count,'adjacent identities and second multipliers verified')


if __name__=='__main__':run()
