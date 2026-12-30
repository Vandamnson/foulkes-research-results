"""Same-site shifts, including a canceled Gaussian term and planar complementation."""
from generators import variables, Poly
from coordinates import cumulants, D


def quadratic_tests(n):
    p = variables(2*n)
    x, y = p[:n], p[n:]
    X, Y = [n*v-sum(x) for v in x], [n*v-sum(y) for v in y]
    U, W, T = (sum(a*b for a,b in zip(h,k)) for h,k in ((X,X),(X,Y),(Y,Y)))
    V = sum(a**3 for a in X)
    # For n>=4 the quartic is nonzero but its Gaussian expectation vanishes.
    harmonic = n*(n+1)*sum(a**4 for a in X)-3*(n-1)*U**2
    if n >= 4:
        assert harmonic and cumulants(harmonic,n).degree() == 1
    count = 0
    for f in [Poly(1), U, V, harmonic, U*T-W**2]:
        if not f:
            continue
        o = cumulants(f,n).degree()
        for s,Q in [(1,U),(1,W-3*T),(2,U*T-W**2),(2,U*W+W**2)]:
            if Q:
                assert cumulants(f*Q,n).degree() == s+o
                count += 1
    print('sites',n,'quadratic shifts',count)


def dual_tests():
    x0,x1,x2,y0,y1,y2 = variables(6)
    x = [x0,x1,x2]
    X = [3*a-sum(x) for a in x]
    RX = [x1-x2,x2-x0,x0-x1]
    # x0 and y0 are the two coordinates along the first vertex.
    P = [2*x0,-x0+x1,-x0-x1,2*y0,-y0+y1,-y0-y1]
    count = 0
    for i in range(5):
        for j in range(3):
            r = 2*i+3*j
            for q in range(r+r%2,9,2):
                def F(A):
                    return sum(t**2 for t in A)**i*sum(t**3 for t in A)**j
                f, g = F(X), D**(q-r)*F(RX)
                assert cumulants(g,3).degree()-cumulants(f,3).degree() == q-r
                a = {m.count(0)+m.count(3) for m in f.sub(P)}
                b = {m.count(0)+m.count(3) for m in g.sub(P)}
                assert {q-h for h in a} == b
                count += 1
    print('planar complement tests',count)


if __name__ == '__main__':
    for n in range(2,6):
        quadratic_tests(n)
    dual_tests()
