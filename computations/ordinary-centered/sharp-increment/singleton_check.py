"""Exact small checks of the support decomposition and its degree refinement.

Compare full symmetric-group characters, including every conjugacy class.
The actual side uses column determinants over the integral centered letter
basis, then rational elimination by support. The prediction uses independent
power-sum expansions of the Schur functions and the induced characters.
"""
from collections import Counter, defaultdict
from fractions import Fraction
from functools import lru_cache
from itertools import combinations, combinations_with_replacement, permutations, product
from math import factorial, prod

cache = lru_cache(None)


@cache
def parts(n, cap=None):
    if not n:
        return ((),)
    cap = n if cap is None else min(cap,n)
    return tuple((i,)+t for i in range(cap,0,-1) for t in parts(n-i,i))


def parity(p):
    return (-1)**sum(a>b for i,a in enumerate(p) for b in p[i+1:])


@cache
def z(mu):
    return prod(j**v*factorial(v) for j,v in Counter(mu).items())


@cache
def character(lam,mu):
    """Weyl extraction on a product of power sums."""
    if sum(lam)!=sum(mu):
        return 0
    n=len(lam)
    counts=Counter()
    for owners in product(range(n),repeat=len(mu)):
        exps=[0]*n
        for i,j in zip(owners,mu):
            exps[i]+=j
        counts[tuple(exps)]+=1
    return sum(parity(pi)*counts[tuple(lam[i]+pi[i]-i for i in range(n))]
               for pi in permutations(range(n)))


def times(left,right):
    result=defaultdict(Fraction)
    for a,x in left.items():
        for b,y in right.items():
            result[tuple(sorted(a+b,reverse=True))]+=x*y
    return dict(result)


@cache
def schur(rho,j=1):
    """s_rho[h_j] expanded in power sums, ordinary Schur for j=1."""
    result=defaultdict(Fraction)
    for alpha in parts(sum(rho)):
        weight=Fraction(character(rho,alpha),z(alpha))
        if not weight:
            continue
        term={():weight}
        for d in alpha:
            term=times(term,{tuple(d*t for t in b):Fraction(1,z(b)) for b in parts(j)})
        for key,c in term.items():
            result[key]+=c
    return dict(result)


@cache
def profiles(p):
    table=[]
    for occupancy in parts(p):
        sizes=sorted(Counter(occupancy).items())
        for shapes in product(*(parts(t) for _,t in sizes)):
            series={():1}
            row={():1}
            tail=()
            for (j,_),rho in zip(sizes,shapes):
                series=times(series,schur(rho,j))
                if j==1:
                    tail=rho
                else:
                    row=times(row,schur(rho))
            table.append((len(occupancy),tail,row,series))
    return table


def predicted(m,nu,limit):
    result=defaultdict(Fraction)
    terms=0
    for e,tail,row,series in profiles(sum(nu)):
        if e>limit:
            continue
        mult=sum(value*character(nu,cycle) for cycle,value in series.items())
        assert mult.denominator==1 and mult>=0
        if not mult:
            continue
        assert all(t<=nu[j] for j,t in enumerate(tail)) and (not tail or tail[0]<=m-e)
        induced=times(row,schur((m-e,)+tail))
        for cycle,c in induced.items():
            result[e,cycle]+=mult*c*z(cycle)
        terms+=1
    return result,terms


def permutation(cycle):
    values=[]
    for size in cycle:
        i=len(values)
        values.extend(range(i+1,i+size))
        values.append(i)
    return tuple(values)


def addto(row,key,val):
    t=row.get(key,0)+val
    if t:
        row[key]=t
    elif key in row:
        del row[key]


def generators(m,nu,limit):
    """Determinants in raw labels, then set x_(m-1) = -sum of the others."""
    heights=tuple(sum(x>j for x in nu) for j in range(nu[0]))
    groups=[(b,tuple(combinations(range(m),b)),k)
            for b,k in Counter(heights).items()]
    if max(heights)>limit:
        return

    @cache
    def wedges(col):
        b=len(col)
        if col[-1]!=m-1:
            basis=[(col,1)]
        else:
            basis=[(col[:-1]+(j,),-1) for j in range(m-1) if j not in col]
        return tuple((tuple(vec[j] for j in pi),sgn*parity(pi))
                     for vec,sgn in basis for pi in permutations(range(b)))

    for pieces in product(*(combinations_with_replacement(items,k) for b,items,k in groups)):
        cols=sum(pieces,())
        e=len(set().union(*cols))
        if e>limit:
            continue
        row={}
        for combo in product(*(wedges(c) for c in cols)):
            key=tuple(tuple(sorted(v[i] for v,s in combo if i<len(v)))
                      for i in range(len(nu)))
            addto(row,key,prod(s for v,s in combo))
        if row:
            yield e,row


def reduce_row(row,basis):
    """Eliminate in lexicographic pivot order, retaining the coordinates."""
    coords={}
    while row:
        k=min(row)
        if k not in basis:
            break
        coeff=row[k]
        coords[k]=coeff
        for j,c in basis[k].items():
            addto(row,j,-coeff*c)
    return coords


def actual(m,nu,limit):
    layers=defaultdict(list)
    for e,row in generators(m,nu,limit):
        layers[e].append(row)
    basis={}
    layers_of={}
    dims=Counter()
    for e in range(1,limit+1):
        for row in layers[e]:
            reduce_row(row,basis)
            if not row:
                continue
            pivot=min(row)
            den=row[pivot]
            if den!=1:
                row={k:(-v if den==-1 else Fraction(v,den)) for k,v in row.items()}
            basis[pivot]=row
            layers_of[pivot]=e
            dims[e]+=1
    result=Counter()
    for cycle in parts(m):
        perm=permutation(cycle)
        @cache
        def image(key):
            sites=[perm[j] for r in key for j in r]
            special=tuple(k for k,j in enumerate(sites) if j==m-1)
            ans={}
            for vals in product(range(m-1),repeat=len(special)):
                for k,j in zip(special,vals):
                    sites[k]=j
                start=0
                decoded=[]
                for count in nu:
                    decoded.append(tuple(sorted(sites[start:start+count])))
                    start+=count
                addto(ans,tuple(decoded),(-1)**len(special))
            return ans
        for pivot,vec in basis.items():
            changed={}
            for key,val in vec.items():
                for out,v in image(key).items():
                    addto(changed,out,v*val)
            coords=reduce_row(changed,basis)
            assert not changed and all(layers_of[j]<=layers_of[pivot] for j in coords)
            result[layers_of[pivot],cycle]+=coords.get(pivot,0)
        image.cache_clear()
    for e in range(1,limit+1):
        assert result[e,(1,)*m]==dims[e]
    return result,dims


def main():
    assert __debug__
    for m,pmax in ((3,5),(4,5),(5,5),(6,5),(7,4)):
        cases=values=terms=total=0
        for p in range(1,pmax+1):
            for nu in parts(p):
                limit=min(p,m-nu[0])
                if limit<1:
                    continue
                model,nt=predicted(m,nu,limit)
                data,dims=actual(m,nu,limit)
                for e in range(1,limit+1):
                    for cycle in parts(m):
                        assert data[e,cycle]==model[e,cycle], (m,nu,e,cycle,data[e,cycle],model[e,cycle])
                        values+=1
                    cases+=1
                terms+=nt
                total+=sum(dims.values())
        print('m',m,'pmax',pmax,'layers',cases,'character values',values,
              'profile terms',terms,'rank sum',total,flush=True)


if __name__=='__main__':
    main()
