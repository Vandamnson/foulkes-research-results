"""Binary exterior transfers, including the omitted-donation sum in Section 7."""
from math import factorial
from itertools import combinations_with_replacement


def multiply(P,z):
    Q=[0]*(len(P)+1)
    for i,c in enumerate(P):
        Q[i+1]+=c*z[1]
        Q[i]-=c*z[0]
    return Q


def directional(P,z):
    return [(i+1)*z[0]*P[i+1]+(len(P)-i-1)*z[1]*P[i] for i in range(len(P)-1)]


def value(Z,y,e,drop=False):
    # W=(X,Y), ell(W)=X. Index by X exponent.
    def term(others,point):
        P=[0]*(2-e)+[1]
        for z in others:
            P=multiply(P,z)
        if drop:
            P=multiply(P,y)
        for z in others:
            P=directional(P,z)
        return sum(c*point[0]**i*point[1]**(len(P)-i-1) for i,c in enumerate(P))
    if not drop:
        return term(Z,y)
    return sum(term(Z[:i]+Z[i+1:],z) for i,z in enumerate(Z))


if __name__=='__main__':
    U=((1,0),(0,1),(1,1))
    for d in range(2,14,2):
        others=U[:1]*(d//2)+U[1:2]*(d//2)
        # With matching counts of e1,e2 all d differentials can hit.
        a=value(others,U[0],2)
        b=value(others,U[0],1)
        h=d//2
        assert a==(-1)**h*factorial(h)**2 and b==(h+1)*a
        tests=0
        for Z in combinations_with_replacement(U,d):
            for y in U[:2]:
                assert value(Z,y,1,True)==0
                tests+=1
        print('d =',d,'excess-two value',a,'excess-one value',b,'zero exterior sums',tests)
