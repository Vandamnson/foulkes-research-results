"""Compare the exterior harmonic character with both ordinary coefficients."""
from functools import lru_cache
from itertools import combinations_with_replacement, product
from pathlib import Path
from runpy import run_path

base = Path(__file__).resolve().parents[1]
data = run_path(str(base / "sparse-changes" / "incidence.py"))
ordinary, mixed, parts, remove = (data[k] for k in ("ordinary","mixed","parts","remove"))


def straighten(seq):
    if min(seq, default=0)<0 or len(set(seq)) != len(seq):
        return (), 0
    sign = (-1)**sum(x<y for i,x in enumerate(seq) for y in seq[i+1:])
    shape = tuple(x+i+1-len(seq) for i,x in enumerate(sorted(seq,reverse=True))
                  if x+i+1>len(seq))
    return shape, sign


@lru_cache(None)
def harmonic(n, degree, positive, negative):
    # Extract two alternant coefficients of Prod_(ij) (1-X_i Y_j)
    # times the symmetric character without the incidence equations.
    assert len(positive)+len(negative) <= n
    a = [x+len(positive)-1-i for i,x in enumerate(positive)]
    b = [y+len(negative)-1-j for j,y in enumerate(negative)]
    pairs = list(product(range(len(a)), range(len(b))))
    value = 0
    for bits in product((0,1), repeat=len(pairs)):
        x, y = a[:], b[:]
        for z,(i,j) in zip(bits,pairs):
            x[i] -= z
            y[j] -= z
        mu, u = straighten(x)
        nu, v = straighten(y)
        if u*v:
            value += u*v*(-1)**sum(bits)*mixed(n,mu,nu,degree,sum(nu)+1,True)
    return value


def check():
    count = pos = both = bounds = hit = 0
    example = ()
    for a,g,k in product(range(3,7), range(1,3), range(1,4)):
        b, c, d = a+g, a+g+k, g+k
        if not c%2:
            continue
        for r in range(1,4):
            for small in combinations_with_replacement(range(1,c+1),r):
                w = small[::-1]
                beta = (c,)*g+w
                M = sum(w)-a*k
                if not 0<=M<=7:
                    continue
                for p in range(min(2,a-r)+1):
                    for alpha in parts(M,p,M):
                        shape = (tuple(c+x for x in alpha)+(c,)*(a-p-r)
                                 +tuple(c-x for x in small if c>x))
                        S = ordinary(a,b,shape,False)
                        T = ordinary(b,a,shape,False)
                        assert harmonic(a,k,w,alpha) == S
                        assert harmonic(b,d,beta,alpha) == T
                        assert S <= T
                        count += 1
                        pos += S>0
                        both += S>0 and M>0
                        if not p:
                            continue
                        f = p+1
                        for D in range(1,4):
                            L = f*D + f*(f-1)//2
                            if L>alpha[0] or L+f*d>c:
                                continue
                            gam = remove(alpha,L)
                            star = remove(beta,L+f*d)
                            low = mixed(b-f,star,gam,d,D,True)
                            assert low<=T
                            bounds += 1
                            hit += low>0
                            if S and low and (not example or low>example[-1]):
                                example = a,b,c,shape,D,S,T,low
    print("Exterior harmonic pairs, positive source, positive source with excess",count,pos,both)
    print("Auxiliary-site bounds, positive bounds",bounds,hit)
    if example:
        print("Example a b c shape cutoff S T lower",*example)


if __name__=="__main__":
    check()
