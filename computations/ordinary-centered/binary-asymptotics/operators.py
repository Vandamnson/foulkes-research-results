"""Exact tests of the labeled expansion, using rational arithmetic throughout."""
from collections import defaultdict
from fractions import Fraction as Q
from functools import cache
from math import factorial as fac, comb, prod
from pathlib import Path
import sys

sys.path.insert(1, str(Path(__file__).resolve().parent.parent / 'common-roots'))
from cluster import parts, G
from full import chi, classes, strips, branch


def geom(n,q):
    return Q(n) if q==1 else (1-q**n)/(1-q)


def evaluate(values,q):
    v=0
    for x in reversed(values):
        v=v*q+x
    return v


def full_weyl(l,c,nu,q):
    # h_l[h_c], cross factors included, before throwing out nondominant weights
    return sum((-1)**(i+j)*q**(-j)*evaluate(branch(l,c,beta),q)
               for alpha,i in strips(nu) for beta,j in strips(alpha))


def covariates(a,b,q):
    t=geom(a,q)*geom(b,q)/geom(a+b,q)
    delta=q**a*geom(b-a,q)/(t*geom(a+b,q))
    return t,delta


def times(poly,other,depth):
    out=[Q(0)]*(depth+1)
    for i,x in enumerate(poly):
        for j,y in enumerate(other[:depth+1-i]):
            out[i+j]+=x*y
    return out


def logarithm(z):
    # formal log through z's last available coefficient, constant normalized to one
    assert z[0]==1
    out=[Q(0)]*len(z)
    for n in range(1,len(z)):
        out[n]=z[n]-sum(j*out[j]*z[n-j] for j in range(1,n))/Q(n)
    return out


def labeled(a,b,q,limit,depth):
    """Target orientation. Return pair (untruncated at z=1, coefficients through depth).
    Choose the block containing the least unused label, then expand marked subsets.
    No factorial group algebra products are needed because blocks are disjoint.
    """
    T,delta=covariates(a,b,q)
    uv=geom(b,q)/geom(a+b,q)
    ops=[defaultdict(Q) for _ in range(limit+1)]
    # (cycle type, #marked, bookkeeping degree) -> weight
    ops[0][(),0,0]=Q(1)
    for n in range(1,limit+1):
        ops[n][(n,),0,n]=-fac(n-1)*(1+q**(-n))/T**n
        for k in range(1,n+1):
            if n%k:continue
            h=n//k
            B=geom(a-h+1,q**k)/geom(a,q)
            base=Q(fac(n),k)*T**(1-n)*uv**(k-1)*B
            for rho,den in classes(h):
                ops[n][tuple(k*t for t in rho),k,n-1]+=base/den
    pieces=[{((),0,0):Q(1)}]
    for m in range(1,limit+1):
        acc=defaultdict(Q)
        for n in range(1,m+1):
            choices=comb(m-1,n-1)
            for (r,j,h),v in ops[n].items():
                for (s,i,k),u in pieces[m-n].items():
                    acc[tuple(sorted(r+s,reverse=True)),j+i,h+k]+=choices*v*u
        pieces.append(acc)
    # Newton differences of log A by taking ratios
    increments=[geom(b-i,q)*geom(a+b,q)/(geom(b,q)*geom(a+b-i,q))
                for i in range(limit)]
    assert increments[0]==1
    differences=increments[:]
    factors={}
    for h in range(2,limit+1):
        differences=[b0/a0 for a0,b0 in zip(differences,differences[1:])]
        factors[h]=differences[0]-1
    interactions=[]
    for j in range(limit+1):
        total=Q(1)
        low=[Q(1)]+[Q(0)]*depth
        for h in range(2,j+1):
            power=comb(j,h)
            total*=(1+factors[h])**power
            if h-1>depth:continue
            factor=[Q(0)]*(depth+1)
            for i in range(0,min(power,depth//(h-1))+1):
                factor[(h-1)*i]=comb(power,i)*factors[h]**i
            low=times(low,factor,depth)
        assert total==prod(increments[:j])
        interactions.append((total,low))
    ans={}
    for m in range(1,limit+1):
        for nu in parts(m):
            f=chi(nu,(1,)*m)
            val=Q(0)
            coeff=[Q(0)]*(depth+1)
            for (rho,j,k),weight in pieces[m].items():
                z1,lo=interactions[j]
                scale=weight*chi(nu,rho)/f
                val+=scale*z1
                for h in range(k,depth+1):
                    coeff[h]+=scale*lo[h-k]
            ans[nu]=val,logarithm(coeff)
    return ans


def test_operators():
    depth=3
    counts=[0]*5
    for a,b,q,limit in [(6,7,Q(1),6),(6,9,Q(2,3),6),(7,8,Q(5,4),5),
                        (8,10,Q(1),7),(8,11,Q(13,14),6)]:
        target=labeled(a,b,q,limit,depth)
        source=labeled(b,a,q,limit,depth)
        T,delta=covariates(a,b,q)
        g=evaluate(G(a,b),q)
        for nu in target:
            m=sum(nu)
            f=chi(nu,(1,)*m)
            scale=g*T**m*f/fac(m)
            for k,(l,c,computed) in enumerate([(b,a,target),(a,b,source)]):
                assert computed[nu][0]*scale==full_weyl(l,c,nu,q),(a,b,nu,q,k)
                counts[0]+=1
            sign=(1,)*m
            if nu==sign:
                assert target[nu][0]==source[nu][0]
                counts[1]+=1
            if m>=2:
                J=comb(m,2)*(1+Q(chi(nu,(2,)+(1,)*(m-2)),f))
                def diff(x):return target[x][1][1]-source[x][1][1]
                assert diff(nu)-diff(sign)==J*delta*(2/(1+q)-1/(q*T)),(nu,a,b,q,diff(nu)-diff(sign),J*delta*(2/(1+q)-1/(q*T)))
                counts[2]+=1
        # Recover the nonidentity conjugacy coefficients of the central logarithm
        # by orthogonality, both orientations, and check their transposition support.
        for m in range(1,limit+1):
            for rho in parts(m):
                for h in range(1,depth+1):
                    if m-len(rho)<=h:continue
                    for vals in (target,source):
                        assert sum(chi(nu,(1,)*m)*chi(nu,rho)*vals[nu][1][h]
                                   for nu in parts(m))==0
                        counts[3]+=1
            counts[4]+=1
    print("oriented Weyl evaluations",counts[0])
    print("exact column cancellations",counts[1])
    print("degree-one log differences after sign subtraction",counts[2])
    print("log support zeros through degree three",counts[3])
    print("sizes including repeats",counts[4])


if __name__=='__main__':
    if not __debug__:raise RuntimeError('enable assertions')
    test_operators()

