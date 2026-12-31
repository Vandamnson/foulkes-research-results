"""Rational overlap estimates for g=7 and h=8. Use only strict labels."""
from fractions import Fraction as Q
from math import comb, prod


def strict(k, top):
    if not k:
        yield ()
    for j in range(min(k,top), 0, -1):
        for tail in strict(k-j, j-1):
            yield (j,) + tail


def degree_list(alpha, h):
    d = [0]*h
    for i, size in enumerate(alpha):
        for j in range(i, i+size):
            d[i] += 1
            d[j] += 1
    assert sum(d)==2*sum(alpha)
    return d


def dimension(beta, g):
    theta = degree_list(beta, g)
    return prod(Q(theta[i]-theta[j]+j-i, j-i)
                for i in range(g) for j in range(i+1, g))


def haar(beta, alpha):
    g, h = 7, 8
    j = beta[0]
    H = [1]+[0]*j
    for x in degree_list(alpha, h):
        for i in range(1, j+1):
            H[i] += x*H[i-1]
    value = Q((j-1)**(j-1)*H[j], 2*j**j*(h-1)**(j-1)*comb(h+j-1,j))
    return value * dimension(beta,h)/dimension(beta,g)


if __name__ == '__main__':
    g = 7
    N = 20
    old = sum(comb(g,k)*Q(g+1+k,g+1-k)
              * prod(Q(2*k+t,g+1+t-k) *
                     prod(Q(t+j,g+1+t+j) for j in range(1,k))
                     for t in range(1,g-k+1))
              for k in (1,3,5))
    assert old < Q(224,1000)
    print('Earlier negative groups', old)
    shapes = [(8,)+tail for a in range(10, N+1, 2) for tail in strict(a-8,7)]
    print('Admissible strict labels', len(shapes))
    best = 0
    for beta in strict(7,7):
        # (4) at l=g is used in its exact form, with the fixed type beta.
        trace = Q(comb(N,g))/dimension(beta,g)
        moment = max(haar(beta, alpha) for alpha in shapes)
        value = min(trace,moment)
        assert value < Q(56,100)
        print('beta',beta,'trace',trace,'Haar',moment,'used',value)
        best = max(best, value)
    print('Total upper bound', old + best)
    assert old + best < Q(784,1000)
