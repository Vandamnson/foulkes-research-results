"""Check the weight ledger on the potentially higher Koszul terms."""
assert __debug__


def cost(m,j,q,P,d,K,u,k,i,y):
    # Use z=m-y at the top of the last projective space.
    s = m+j
    a,b = s+u,s+k
    D = s+u+k
    z = m-y
    p = P-2*d
    e = m*(j+K-1)-P-K*j-z*(j+1)
    first = D+1-j-K-z
    last = m+1-i-K-z
    assert 0<=y<=K-2 and z<=i and last<=-i-1
    assert first>=0
    T = (u+i)*(k-i)
    w = z*(m-z)+e+(s-i)*first+i*(-last-i-1)
    if e==-1:
        return None
    loss = a*b-p-(w+T)
    rhs = (2*d+(s-y)**2+z+j*(2*K-1)
           +i*(2*u+i)-i*(2*K-3-2*y))
    assert rhs==loss
    assert i*(2*u+i)-i*(2*K-3-2*y)>=z*(m+y-2*K+3)
    if e<=-2:
        loss += 2*(e+1)
        rhs = (2*d-2*P+(s-y)**2+z-j+2*(j+1)*y+2
               +i*(2*u+i)-i*(2*K-3-2*y)+2*m*(K-2))
        assert rhs==loss
        assert z*(m+y-2*K+3)+2*m*(K-2)>=m*m-m
        assert loss>m*(m-2*q)
    return loss


def main():
    tested = negative = zero = 0
    margin = None
    for L in range(7,34):
        for q in sorted({3,(L-1)//2}):
            for m in (L,L+2):
                for j in (0,1,3,L-2,L+2):
                    for K in range(2,q+2):
                        for y in range(K-1):
                            for i in sorted({m-y,m+j}):
                                for u,k in ((0,i),(2,i+3)):
                                    for p,d in (((L-2)*q,-(L-2)),((L-2)*q,q),((L-2)*q,0)):
                                        P = p+2*d
                                        assert p+d<=m*q and P<=m*q
                                        v = cost(m,j,q,P,d,K,u,k,i,y)
                                        if v is None:
                                            zero += 1
                                            continue
                                        assert v>L*(L-2*q)
                                        slack = v-L*(L-2*q)
                                        margin = slack if margin is None else min(margin,slack)
                                        tested += 1
                                        negative += (m*(K-2)+y*(j+1)-P-K*j<=-2)
    print("weight inequalities",tested,"using first-line H1",negative)
    print("acyclic first lines",zero,"minimum excess over L(L-2q)",margin)


if __name__=="__main__":
    main()
