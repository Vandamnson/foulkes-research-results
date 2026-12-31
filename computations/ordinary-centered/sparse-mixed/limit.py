"""Checks of the sparse Pieri-to-torus estimates at L=2000.

Use Z rank one, Y rank two. Restrict original low source labels rho to
length two (gap one) or one (gap two). This tests the change in alphabet
rank when splitting off the extra letter in §3, including strict bounds.
The common factor h_D(Y) is omitted from both sides. Test algebra of the
low labels only, without requiring a global Foulkes profile.
"""
from collections import Counter, defaultdict
from functools import cache
from itertools import combinations_with_replacement

L = 2000
a = 10**12
c = a+2


def sym_power(basis, count):
    ans = Counter()
    for terms in combinations_with_replacement(basis,count):
        ans[tuple(map(sum,zip(*terms)))] += 1
    return ans


def multiply(A,B):
    ans = Counter()
    for (u,h,t,q),n in A.items():
        for (U,H,T,Q),m in B.items():
            ans[u+U,h+H,t+T,q+Q] += n*m
    return ans


@cache
def factors(g,ordinary,l,binary):
    base = {(0,0,0,0):1}
    if l:
        assert g==1
        basis = [(u,0,t,3-u if binary else 0)
                 for u in (range(3) if binary else (2,)) for t in (0,1)]
        base = sym_power(basis,l)
    for i,count in sorted(Counter(ordinary).items()):
        j = i-2+g
        if binary:
            basis = [(u,h,t,0) for u in range(i+1) for h in range(u-i,i-u+1,2)
                     for t in range(j+1)]
        else:
            basis = [(u,0,t,0) for u in (range(i+1) if g==1 else (i,))
                     for t in range(j+1)]
        base = multiply(base,sym_power(basis,count))
    y_degree = l + sum(i-2+g for i in ordinary)
    coeff = Counter()
    for (u,h,t,q),m in base.items():
        if 2*t>=y_degree:
            coeff[u,h,t,q] = m - base.get((u,h,t+1,q),0)
            assert coeff[u,h,t,q] >= 0
    return +coeff


def direct(g,ordinary,l,J,r):
    # Compute (1) on low labels with first part <= c by horizontal strips.
    M = c-r
    D = J+sum(ordinary)
    e = a-1-r-l-len(ordinary)
    out = Counter()
    for (u,_,y,_),count in factors(g,ordinary,l,False).items():
        if g==1:
            # rho = (e+2*l+D-u-U,u+U), U the Z contribution from h_J(1+Z).
            lo = max(0, e+2*l+D-u-c)
            for U in range(lo,J+1):
                v = u+U
                rho1 = e+2*l+D-v
                assert rho1>=v
                # eta1>=rho1>=eta2>=v>=eta3, eta1 <= c.
                for eta1 in range(max(M,rho1),c+1):
                    for eta3 in range(max(0,M+v-eta1),v+1):
                        eta2 = M+rho1+v-eta1-eta3
                        assert v<=eta2<=rho1
                        out[eta1,eta2,eta3,y] += count
        else:
            # rho=(D), theta=(M+h,D-h).
            assert u+J == D
            for h in range(min(r,D)+1):
                for eta1 in range(M+h,c+1):
                    for eta3 in range(max(0,M+D-h-eta1),D-h+1):
                        eta2 = 2*M+D-eta1-eta3
                        assert D-h<=eta2<=M+h
                        out[eta1,eta2,eta3,y] += count
    return out


def two_weights(s,t,w):
    # Count h_s(P) tensor h_t(P) terms at a given weight.
    if (w-s-t) % 2 or abs(w)>s+t:
        return 0
    return 1 + min(s,t,(s+t-abs(w))//2)


def torus(g,ordinary,l,J,residual,r):
    j0 = J+g if residual else J+g-2
    V = j0+l+sum(i+g-2 for i in ordinary)
    size = 2*(a+g-r-int(residual))+V
    shift = sum(1 if i+g==6 else -1 for i in ordinary)
    raw,moved = Counter(),Counter()
    factors0 = Counter()
    for (u,h,y,Q),count in factors(g,ordinary,l,True).items():
        factors0[u,h+Q,y] += count
    for (u,w,y),count in factors0.items():
        for U in range(max(0,size-2*c-u),J+1):
            eta3 = u+U
            top = size-eta3
            assert top>=2*eta3
            for eta1 in range((top+1)//2,c+1):
                eta2 = top-eta1
                t = eta1-eta2
                key = (eta1,eta2,eta3,y)
                a0 = w + (len(ordinary)+3 if g==1 else 0)
                a1 = w + (shift+1 if g==1 else 0)
                raw[key] += count*two_weights(t,J-U,a0)
                moved[key] += count*two_weights(t,J-U,a1)
    return +raw,+moved


def main():
    stats = Counter()
    for g in (1,2):
        for ordinary in [(),(4-g,),(4-g,4-g),(4-g,6-g)]:
            for l in (range(3) if g==1 else (0,)):
                for J,residual in [(L,False),(2*L+g,False),(L,True)]:
                    for r in (1,4,9):
                        t = direct(g,ordinary,l,J,r)
                        u,v = torus(g,ordinary,l,J,residual,r)
                        assert not (t-u), (g,ordinary,l,J,r,t-u)
                        assert not (u-v), (g,ordinary,l,J,r,u-v)
                        stats['profiles'] += 1
                        stats['both nonzero'] += len(t)
                        stats['odd first part'] += sum(k[0]%2 for k in t)
                        stats['strict Pieri bounds'] += len(u-t)
                        stats['strict shifts'] += len(v-u)
                        stats['tests'] += len(v)
                        stats['Pieri sum'] += sum(t.values())
                        stats['unshifted sum'] += sum(u.values())
                        stats['shifted sum'] += sum(v.values())
        print("g",g,dict(sorted(stats.items())))
        stats.clear()


if __name__ == "__main__":
    main()
