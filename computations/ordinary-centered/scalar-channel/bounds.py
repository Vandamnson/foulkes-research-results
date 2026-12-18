"""Exact integer certificates for sampled parameter bounds. No logarithmic rounding."""

from fractions import Fraction as F

def app(a):
    # Worst endpoints of the small-row assumptions.
    J=a//(1<<22)
    w=a//8
    H=a//100
    E=H+2-(H%2)
    assert E%2==0 and H<E<=H+2
    v=3*J+8
    assert v+64<=H
    assert a//3-2*E-w-1-v>=a//7+1 and J+2<=2*E
    assert 7*(64*v+527*(a//(1<<16)+1))<a
    assert a>1<<496
    for width in (0,1,w):
        s=a+1-width-4
        L=a-width-1
        assert J+2<L and J+s<=2*L
        assert s-2-(J+2)>a//3 and a//2+J<s
        assert a//2-width-1>=a//3+1
    assert 2*(a+J)+a*w<a*a

def check(log,k,G):
    a=1<<log
    lo=lambda i,j:1<<(log*i//j)
    hi=lambda i,j:1<<((log*i+j-1)//j)
    assert log>=4600 and (1<<20)*k*k<=G<=lo(7,1000)
    assert k<=lo(1,1000) and log+2<=lo(5,1000)
    # Use the lower bound on the last retained row.
    m=lo(99,100)
    H=lo(3,4)
    assert H==hi(3,4)
    q=lo(3,10)
    assert q==hi(3,10)
    C=128*k
    A=H//(2*C)
    assert 2*(k+1)*G+8*a<a*G
    assert 2*G*((k+1)*(H+2)+1)<=m
    assert F(4*(G+1),G)+F(1,2)<=5
    assert C*A+C+2<H and A>8*k
    hmax=8*k*C*hi(1,4)
    assert hmax<=lo(255,1000) and 2*k*a<=(A+1)*hmax
    assert hmax<=q and q+k<3*a//4
    assert (k*hmax+20*k*k)*(log+2)<=k*q
    assert 2*k*k*(log+2)<=k*q
    D=3*k*k*hi(7,8)
    assert 2*k*k*a+2*k**3*H*a<9*k**4*lo(7,4)
    assert 3*k*D<=lo(9,10) and hi(9,10)*G<=m
    assert 2*hi(2,3)<H
    assert lo(2,3)//(2*q)>3*k*hi(1,3)
    P=2*hi(2,3)*q
    assert P*G<m
    assert q>=100*k and lo(2,3)>=(k-1)*hi(65,100)
    assert 65*(k-1)*(q-1)*log>=100*(16*k*q+2*k*k*(log+2))
    delta=F(1,2048*k*k)
    assert delta*G>=512
    assert F(5,G)+F(1,16)<(1-delta)/8
    r=(16*a+G-1)//G
    assert (P+2*r)*G<=35*a
    assert delta*m>=5*F(m,G)+D+P
    assert delta*a/8>=25*F(a,G)+D+P+2*r
    assert (2*k*D+P)*G<=2*a
    assert 12*a<G*r and q>(k-1)*k*(k+1) and 20*a>G*k**3
    assert 4*k*q>=log

if __name__=='__main__':
    count=0
    print('log2(a) ranks-tested largest-rank')
    for log in (4600,5000,6000,9000,12000,18000,24000):
        app(1<<log)
        maxk=1<<(log//1000)
        ranks=sorted(set(range(2,min(maxk,25)+1))|{maxk//2,maxk-1,maxk})
        for k in ranks:
            for G in {2**20*k*k,1<<(7*log//1000)}:
                check(log,k,G)
                count+=1
        print(log,len(ranks),maxk)
    print('joint inequalities',count)
    drops=0
    # Test the exact integer threshold, including non-dyadic G.
    for K in range(2,35):
        G=2**20*K*K
        a=(2*G)**(100*K)
        assert a>=2**4600 and a>=K**1000 and a>=G**200
        assert a//8*(4**(K-1))>=a//2
        for k in range(2,K+1):
            m=a*4**(k-2)//(8*G**(k-2))
            assert m*(2*G)**K>=a and G>=2**20*k*k
            drops+=1
    print('first-drop parameter pairs',drops)
    print('small-row endpoint checks',7)
