"""Both inverse gamma moments in the transposed joint site series over Q."""
from collections import Counter
from fractions import Fraction as Q
from functools import cache
from itertools import product
from math import factorial, perm
from pathlib import Path
import sys

assert __debug__
root = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(root/"sum-bound"))
sys.path.insert(0, str(root/"absolute-rows"))
from characters import partitions, orbits, decompose
from classes import character, class_size, parts


def merge(a, b):
    return tuple(sorted(a+b, reverse=True))


def types(m, l=1):
    for i in range(m//l+1):
        for a in parts(i,i):
            yield tuple(j*l for j in a), i, Q(class_size(a),factorial(i))


def combine(table, factor, P, D):
    result = Counter()
    for (u, s, t), v in table.items():
        for (w, a, b), h in factor.items():
            if sum(s)+sum(a) <= P and sum(t)+sum(b) <= D:
                result[u+w,merge(s,a),merge(t,b)] += h*v
    return Counter({k:v for k,v in result.items() if v})


def series(n, f, c, P, D):
    # Newton recursion uses l times the z^l coefficient of the logarithm.
    logs = [None]
    data = [Counter({(0,(),()):Q(1)})]
    for l in range(1,n+1):
        layer = Counter()
        for (s,i,q),(t,j,h) in product(types(P,l),types(D,l)):
            v = q*h*(-1)**(c*(l-1)+l*(i+j)-len(s)-len(t))
            for b in range(f-c-i+j+1):
                layer[b*l,s,t] += v
        logs.append(layer)
        out = Counter()
        for k in range(1,l+1):
            out.update(combine(data[l-k],logs[k],P,D))
        data.append(Counter({z:v/l for z,v in out.items() if v}))
    # Keep the joint crossing, including its two singleton variables.
    out = combine(data[n], {(0,s,s): q*(-1)**len(s) for s,_,q in types(min(P,D))},P,D)
    for sign, cap in ((1,P),(-1,D)):
        for x in (0,-sign):
            factor = {(i*x,s if sign == 1 else (),s if sign == -1 else ()): q*(-1)**i
                      for s,i,q in types(cap)}
            out = combine(out,factor,P,D)
    return out


def trans(a):
    return tuple(sum(x >= i for x in a) for i in range(1,max(a,default=0)+1))


@cache
def marked(shape, cycles):
    m = sum(shape)
    j = sum(t for t in cycles if t >= 2)
    dim = character(shape,(1,)*m)
    scalar = Q(perm(m,j)*character(shape,cycles),dim)
    exact = Q(factorial(m-j),factorial(m))
    return dim*scalar*exact, dim*scalar/m**j


def run():
    tests = Counter()
    for n, f in ((4,4),(4,5),(5,4),(5,5),(6,3)):
        direct = decompose(list(partitions(n*f,n)), lambda w: orbits(w,f,f)[n])
        for c in (1,2,3):
            P, D = 4, 4
            tab = series(n,f,c,P,D)
            for shape,ref in direct.items():
                if len(shape) < 2 or shape[1] < c:
                    continue
                nu = shape[2:]+(0,)*(n-len(shape))
                xi = trans([max(0,i-c) for i in nu])
                eta = trans([max(0,c-i) for i in nu])
                p, d = sum(xi), sum(eta)
                if not (0 < p <= P and 0 < d <= D):
                    continue
                b = shape[1]-c
                exact = fp = fd = both = 0
                for s,t in product(parts(p,p),parts(d,d)):
                    a0,a1 = marked(xi,s)
                    b0,b1 = marked(eta,t)
                    v = tab[b,s,t]-tab[b-1,s,t]
                    exact += a0*b0*v
                    fp += a1*b0*v
                    fd += a0*b1*v
                    both += a1*b1*v
                    tests["mixed cycle terms"] += bool(v*a0*b0 and max(s)>1 and max(t)>1)
                assert exact == ref, (shape,n,f,c,exact,ref)
                tests["joint coefficients"] += 1
                tests["positive"] += exact > 0
                tests["wrong positive mean"] += fp != exact
                tests["wrong deficit mean"] += fd != exact
                tests["wrong both means"] += both != exact
    assert min(tests.values()) > 0
    for key in sorted(tests):
        print(key,tests[key])


if __name__ == "__main__":
    run()
