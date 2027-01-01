"""Check partial receiver contractions and the exact estimate (10)."""
from collections import defaultdict
from fractions import Fraction as Q
from itertools import product
from math import ceil, isqrt
from random import Random
from prefix import parameters, tri


def add(out, key, value):
    if value:
        out[key] += value


def differentiate(poly, slot, form):
    out = defaultdict(int)
    for powers, coeff in poly.items():
        for j, v in enumerate(form):
            i = 3*slot+j
            if powers[i]*v:
                q = list(powers)
                q[i] -= 1
                add(out, tuple(q), coeff*v*powers[i])
    return {u:v for u,v in out.items() if v}


def receiver_checks():
    # Each binary receiver is stored by the exponent of the second
    # coordinate. The first is determined by the number of donors used.
    rng = Random(47091)
    x = (1,0,0)
    cases, nonzero = 0, 0
    for n,h,N in ((2,1,2),(3,2,2),(4,1,2),(3,1,3),(3,2,3)):
        for a,b in product((-2,0,3),(-1,1)):
            y = (a,1,b)
            f = defaultdict(int)
            for _ in range(5):
                eligible = []
                for slot in range(n):
                    e = [0]*3
                    for _ in range(N+1):
                        e[rng.randrange(3)] += 1
                    eligible.extend(e)
                add(f,tuple(eligible),rng.randrange(-4,5))
            held = {(0,)*N: f}
            def send(held,i,j):
                new = defaultdict(lambda: defaultdict(int))
                for counts,tensor in held.items():
                    for u,form in enumerate((x,y)):
                        nxt = list(counts)
                        nxt[j] += u
                        for powers,cf in differentiate(tensor,i,form).items():
                            add(new[tuple(nxt)],powers,cf)
                return new

            def evaluate(held,coords,degree):
                out = defaultdict(int)
                for counts, tensor in held.items():
                    cf = 1
                    for (s,t),v in zip(coords,counts):
                        cf *= s**(degree-v)*t**v
                    for z,w in tensor.items():
                        add(out,z,w*cf)
                return {z:w for z,w in out.items() if w}

            for i,j in product(range(h),range(N)):
                held = send(held,i,j)
            diag = f
            for i,j in product(range(h),range(N)):
                diag = differentiate(diag,i,y)
            assert evaluate(held,[(0,1)]*N,h) == diag
            # Use the other order on remaining slots.
            for j,i in product(range(N),range(h,n)):
                held = send(held,i,j)
            for _ in range(4):
                coords = [(rng.randrange(-2,4),rng.randrange(-3,3))
                          for _ in range(N)]
                direct = f
                for s,t in coords:
                    form = [s*u+t*v for u,v in zip(x,y)]
                    for i in range(n):
                        direct = differentiate(direct,i,form)
                assert evaluate(held,coords,n) == direct
                cases += 1
                nonzero += int(bool(direct))
    print("partial receiver tensors",cases//4)
    print("independent evaluations",cases,"nonzero",nonzero)
    assert nonzero > 0

def area_checks():
    # Infinite input lists are summarized by the cutoff bound V. Whenever
    # (10) is violated, reconstruct a strictly successful k without roots.
    count = pass_count = 0
    for g,L in product((1,4,7,21),(1,2,5,20,200)):
        H, t, N, _, _ = parameters(L,g,1)
        assert N >= L*L+L+1
        assert N >= t+L+2 and (N-t-L-2)**2 >= 4*N
        for i in (1,4,50,10000,10**16):
            w = i*N
            for K in (0,1,w,tri(w)//10,tri(w)):
                for V in (0,1,N-1,N,N+1,w,w*w//(12*N),w*w//(3*N),w*w):
                    l = max(1,isqrt((V+N-1)//N))
                    if l*l*N<V:
                        l += 1
                    assert l*l*N >= V and ((l-1)**2*N<V or V==0)
                    _, _, _, C, F = parameters(L,g,l)
                    y = F-C+Q(L*L,l)
                    assert y <= l*N
                    count += 1
                    if w <= 3*N:
                        continue
                    u, v = 2*K+(4*N+2)*V, Q(V,N)
                    diff = (w-3*N)**2-u-v
                    if diff <= 0 or diff*diff <= 4*u*v:
                        continue
                    X = w-t-C
                    lhs = max(0, X-Q(1,2))**2
                    assert lhs>2*(K+1-g+L*L+C+V)+(y+Q(V,l)+Q(1,2))**2
                    k = min(X,ceil(X-y-Q(V,l)))
                    assert k >= 1
                    assert (k-1)*(w-t)-V-k*C-tri(k)>K+1-g+L*L
                    pass_count += 1
    print("area parameters",count,"strict implications",pass_count)
    assert pass_count>0


if __name__=="__main__":
    receiver_checks()
    area_checks()
