"""Exact jets of the lifted vectors of Proposition 5 in two small degrees."""
from lift import P,det
from functools import lru_cache
from random import Random

assert __debug__


def shells(a):
    return [(i,j) for j in range(a-2) for i in range(j+1)][:a]


def alpha(a):
    V=shells(a)
    assert len(V)==a
    for v in V:
        for i in range(2):
            for w in range(v[i]):
                assert tuple(sorted((v[1-i],w))) in V
    return [sum(q.count(i) for q in V) for i in range(a-2)]


def mul(F,G):
    # Coefficients in the algebra with epsilon_i squared equal to zero.
    H={}
    for I,x in F.items():
        for J,y in G.items():
            if not I&J:
                H[I|J]=H.get(I|J,0)+x*y
    return {k:v%P for k,v in H.items() if v%P}


def residual(U,V):
    a=len(V)
    @lru_cache(None)
    def square(i,j):
        keep=[l for l in range(a) if l not in (i,j)]
        rows=[V[l][:a-2] for l in keep]
        delta={0:det(rows)}
        for pos,l in enumerate(keep):
            delta[1<<l]=det(rows[:pos]+[U[:a-2]]+rows[pos+1:])
        return mul(delta,delta)

    @lru_cache(None)
    def part(L):
        if not L:
            return {0:1}
        M={}
        for j in L[1:]:
            sub=tuple(i for i in L[1:] if i!=j)
            H=mul(part(sub),square(L[0],j))

            for k,v in H.items():
                M[k]=M.get(k,0)+v
        return {k:v%P for k,v in M.items() if v%P}
    quad=shells(a)
    base=[[x[i]*x[j] for i,j in quad] for x in V]
    lin=[[U[i]*x[j]+x[i]*U[j] for i,j in quad] for x in V]
    # Each unassigned derivative differentiates its own row of the determinant.
    z=0
    for S,c in part(tuple(range(a))).items():
        z+=c*det([base[k] if S>>k&1 else lin[k] for k in range(a)])
    return z%P


def value(V):
    y=0
    for i,U in enumerate(V):
        X=V[:i]+V[i+1:]
        y+=det(X)*residual(U,X)
    return y%P


def interpolate(points):
    # Ordinary interpolation at consecutive integers in the prime field.
    out=[0]*len(points)
    for i,v in enumerate(points):
        B=[1]
        for j in range(len(points)):
            if j!=i:
                B=[(u-j*w)*pow(i-j,-1,P)%P for u,w in zip([0]+B,B+[0])]
        out=[(x+v*y)%P for x,y in zip(out,B)]
    return out


def run(a):
    gen=Random(310+a)
    V=[[gen.randrange(1,P) for _ in range(a)] for _ in range(a+1)]
    u,z=V[:2]
    def test(t):
        return value([u,[(x+t*y)%P for x,y in zip(u,z)]]+V[2:])
    jets=interpolate([test(i) for i in range(a+1)])
    assert sum(x*pow(31,i,P) for i,x in enumerate(jets))%P==test(31)
    bound=a-1-alpha(a)[0]
    assert not any(jets[:bound]) and any(jets)
    order=next(i for i,w in enumerate(jets) if w)
    assert order%2==0
    print('a',a,'alpha',alpha(a),'lower bound',bound,'first nonzero',order,'jets mod',P,jets)


if __name__=='__main__':
    for a in (8,10):
        run(a)
