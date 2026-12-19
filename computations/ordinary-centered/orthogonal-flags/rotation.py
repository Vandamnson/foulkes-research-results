"""Direct integer linear algebra in the slice with quadratic matrix I.
Each moment is encoded by its row exponents, followed by its X exponents.
No symmetric function coefficients enter the construction of the matrices.
"""
from collections import Counter
from functools import cache
from itertools import product
from math import gcd
assert __debug__


@cache
def vectors(total,p):
    if p == 1:
        return ((total,),)
    return tuple((i,)+t for i in range(total+1) for t in vectors(total-i,p-1))


def monomials(gamma,theta,last=True):
    p = len(gamma)
    modes = sorted(y+x for x in product(*(range(a+1) for a in theta)) if sum(x)
                   for y in vectors(2+sum(x),p))
    def visit(start,remaining,degrees):
        if not any(remaining):
            if all((a-b)%2 == 0 for a,b in zip(gamma,degrees)):
                yield ()
            return
        for j in range(start,len(modes)):
            v = modes[j]
            if last and v[p-1]+degrees[-1]>gamma[-1]:
                continue
            if not all(a>=b for a,b in zip(remaining,v[p:])):
                continue
            r = tuple(a-b for a,b in zip(remaining,v[p:]))
            d = tuple(a+b for a,b in zip(degrees,v[:p]))
            for rest in visit(j,r,d):
                yield (v,)+rest
    return visit(0,theta,(0,)*p)


def primitive(f):
    a = gcd(*f.values())
    return {i:v//a for i,v in f.items() if v} if a else {}


def subtract(a,b,u,v):
    out = {k:w*u for k,w in a.items()}
    for k,w in b.items():
        x = out.get(k,0)-v*w
        if x:
            out[k] = x
        elif k in out:
            del out[k]
    return out


def kernel(columns,action):
    # Exact column reduction, tracking the preimage in the monomial basis.
    table = {}
    answer = []
    for f in columns:
        h = action(f)
        while h:
            k = min(h)
            if k not in table:
                table[k] = (h,f)
                break
            prev,g = table[k]
            a,b = prev[k],h[k]
            d = gcd(a,b)
            a,b = a//d,b//d
            h = subtract(h,prev,a,b)
            f = subtract(f,g,a,b)
            d = gcd(*h.values(),*f.values())
            if d>1:
                h = {k:v//d for k,v in h.items()}
                f = {k:v//d for k,v in f.items()}
        else:
            assert f
            answer.append(primitive(f))
    return answer


def apply(f,p,i,j,kind):
    """d_i d_j, letter_i d_j, or letter_i d_j - letter_j d_i."""
    out = Counter()
    for mon,val in f.items():
        for a,mult in Counter(mon).items():
            rest = list(mon)
            rest.remove(a)
            if kind=='contract':
                if not (a[i] and a[j]):
                    continue
                b = list(a)
                b[i] -= 1
                b[j] -= 1
                if any(b[p:]):
                    rest.append(tuple(b))
                elif max(b)!=2:
                    continue  # off-diagonal quadratic moment at I
                out[tuple(sorted(rest))] += mult*val*a[i]*a[j]
            else:
                for r,s,u in ((i,j,1),(j,i,-1)) if kind=='rotate' else ((i,j,1),):
                    if a[s]:
                        b = list(a)
                        b[r] += 1
                        b[s] -= 1
                        out[tuple(sorted(rest+[tuple(b)]))] += mult*val*u*a[s]
    return {k:v for k,v in out.items() if v}


def angular(f,p,i,n):
    def rot(g):
        return apply(g,p,i,i+1,'rotate')
    # Reflections fix the parity of the allowed frequencies.
    if n%2==0:
        f = rot(f)
    for m in range(1 if n%2 else 2,n+1,2):
        f = subtract(rot(rot(f)),f,1,-m*m)
    return f


def constraints(gamma,theta,last=True,debug=False,drop=None):
    p = len(gamma)
    basis = [{m:1} for m in monomials(gamma,theta,last)]
    stages = [len(basis)]
    for j in range(p,p+len(theta)):
        for i in range(p):
            basis = kernel(basis,lambda f:apply(f,p,i,j,"contract"))
    for j in range(p+1,p+len(theta)):
        basis = kernel(basis,lambda f:apply(f,p,j-1,j,"highest"))
    stages.append(len(basis))
    for i in sorted(range(p-1),key=lambda j:j==1):
        if i != drop:
            basis = kernel(basis,lambda f:angular(f,p,i,gamma[i]-gamma[i+1]))
        stages.append(len(basis))
        if debug:
            print("rotated",i,stages,flush=True)
    return stages


def example():
    g,t = (6,6,3),(5,)
    before,after = constraints(g,t,False),constraints(g,t,True)
    print("No final degree bound",before,"loss",before[-2]-before[-1])
    print("All bounds",after,"loss",after[-2]-after[-1])
    assert before[-2]-before[-1]==115
    assert after[-2:]==[68,3]


if __name__ == "__main__":
    example()
