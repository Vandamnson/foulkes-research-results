"""Exact certificate for primitive-shifts.txt. Run with Python and SymPy."""
from collections import defaultdict
from fractions import Fraction as F
from math import comb
from operator import add
from check_small_odd_transfer import partial, shifted_check


def lower_poly(i):
    Z = defaultdict(F)
    for h, sign in [(i, 1), (i-2, -1)]:
        if h == 2:
            continue  # the two multiplicities of G(m,2) coincide
        W = partial(h)
        L = W[0][0]
        A = [{0:1}]+[defaultdict(int) for _ in range(h)]
        for v in range(h):
            for r in reversed(range(v+1)):
                for j, c in A[r].items():
                    A[r+1][j+v] += c
        # Exact contribution at 1 by subset size and the sum of the indices.
        for r in range(h//2):
            assert sum(A[r].values()) == comb(h,r)
            b = h-2*r
            a = b-1
            c0 = b-h*h//2
            mom = [sum(c*((c0+j-2)**t-(c0+j)**t) for j,c in A[r].items())
                   for t in range(len(L))]
            for t in range(len(L)):
                c = sign*(-1)**r*sum(L[u]*comb(u,t)*mom[u-t]
                                     for u in range(t,len(L)))
                for v in range(t+1):
                    Z[v,t-v] += c*comb(t,v)*a**v*b**(t-v)
        # Take the order-two difference before bounding all other waves.
        for d in range(2,h+1):
            B = W[d-1]
            for t in range(len(B[0])):
                U = max(abs(sum(B[(j-2)%d][w]*comb(w,t)*(-2)**(w-t)
                                for w in range(t,len(B[0])))-B[j][t])
                        for j in range(d))
                c = U*h**t*2**(h-1)
                for j in range(t+1):
                    for v in range(j+1):
                        Z[v,j-v] -= c*comb(t,j)*comb(j,v)
    return Z


def finite():
    rows = [[1]]
    bad = []
    grids = shifts = comparisons = 0
    for m in range(1,461):
        if m <= 76:
            rows.append([1])
        for i in range(min(m-1,76),0,-1):
            if i>46 and m>304:
                continue
            a,b = rows[i],rows[i-1]
            j = m-i
            rows[i] = a[:j]+list(map(add,a[j:],b))+b[len(a)-j:]
        if m%2:
            continue
        for i in range(4,min(m//2,76)+1,2):
            if i<=30 and m>318:
                continue
            if i>=32 and m>=(10 if i<=46 else 4)*i:
                continue
            a,b = rows[i],rows[i-2]
            D = i*(m-i)
            w = m-2*i+2
            assert len(a)==D+1 and sum(a)==comb(m,i)
            assert len(b)==D-2*w+1 and sum(b)==comb(m,i-2)
            def mu(l):
                k = (D+1-l)//2
                assert k>w
                return a[k]-a[k-1]-b[k-w]+b[k-w-1]
            if i<=30:
                for l in range(1,m,2):
                    if mu(l)>mu(l+4):
                        bad.append((m,i,l))
            if i>=32 or m in (12,14):
                limit = m if i>=32 else m//2+2
                # For odd d the required 2d-l run by fours.
                # A running minimum is not needed at these cutoffs.
                vals = [0]+[mu(l) for l in range(1,2*limit,2)]
                for d in range(1,limit+1,1 if i>=32 else 2):
                    shifts += 1
                    for l in range(1,d,2):
                        assert vals[(l+1)//2] <= vals[(2*d-l+1)//2]
                        comparisons += 1
            grids += 1
    assert bad == [(12,6,7),(14,6,13)], bad
    assert grids == sum(160-i for i in range(4,32,2)) + sum(
        (4 if i<=46 else 1)*i for i in range(32,77,2))
    print('Finite primitive rectangles',grids)
    print('Step-four exceptions',bad)
    print('Direct shifts',shifts,'reflected inequalities',comparisons)


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError('Enable assertions')
    finite()
    for i in range(4,32,2):
        Z = lower_poly(i)
        for swap in (False,True):
            shifted_check(Z,80,swap)
        print('Both shifted bounds passed for i =',i,flush=True)
