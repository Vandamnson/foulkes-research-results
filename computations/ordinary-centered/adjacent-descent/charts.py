"""First variations on monomial quotients with and without lineality."""
from itertools import combinations_with_replacement as words, product


def contraction(e,column,h):
    if column not in e:
        return []
    v = list(e)
    v.remove(column)
    if 0 not in v:
        return [tuple(v)]
    v.remove(0)
    return [tuple(sorted(v+[i])) for i in h]


def test(d,J):
    axis = range(1,d+1)
    def allowed(w):
        return all(any(w.count(i)<rel.count(i) for i in set(rel)) for rel in J)
    L = [i for i in axis if all(i not in rel for rel in J)]
    count = 0
    for deg in range(1,6):
        W = [w for w in words(axis,deg) if allowed(w)]
        B = W+[(0,)+w for w in words(axis,deg-1) if allowed(w)]
        for v in B:
            for j in range(d+1):
                for h in ([],L,*([i] for i in L)):
                    for image in contraction(v,j,h):
                        assert 0 not in image and allowed(image)
                        count += 1
        # A full physical hit projects into a power of a direction of L.
        for w in words(L,deg-1):
            assert allowed(w)
    # A quadratic tensor is a word of length two. Evaluate on the
    # dual numbers at ell = x_0 + eps*sum p_i x_i with eps^2=0.
    def mul(a,b):
        x,y = a
        z,t = b
        return (x*z,x*t+y*z)
    def ev(q,p):
        i,j = q
        return mul((int(i==0),p[i]),(int(j==0),p[j]))
    probes = [(0,i) for i in axis]
    for offsets in product((-1,1),repeat=d):
        p = (0,)+offsets
        for dq in words(range(d+1),2):
            change = mul((0,1),ev(dq,p))[1]
            for j in axis:
                residual = [ev(q,p)[1]+int(i==j)*change
                            for i,q in enumerate(probes,1)]
                if dq==(0,0):
                    assert tuple(residual)!=offsets
                else:
                    assert tuple(residual)==offsets
    print('dimension',d,'relations',J,'free axes',L,
          'projected clean monomials',count)


for d in range(1,6):
    test(d,[])
    test(d,[(1,1)])
    test(d,[(i,i) for i in range(1,d+1)])
    if d>=2:
        test(d,[(1,1,2),(1,2,2)])
        test(d,[(1,2),(2,2,2)])
