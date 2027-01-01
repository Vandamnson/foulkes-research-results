"""Exact fixed-shape tests for the correction including B_2 and B_3."""
from collections import Counter
from functools import lru_cache
from itertools import permutations, product
from math import log, pi, sqrt, factorial, floor
from pathlib import Path
from runpy import run_path

from example import divide_1_minus, times_1_minus
from transition import pair


@lru_cache(None)
def profiles(weight):
    # A multiset of nonzero transverse monomials with total weight 'weight'.
    all_terms = list(product(*(range(v+1) for v in weight)))[1:]
    ans = Counter()

    def visit(u, start, mult):
        if not any(u):
            key = tuple(sorted((sum(alpha),m) for alpha,m in mult.items()))
            ans[key] += 1
            return
        for i in range(start,len(all_terms)):
            term = all_terms[i]
            new = tuple(a-b for a,b in zip(u,term))
            if min(new)>=0:
                visit(new,i,mult+Counter([term]))

    visit(weight,0,Counter())
    return ans


def alternant(nu):
    for perm in permutations(range(len(nu))):
        w = tuple(b-i+perm[i] for i,b in enumerate(nu))
        if min(w)<0: continue
        inv = sum(v>u for j,u in enumerate(perm) for v in perm[:j])
        yield w,(-1)**inv


@lru_cache(None)
def terms(nu,target):
    # Collect like factors of the product, after the Weyl denominator.
    out = Counter()
    for w,sign in alternant(nu):
        for cut in product((0,1),repeat=len(nu)*(1+target)):
            s = cut[len(nu):]
            rem = tuple(v-cut[i]-(s[i] if target else 0) for i,v in enumerate(w))
            if min(rem)<0: continue
            for pr,coeff in profiles(rem).items():
                r = sum(m for d,m in pr)
                shift = r+sum(s) if target else 0
                key = (r,pr if target else tuple((0,m) for d,m in pr),shift)
                out[key] += sign*(-1)**sum(cut)*coeff
    return [(r,pr,shift,c) for (r,pr,shift),c in out.items() if c]


def base(K,a,d):
    P = [1]+[0]*(K+2*d)
    for i in range(1,a):
        divide_1_minus(P,i)
    G = P[:]
    for i in (a,a+1):
        divide_1_minus(G,i)
    for i in range(a,2*a+1):
        times_1_minus(G,i)
    return P,G


def step(P,G,a):
    divide_1_minus(P,a)
    for j in (2*a+1,2*a+2):
        times_1_minus(G,j)
    for j in (a,a+2):
        divide_1_minus(G,j)


def exact(nu,K,a,P,G):
    assert a>=sum(nu)+1 and a*a>=2*(a+1+K)+sum(nu)
    ans = []
    for target,z in enumerate((P,G)):
        arrays = [z]
        for i in range(sum(nu)):
            x = arrays[-1][:]
            times_1_minus(x,a+1-i if target else a-1-i)
            if target:
                divide_1_minus(x,2*a-i)
            arrays.append(x)
        val = 0
        for r,pr,shift,c in terms(nu,target):
            x = arrays[r][:]
            for d,m in pr:
                for j in range(1,m+1):
                    if target: times_1_minus(x,a-d+j)
                    divide_1_minus(x,j)
            val += c*(x[K+shift]-(x[K+shift-1] if K+shift else 0))
        assert val>=0
        ans.append(val)
    return tuple(ans)


@lru_cache(None)
def strips(nu,blocks):
    if not blocks: return int(not nu)
    return sum(strips(tuple(x for x in mu if x),blocks[1:])
               for mu in product(*(range(l,h+1) for l,h in zip(nu[1:]+(0,),nu)))
               if sum(mu)==sum(nu)-blocks[0])


def center(nu,K):
    d = sum(nu)
    def term(blocks):
        left = d-sum(blocks)
        if left<0: return 0
        return strips(nu,blocks+(1,)*left)/factorial(left)
    C,A,B2,B3 = map(term,[(),(2,),(2,2),(3,)])
    h = sqrt(6*K)/pi
    v = 3*log(h)+log(C/A)
    b = pi*pi/3
    delta = 1.5*(A/C-B2/A)-B3/A-2+3*(3-d)/b
    return h*v-(v*v+2*(d-2)*v)/(2*b)+delta


def verify(shapes):
    pleth = run_path(str(Path(__file__).resolve().parents[1]/
                         "linear-output"/"characters.py"))["pleth"]
    cases = 0
    for a in (6,7,8):
        for K in range(5):
            P,G = base(K,a,5)
            B = a+1+K
            for nu in shapes:
                if 2*B+sum(nu)>a*a: continue
                I,J = exact(nu,K,a,P,G)
                def value(n):
                    return pleth(n,a,(a*n-B-sum(nu),B)+nu,0)
                assert J==value(a+1)-value(a)
                if nu==(2,): assert (I,J)==pair(K,a)
                cases += 1
    print("Newton checks of target increments",cases,flush=True)


def probe(K,nu):
    x = center(nu,K)
    a = floor(x)-1
    P,G = base(K,a,sum(nu))
    old = None
    for _ in range(6):
        I,J = exact(nu,K,a,P,G)
        y = J-I
        if old is not None and old<0<=y:
            t = a-1-old/(y-old)
            print(K,".".join(map(str,nu)),a,"%.4f %.4f %+.4f"%(x,t,t-x),flush=True)
            return
        old = y
        step(P,G,a)
        a += 1
    raise AssertionError((nu,K,x))


if __name__=="__main__":
    assert __debug__
    shapes = ((2,),(3,),(2,1),(4,),(3,1),(2,2),(2,1,1),(3,2),(2,2,1))
    verify(shapes)
    print("K nu first_in_probe center interpolation residual")
    for K in (1024,4096):
        for nu in shapes:
            probe(K,nu)
