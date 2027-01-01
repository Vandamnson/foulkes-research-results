"""Two independent character expansions after splitting labels."""
from collections import Counter,defaultdict
from fractions import Fraction
from functools import lru_cache
from itertools import product
from math import factorial,prod

cache = lru_cache(None)


@cache
def parts(n,cap=100):
    if n==0: return ((),)
    return tuple((j,)+q for j in range(1,min(cap,n)+1)
                 for q in parts(n-j,j))


@cache
def z(cycle):
    return prod(factorial(k)*j**k for j,k in Counter(cycle).items())


@cache
def chi(lam,cycle):
    # Recursively multiply alternants by one power sum.
    if not cycle: return int(not lam)
    n=len(lam)
    a=tuple(d+n-i-1 for i,d in enumerate(lam))
    total=0
    for i,d in enumerate(a):
        if d<cycle[0]: continue
        r=d-cycle[0]
        if r in a: continue
        b=sorted(a[:i]+a[i+1:]+(r,),reverse=True)
        mu=tuple(x-n+j+1 for j,x in enumerate(b) if x>n-j-1)
        total+=(-1)**sum(v>r for v in a[i+1:])*chi(mu,cycle[1:])
    return total


def mult(a,b):
    out=defaultdict(Fraction)
    for alpha,x in a.items():
        for beta,y in b.items():
            out[tuple(sorted(alpha+beta,reverse=True))]+=x*y
    return {k:v for k,v in out.items() if v}


@cache
def pleth(lam,degrees):
    # s_lam[product h_d], with d in degrees, in power sums.
    core={():1}
    for d in degrees:
        core=mult(core,{mu:Fraction(1,z(mu)) for mu in parts(d)})
    out=defaultdict(Fraction)
    for alpha in parts(sum(lam)):
        v=Fraction(chi(lam,alpha),z(alpha))
        if v==0: continue
        term={():v}
        for i in alpha:
            term=mult(term,{tuple(i*r for r in mu):c for mu,c in core.items()})
        for mu,y in term.items(): out[mu]+=y
    return {k:v for k,v in out.items() if v}


def series(profile):
    out={():1}
    for d,lam in profile:
        out=mult(out,pleth(lam,(d,)))
    return out


def multiplicity(series,lam):
    v=sum(w*chi(lam,mu) for mu,w in series.items())
    assert v>=0 and v.denominator==1
    return int(v)


def f(lam):
    return chi(lam,(1,)*sum(lam))


def contains(lam,sub):
    return len(sub)<=len(lam) and all(a>=b for a,b in zip(lam,sub))


def check(name,keep,batches):
    # Each batch is a partition mu and a list of output degrees.
    # A kept group is encoded by a list of length one.
    source = series(keep)
    polarized = source
    for mu,split in batches:
        source=mult(source,pleth(mu,(sum(split),)))
        polarized=mult(polarized,pleth(mu,split))
    batches=tuple(batches)+tuple((lam,(d,)) for d,lam in keep)
    p=sum(sum(mu)*sum(j) for mu,j in batches)
    sizes=Counter()
    for mu,split in batches:
        for j in split: sizes[j]+=sum(mu)
    # Average over the subgroup permuting the copies of each list.
    grouped=defaultdict(Fraction)
    for cycles in product(*(parts(sum(mu)) for mu,_ in batches)):
        induced=defaultdict(list)
        a=Fraction(1)
        for (mu,split),c in zip(batches,cycles):
            a*=Fraction(chi(mu,c),z(c))
            for j in split: induced[j].extend(c)
        grouped[tuple(tuple(sorted(induced[j],reverse=True)) for j in sizes)]+=a
    rhs=defaultdict(Fraction)
    terms=largest=0
    for omega in product(*(parts(k) for k in sizes.values())):
        b=sum(a*prod(chi(lam,mu) for lam,mu in zip(omega,cycle))
              for cycle,a in grouped.items())
        assert b.denominator==1 and b>=0
        if not b: continue
        assert b*prod(f(mu) for mu,_ in batches)<=prod(map(f,omega))
        out=dict(zip(sizes,omega))
        assert all(contains(out[j],alpha) for j,alpha in keep)
        for cycle,c in series(out.items()).items(): rhs[cycle]+=b*c
        largest=max(largest,int(b))
        terms+=1
    assert polarized=={k:v for k,v in rhs.items() if v}
    for lam in parts(p):
        assert multiplicity(source,lam)<=multiplicity(polarized,lam)
    print(name,p,len(parts(p)),terms,largest,flush=True)


if __name__=="__main__":
    assert __debug__
    print("test degree transverse_shapes output_profiles max_multiplicity")
    check("unequal",[(2,(1,)),(1,(1,))],[((3,),(1,2))])
    check("equal",[(2,(1,))],[((3,),(2,2))])
    check("four_blocks",[],[((2,1),(1,1,1,1))])
    check("two_batches",[(1,(1,))],[((1,1),(1,2)),((2,),(1,1,1))])
    check("recombine",[(2,(1,))],[((1,),(1,1,1)),((2,),(1,1,2))])
    check("two_residues",[],[((1,1),(1,2,2)),((1,),(1,3))])
