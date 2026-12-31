"""Exact two-row tests of Graph.md and Chains.md with a nonuniform correction.
Uses the binary trace extractor in tworow.py, independent of the GT changes.
"""
from fractions import Fraction
from math import comb
from tworow import K, projected, bridges

def sample(n,r,s,J):
    m=n-r
    ell=2*(m//2)
    q=31*(n-1)-36
    D0=2*q*(n-3)
    gamma=[q*(n-3)]*3+[q]*(n-3)
    assert max(gamma)<=D0 and sum(gamma)==2*D0 and len(set(gamma))==2
    H=D0+ell*J*(s+1)
    c=3*H
    if n*c%2: c+=1
    u=n*c//2
    initial=[u-((n-2)*s)//2,u-((n-2)*s+1)//2]+[s]*(n-2)
    assert sum(initial)==2*u and min(sum(initial[:j])-j*c for j in range(1,n))>=2*H
    N=(u-m*s-1)//H
    B=2*r-1
    assert N>=2*B
    shifted=[initial[0]-H,initial[1]-H]+[s]*(n-2-ell)+[s+2*J*(s+1)]*ell
    inp=K(initial,u)
    after=K(shifted,u-D0)
    raw=K([c-g for g in gamma],u-D0)
    b=ell-2
    W=Fraction((2*J+1)**b,b*(J*b+1))
    assert raw>=after>=inp*bridges(b,J)>=inp*W>0
    results=projected(n,c,u)
    for order,dim in results:
        assert order*dim>=raw
        assert dim>=inp*W/(2*comb(r,2)*order)
    if J>50:
        print('n',n,'J',J,'u',u,'uniform degree',c,'input',inp,
              'lemma bound relative to input',W/(2*comb(r,2)*results[0][0]),
              'symmetric',results[0][1],'alternating',results[1][1])
    return len(results)

if __name__=='__main__':
    counts = [sample(n,2,s,J) for n in range(6,14)
              for s,J in ((0,1),(1,2),(2,3),(3,17))]
    counts += [sample(6,2,1,1440),sample(10,2,1,100)]
    print('quadratic correction cases',len(counts),'character comparisons',sum(counts))
