"""Check the finite theorem with growing parameters and its integer margins."""
from assignment import parameters, ceiling
from math import isqrt
from random import Random


def check(a, K, E, J):
    T = E//10
    assert T>=1024 and K>=1
    m0 = isqrt(T)//4
    D,R = parameters(T,K)
    assert 512*D*R <= a
    # Bit length is a strict upper bound for the natural logarithm.
    assert 32*J*J*(2*a).bit_length() <= m0
    assert 10*T<=E<=11*T and 8*(a-1-E)>=7*a
    assert D*J**2<=R and J<=m0
    assert a//4-D*D*J*(J+1)//2 >= D*R+2*D*D
    if 4*K<a:
        assert 2*(K+1)<a-J
        return
    assert 512*D*K<=a*T and K+2<=a*a
    assert a*(E+1)-2*E-2*K-5>=a+1
    assert a-J-1>E+1
    F = E//2
    assert 0<=K+1-F<=K+1-5*T
    assert 4*T*a+4*(K+1)+5*a<=E*a
    assert 2*K<4*T*a
    assert K+1-F+2*(9*T//4)+1+ceiling(T,8)<=K-2
    for u in (0,1,F//2,F-2,F-1,F,K):
        t = K+1-u
        d = E-u if u<F-1 else 1
        assert 1<=d<=t and t-d<=K+1-F
        if d>1:
            L = 1+2*u
            Q = a+1-L
            r = Q-(a-1-E)
            assert E+1+u-L==d
            assert E+1+E-L==2*d
            assert E+1+F-1-L>d
            assert 1<=r<a-J-1 and Q<=a
            assert 5*T<=d<=11*T and 2*t+d<=a*(d-1)

def run():
    for v in range(128,4098,2):
        u = v**8
        K,E,J = u**3,200*u,v+1
        a = K+1
        b,B,q = a+1,a+1+K,a-1-E
        A = a*b-B-(a-v-2)*q
        assert A>=B>=q>a//2 and all(j%2==0 for j in (A,B,q,b))
        assert E*E<K and E**3*a>=200**3*K*K
        check(a,K,E,J)
        if v in (128,1024,4096):
            print("v",v,"a",a,"E",E,"sqrt K",isqrt(K))
    print("even family members",len(range(128,4098,2)))
    # Exact equalities and both sides of ceilings over the admissible range.
    rng = Random(910)
    covered = growing = ties = 0
    for i in range(1200):
        T = rng.randrange(10**18,10**27)
        E = 10*T+i%10
        K = rng.choice([1,T, T*T-1, T*T, T*T+1,
                        T*T*rng.randrange(1,T//100000)])
        D,R = parameters(T,K)
        a = 512*D*R+rng.choice([0,0,0,1,7,T])
        J = rng.randrange(1,32)
        check(a,K,E,J)
        ties += int(a==512*D*R)
        covered += int(4*K<a)
        growing += int(4*K>=a)
    assert covered and growing and ties
    print("cover",covered,"extra row",growing,"a=512DR",ties)


if __name__=="__main__":
    run()
