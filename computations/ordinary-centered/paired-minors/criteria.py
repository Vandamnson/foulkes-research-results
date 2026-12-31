"""Evaluate (D), (C) and (B) with integer arithmetic in Proof.md."""
from collections import Counter
from functools import cache


def ceildiv(n,d):
    return -((-n)//d)


def dense(g,m):
    return 2*g-m-5>=1+(m-1).bit_length()


@cache
def code_length(m):
    return min(l+2*ceildiv(m//2,l)
               for l in range(2,m//2+1) if (m-1)%l)


def cyclic(g,m):
    u = code_length(m)
    L = g-u
    H = (2*m-g)//(m-g+1)
    N = m-max(H-1,0)
    if H>3 or L<max(3,2*H-1) or N-u<L+2 or 2*(m-u)<g:
        return False
    for h in range(H+1):
        if 2*m-g-h*(m-g+1)>(m-g)*(L+1 if h==0 else L+2-2*h):
            return False
    for k in range(L,g+1):
        bound = max(L*(N-u),L*N-k*(g-k) if k>=u else 0)
        if bound<k*(L+2):
            return False
    return True


def blocks(g,m,J):
    d,a,p = g+2,2*m-g,(g-1)//2
    s = J*p
    q,K = m//s,ceildiv(m,s)
    A = max(0,(p-1).bit_length()+2-J)
    A += J*A%2
    c,k = J*(J-1)+J*A//2,2*(J-1)+A
    C = c*K
    if q<2 or s<=g or C>m+1:
        return False
    e = 1+a//(m+2-C)
    if e>s-2*p:
        return False
    B = min(c,k+ceildiv(3*c+e-1,s-2*p-e+1))
    T = a//(2*s+1-g)
    Q = ((m-T)//s)*s if T else m
    if Q<s or 4*Q+4-g<=2*m:
        return False
    R = (a+g*T)//2 if T else 0
    W = 2*ceildiv(R,Q)
    c0 = 2 if J==3 else 4
    F = d-B-ceildiv(B,q)-W
    return ((d+c-k)*K<=m+1 and d*q-B*K>=ceildiv(a,s-g)+c0
            and F>=0 and (Q//s)*(F//2)>=ceildiv(a,2*s-g))


def verify_distances(m):
    # One generator for every cyclic length used in the finite check.
    u = code_length(m)
    l = next(x for x in range(2,m//2+1)
             if (m-1)%x and x+2*ceildiv(m//2,x)==u)
    w = ceildiv(m//2,l)
    plus = list(range(l))+[j*l for j in range(1,w+1)]
    minus = [m-j*l+l-1 for j in range(1,w+1)]
    assert len(set(plus+minus))==u and all(0<=x<m for x in plus+minus)
    for i in range(1,m//2+1):
        t = ceildiv(i,l)*l
        assert t-i in range(l) and t in plus
        assert (l-1-t+i) in range(l) and m-t+l-1 in minus


if __name__=='__main__':
    checked = Counter()
    sizes = set()
    for g in range(23,257,2):
        for m in range(g+1,30*((g-1)//2)):
            if dense(g,m):
                checked['dense'] += 1
            elif cyclic(g,m):
                checked['cyclic'] += 1
                sizes.add(m)
            elif blocks(g,m,3):
                checked['3 groups'] += 1
            elif blocks(g,m,4):
                checked['4 groups'] += 1
            else:
                raise AssertionError((g,m))
    for m in sorted(sizes):
        verify_distances(m)
    print('coverage',dict(sorted(checked.items())),'total',sum(checked.values()))
    print('cyclic sizes checked',len(sizes))
