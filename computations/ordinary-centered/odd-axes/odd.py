"""Rational comparisons for Odd-gap.md, including the Haar estimate."""
from fractions import Fraction as Q
from math import prod, comb, factorial
from bounds import threshold


def labels(k, cap):
    if k == 0:
        yield ()
    for i in range(1, min(k,cap)+1):
        for tail in labels(k-i,i-1):
            yield (i,) + tail


def R(g,k):
    return comb(g,k)*prod(Q(2*k+t,g+1+t-k) *
                          prod(Q(t+j,g+1+t+j) for j in range(1,k))
                          for t in range(1,g-k+1))


def overlap(g, beta):
    h = g+1
    n = threshold(g)
    assert 2*n <= h*(h+1)
    full, rem = divmod(2*n,h+1)
    j = beta[0]
    H = [1]+[0]*j
    for x in [h+1]*full+[rem]:
        for i in range(1,j+1):
            H[i] += x*H[i-1]
    bound = Q((j-1)**(j-1)*H[j],2*j**j*(h-1)**(j-1)*comb(h+j-1,j))
    return bound*prod(Q(g+1+t,g+1-t) for t in beta)


def tableaux(beta):
    shape = [0]*beta[0]
    for i, length in enumerate(beta):
        for j in range(i,i+length):
            shape[i] += 1
            shape[j] += 1
    hooks = prod(row-j+sum(t>j for t in shape[i+1:])
                 for i,row in enumerate(shape) for j in range(row))
    return Q(factorial(sum(shape)),hooks)


if __name__ == '__main__':
    # Truncate the Taylor expansion from below to bound 1/e from above.
    inv_e = 1/sum(Q(1,factorial(i)) for i in range(8))
    assert Q(50,126)+R(5,3)*Q(7,8)**6+inv_e < 1
    S = lambda g: sum(R(g,k) for k in range(1,g))
    print('S7', S(7), 'S25', S(25))
    assert Q(248,1000)<S(7)<Q(249,1000)
    assert R(8,7)<Q(1,16) and S(25)<Q(1,10**9) and 53*R(26,25)<Q(1,50)
    assert (threshold(7)-1)==23 and sum(R(7,k) for k in [1,3,5])<Q(135,1000)
    assert [tableaux(beta) for beta in reversed(list(labels(6,6)))] == [462,3696,5775,462]
    print('g n maximizing_label total_bound strict_upper_bound')
    for g,limit in zip(range(9,25,2),[885,289,270,96,27,25,11,6]):
        n = threshold(g)
        assert Q(n-1,comb(g+1,2)) < Q(3,4)
        lower_groups = sum(R(g,k)*Q(g+1+k,g+1-k) for k in range(1,g,2))
        last, beta = max((overlap(g,x),x) for x in labels(g,g))
        total = lower_groups + last
        assert total < Q(limit,1000)
        print(g,n,beta,total,Q(limit,1000))
    g = 25
    h = g+1
    D6 = Q(462,factorial(12))*prod((h+i)*(h+1-i) for i in range(1,7))
    large = (2*g+1)*comb(18*g//5,6)/D6
    print('Large gap estimate at 25',large)
    assert large < Q(1,3)
