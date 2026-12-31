"""Direct checks of the formulas on integral powers of two at large scales."""
from fractions import Fraction as F
from math import ceil

def check(z):
    assert z%6==0
    X=2**z
    H=F(2**(z//6),2**60*z**3)
    U=2**18*H*z*z
    C=2**30*2**(z//3)*z
    assert C>=2**113*U**2*z**3
    assert H<=U and U**6<=X
    assert C*4096*U==2**(z//2)
    P=ceil(2**14*H*z)
    s=int(H)
    M=z*P+s
    tests=0
    for m in (M,M+P-1):
        h=m+3*s+3
        n=21*m//10
        low=z*P-s
        assert h-low<=2*m//z
        assert h*1000<=1001*m and h<=n<=U
        assert n<=3*low and low<=m
        assert 32*(m-7)>=(5+2+1+1)*m
        r=n-m
        for Y in (1000*z,r-1):
            k=Y//500
            Q=m//200-k+1
            e=1+2*s//k
            D=Q*200*(2**32)*e
            E=2*(31*(n-1)-36)
            assert 1000*k>=Y and k>=z
            assert Q*400>=m
            assert (Q+k-1)*200<=m
            assert Y*D<=2**43*n*n and D+n*E<=2**44*n*n
            assert C>=8*z*(2*m*s+2*Y*(max(D,E)+2))
            assert 32*r*Y*z*(D+n*E)*100*z<=m*k*C
            tests+=1
    print("log2 X",z,"magnitude of m in bits",m.bit_length(),"endpoint checks",tests)

if __name__=="__main__":
    for z in (40002,45000,60000):
        check(z)
