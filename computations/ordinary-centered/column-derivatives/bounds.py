"""Check the inequalities for the two cutoffs and the binary input."""
from math import gcd
from functools import reduce


def verify(g,s,p,b,delta):
    d=s+s%2
    K=b-d
    m=b+g-delta
    N=K-m//2
    assert not b%2 and not K%2
    assert K>=12 and N>=max(5,p+2)
    assert m<2*(K-p) and K>=g+2 and K>=2*p
    assert m-1<2*K-p-2
    assert K-1>=g and g<b-1
    return K,N,2*(K-p)-m


def limits():
    number=0
    least=[10**6]*3
    for g in range(1,301):
        for s in range(1,g+1):
            for p in {1+(g-1)//s,g-s+1}:
                # For fixed s and g, the cutoffs depend monotonically on p.
                d=s+s%2
                cutoff=g+2*d+2*max(5,p+2)-1
                uniform=3*g+10+g%2
                assert cutoff<=uniform
                for b in {cutoff+cutoff%2,uniform}:
                    for delta in (0,1):
                        v=verify(g,s,p,b,delta)
                        least=[min(x,y) for x,y in zip(v,least)]
                        number+=1
    print('parameter tests through g=300',number,'minimum K N degree slack',least)


def binary():
    cases=0
    for K in range(12,202,2):
        for N in range(5,K//2):
            x,y=divmod(K,N)
            a=[x]*(N-y)+[x+1]*y
            if min(y,N-y)<2:
                z=max(set(a),key=a.count)
                a.remove(z)
                a.remove(z)
                a.extend([z-1,z+1])
            M=max(a)
            assert sum(a)==K and len(a)==N and 2*sum(sorted(a)[-2:])<=K
            assert 4*M<=K or (K,N)==(14,5)
            assert M>=3 and min(a)>=max(1,M-2)
            for i in range(N):assert reduce(gcd,a[:i]+a[i+1:])==1
            cases+=1
            if K<24:print('K N',K,N,'first list',sorted(a))
    print('adjusted lists through 200',cases)


def transfers():
    count=0
    for b in range(14,1002,2):
        for j in range(1,b-1):
            assert (b-2)//j<=max(2,b-2*j)
            count+=1
    print('transfer inequalities through 1000',count)


if __name__=='__main__':
    limits()
    binary()
    transfers()


def family():
    P=[1]+[0]*3000
    for h in range(2,len(P)):
        for j in range(h,len(P)):P[j]+=P[j-h]
    for s in (4,6,10,20,50):
        b=(s+2)**2
        g=s*s
        assert g+2*s+2*max(5,s+2)-1==b-1
        a=b-1
        assert 2*b+g+b*(a-s-2)+(b-s)*s==a*b
        assert s+2<=a and b-s<=a
        verify(g,s,s,b,0)
        print('s b g',s,b,g,'one-row source lower bound',P[b-s])


if __name__=='__main__':family()
