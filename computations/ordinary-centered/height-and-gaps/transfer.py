"""Leading transfer collisions and full differential checks over Q."""
from itertools import combinations, product
from math import comb
from pathlib import Path
import sys
assert __debug__
root=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(root/'veronese-transfer'))
from operators import change, multiply, derivative, rank
from singleton import operators, apply, linear_deps, joint


def polynomial(tau,e):
    F={(1,)*e:1}
    for v in tau:
        A={}
        for j in range(v):
            key=tuple(sorted((v-j,1+j)))
            A[key]=A.get(key,0)+(-1)**j*comb(v-1,j)
        F=multiply(F,A)
    assert not derivative(F)
    top=max(F,key=lambda w:w[::-1])
    assert top==tuple(sorted(tau+(1,)*(e+len(tau))))
    assert F[top]==2**len(tau)
    return F


def monomials(omega,wt,last=None):
    if not omega:
        yield wt,()
        return
    for ex in product(*(range(min(j,omega[0])+1) for j in wt)):
        if sum(ex)!=omega[0] or (last and ex<last):
            continue
        rest=tuple(x-y for x,y in zip(wt,ex))
        same=(len(omega)>1 and omega[1]==omega[0])
        for u,parts in monomials(omega[1:],rest,ex if same else None):
            yield u,tuple(sorted((ex,)+parts))


def collision(output,s,x,tail):
    # In this isolated tensor product the available defect is
    # 1 + number of old factors - height.
    m=x+sum(output)-sum(tail)
    lam=(m,)+tail
    K=1+len(output)-2*s-len(lam)
    assert K>=0 and x>=len(output)-2*s
    cols=[]
    stats=[]
    for tau in sorted(set(combinations([v for v in output if v>1],s))):
        omega=list(output)
        for v in tau:
            omega.remove(v)
            omega.remove(1)
        def highest(key):
            return {k:v for k,v in operators(key).items() if k[0]=='E'}
        basis=list(linear_deps((v,highest(v)) for v in monomials(omega,lam)))
        lead={tuple(sorted(tau+(1,)*s)):1}
        images=[change(lead,v) for v in basis]
        assert rank(images)==len(basis)
        for col in images:
            assert col and not apply(highest,col)
        stats.append((tau,len(images)))
        cols.extend(images)
    joint_rank=rank(cols)
    assert cols and comb(s+K,s)*joint_rank>=len(cols)
    print('out',output,'x',x,'type',lam,'peak ranks',stats,
          'sum',len(cols),'joint',joint_rank,'maximum use',comb(s+K,s))
    return joint_rank<len(cols)


def kernels():
    for tau in [(3,),(5,),(3,3),(3,5)]:
        for e in range(4):
            polynomial(tau,e)
    for v in range(3,100,2):
        polynomial((v,),0)
    print('formal derivatives and leading coefficients',65)
    for tau,e in [((3,),0),((5,),1),((3,3),0),((3,5),2)]:
        F=polynomial(tau,e)
        x=4
        p=x+e+sum(v+1 for v in tau)
        rank_sum=0
        for extra in [(4,1),(3,2),(3,1,1)]:
            shape=(p+extra[0],)+extra[1:]
            basis=joint(p,3,4,shape)
            cols=[change(F,v) for v in basis]
            assert rank(cols)==len(basis)
            for col in cols:
                assert col and not apply(operators,col)
            rank_sum+=len(cols)
        print('peaks',tau,'extra linear',e,'joint kernel rank',rank_sum)
        assert rank_sum


if __name__=='__main__':
    kernels()
    seen=False
    for tail in [(2,1),(3,2),(4,),()]:
        seen|=collision((1,3,5,7),1,3,tail)
    for tail in [(2,1),(4,),()]:
        seen|=collision((1,1,3,3,5,7),2,3,tail)
    assert seen
