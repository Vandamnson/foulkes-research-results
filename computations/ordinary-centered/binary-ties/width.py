"""Check an explicit Gaussian summand and the large second-row family."""
from pathlib import Path
from math import comb
import sys
base = Path(__file__).resolve().parents[1]
sys.path.insert(0,str(base/"binary-pairs"))
from terms import G, M, mul
assert __debug__


def rectangle():
    checked = 0
    for a in range(2,17):
        for m in range(1,a):
            for k in range(1,m+1):
                for r in range(1,a-m+1):
                    z = a-k-r+1
                    c = r*k+comb(r,2)+z
                    lower = mul(G(z,r-1),G(m-k,a-m-r+1))
                    for b in (a+1,a+2,a+4):
                        actual = M(a,b,m,r,k)
                        assert all(actual.get(c+i,0)>=x for i,x in enumerate(lower))
                        checked += 1
    print("Gaussian lower bounds",checked)


def large(N,a):
    assert a%2==0 and N>=16 and a>=100*N**2
    L,q = a//2,4*N+1
    v,r,z = N+1,N+2,N+3
    odd = list(range(4*N+1,2*N,-2))
    flat = L-2-v
    assert len(odd)==v and min(odd)==2*N+1 and flat>=1
    p = sum(odd)+flat*2*N
    assert p==2*N*(L-2)+v*v
    d = a//N
    degree = z+4*N+2*d
    B = 1+comb(z,2)+4*N+a*d
    assert degree<=a and 2*B<=L*(L-2*q)
    assert 2*B+p<=a*(a+1) and 100*q<a
    assert 2*a<B-(N-1) and 12*B<a*a
    assert len([x for x in odd if x==q])==1
    assert 2*(B+p)+(q+a+1-L)**2>(L-3)**2
    assert B<=q+a*(a+1-L)
    shift = 5*r+comb(r,2)+a-r-4
    assert shift<2*a
    assert (L-5)*(a-L-r+1)>=a*a//9
    assert shift<=B-(N-1)<=shift+(L-5)*(a-L-r+1)
    return a,L,q,B,p,degree


if __name__=="__main__":
    rectangle()
    print("N a L q B p source_degree_before_padding")
    n = 0
    for N in range(16,257):
        for a in (100*N*N,100*N*N+2,2**N):
            data = large(N,a)
            if N in (16,32,64) and a!=100*N*N+2:
                print(N,*data)
            n += 1
    print("large family parameter checks",n)
