"""Exact poles in two systems and a mixed central translation."""
from itertools import combinations
from sympy import Matrix, eye, symbols, cancel, Poly, zeros


z = symbols('z')


def poles(expr):
    num,den = cancel(expr).as_numer_denom()
    if not num:
        return (0,0)
    p = Poly(den,z)
    orders = []
    for r in (1,4):
        n = 0
        while p.eval(r)==0:
            p = p.exquo(Poly(z-r,z))
            n += 1
        orders.append(n)
    assert p.degree()==0
    return tuple(orders)


def inspect(A):
    counts = {}
    for j in range(1,A.cols+1):
        for I in combinations(range(A.rows),j):
            for J in combinations(range(A.cols),j):
                x = A.extract(I,J).det()
                if cancel(x):
                    k = poles(x)
                    assert max(k)<=1
                    counts[k] = counts.get(k,0)+1
    return sorted(counts.items())


def test():
    # d=2 with G(xy)=1, G(x^2)=z, G(y^2)=1.
    P = Matrix([[1,1],[z,1]])
    Q = Matrix([[2,z],[1,2]])
    assert P.det()==1-z and Q.det()==4-z
    a = -P.inv()*Matrix([[1,3,1],[1,2,5]])
    b = -Q.inv()*Matrix([[2,7,3],[4,1,5]])
    U = Matrix([[4,2,3],[1,3,-1]])
    V = Matrix([[2,3],[1,4],[3,1]])
    W = Matrix([[1,4],[z+2,1]])
    T = Matrix([[3,-4,2],[-2,3,5],[6,7,9]])
    ga,gb = eye(3).col_join(a),eye(3).col_join(b)
    central = -(T+a.T*U+V*b+a.T*W*b)
    assert (central+ga.T*T.row_join(V).col_join(U.row_join(W))*gb).applyfunc(cancel)==zeros(3)
    print('nonzero graph minors by orders at 1 and 4:', inspect(ga),inspect(gb))
    print('central minors:',inspect(central))
    for shape in ((1,1,1),(3,),(2,1),(2,2,1),(3,2,2)):
        val = 1
        for j in range(shape[0]):
            size = sum(n>j for n in shape)
            val *= central[:size,:size].det()
        order = poles(val)
        assert max(order)<=shape[0]
        print('shape', shape, 'central heights product orders', order)
    assert any(poles(x**3)==(3,3) for x in central)
    print('a repeated entry has pole orders (3,3)')


def nondecomposable():
    # Linear Cramer replacement remains true for arbitrary wedges.
    # The stronger minors bound can fail for a nondecomposable one.
    def wedge(U):
        return U[:,:2].det()+U[:,2:].det()
    L = Matrix([[1,0,0,0],[0,z,1,0]])
    tests = Matrix([[0,1,1,0],[0,0,0,1]])
    assert wedge(L)==z
    graph = zeros(2)
    for i in range(2):
        for j in range(2):
            R = L.copy()
            R[i,:] = tests[j,:]
            graph[i,j] = wedge(R)/z
    assert cancel(z**2*graph.det()) in (1,-1)
    print('nondecomposable replacement determinant:',cancel(graph.det()))


if __name__=='__main__':
    test()
    nondecomposable()
