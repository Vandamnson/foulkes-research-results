"""Exact kernels in three positive brackets. Use binary highest spaces
for every constituent of V_v V_2, then reconstruct equivariant lifts
by lowering. Also test products using separate peak and linear donors.
"""
from collections import Counter
from fractions import Fraction
from math import comb
from pathlib import Path
import sys
assert __debug__
root=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(root/'height-and-gaps'))
from transfer import joint, operators, apply, rank


def leading(poly,v):
    return {k:a for k,a in poly.items() if max(map(sum,k[1]))==v}


def lower(key):
    donor,sites=key
    assert not sum(donor)
    out=Counter()
    for j,(x,y) in enumerate(sites):
        if x:
            slots=sites[:j]+sites[j+1:]+((x-1,y+1),)
            out[donor,tuple(sorted(slots))]+=x
    return out


def clean(c):
    return {k:v for k,v in c.items() if v}


def combine(c,b,t):
    a=Counter(c)
    for k,v in b.items():
        a[k]+=v*t
    return clean(a)


def lift(v,whole=False):
    piv={}
    mask=[]
    for j in range(3):
        wt=(v+2-j,j)
        src=joint(0,3,v,wt)
        cols=[c for c in src if leading(c,v)]
        mask.append(rank([leading(c,v) for c in cols]))
        if not whole:
            continue
        assert cols
        p=cols[0]
        for t in range(wt[0]-wt[1]+1):
            assert p
            assert not any(k[0]=='D' for k in apply(operators,p))
            value=p
            while leading(value,v):
                first=min(leading(value,v))
                coeff=value[first]
                if first not in piv:
                    piv[first]={k:Fraction(x,coeff) for k,x in value.items()}
                    break
                value=combine(value,piv[first],-coeff)
            else:
                raise AssertionError('dependent prescribed term')
            p=apply(lower,p)
        assert not p
    if whole:
        assert len(piv)==3*(v+1)
        for k in sorted(piv,reverse=True):
            for r,a in leading(piv[k],v).items():
                if k!=r:
                    piv[k]=combine(piv[k],piv[r],-a)
            assert leading(piv[k],v)=={k:1}
            assert not any(k[0]=='D' for k in apply(operators,piv[k]))
        # Check both off-diagonal Lie operators on the recovered lift.
        for key,target in piv.items():
            for direction in (-1,1):
                def move(k):
                    if direction==-1:
                        return lower(k)
                    return {(x,b):a for (tag,j,x,b),a in operators(k).items()
                            if tag=='E'}
                assert apply(move,target)==apply(lambda k:piv[k],move(key))
    return mask,piv


def bracket(p,x):
    return (x,p-x)


def split(p,r,x):
    for i in range(max(0,x-r),min(p,x)+1):
        yield bracket(p,i),x-i,comb(x,i)*comb(p+r-x,p-i)


def separate(v,piv):
    # Polarize distinct donors of degrees X+v and Y+2, with an old
    # linear bracket. The two receiving linear brackets are symmetric.
    # The full product and leading map are computed separately.
    X,Y=2,3
    target=[]
    lead=[]
    for x in range(X+v+1):
        for y in range(Y+3):
            for i in range(2):
                full=Counter()
                high=Counter()
                for left,p,b in split(X,v,x):
                    for right,q,d in split(Y,2,y):
                        key=((0,0),tuple(sorted((bracket(v,p),)+
                               ((1,0),)*q+((0,1),)*(2-q))))
                        old=(bracket(1,i),)
                        high[left,right,tuple(sorted(key[1]+old))]+=b*d
                        for (zero,parts),coeff in piv[key].items():
                            full[left,right,tuple(sorted(parts+old))]+=b*d*coeff
                def derivative(row):
                    a,b,parts=row
                    return {(j,a,b,new):d for (tag,j,c,new),d in
                            operators(((0,0),parts)).items() if tag=='D'}
                full=clean(full)
                assert not apply(derivative,full)
                assert {k:t for k,t in full.items() if max(map(sum,k[2]))==v}==high
                lead.append(high)
                target.append(full)
    assert rank(lead)==len(lead)
    print('separate donors, v',v,'full kernel products',len(target),
          'leading rank',rank(lead))


if __name__=='__main__':
    for v in range(3,13):
        mask,piv=lift(v,whole=v in (5,6,7,8))
        print('peak',v,'leading highest ranks',mask,'lifted monomials',len(piv))
        if v>=5:
            assert mask==[1]*3
        if piv:
            separate(v,piv)
