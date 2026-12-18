"""Unsymmetrized lower restriction by direct Weyl extraction and stabilizer traces.
Use X_i = lambda_i/(lambda_i+a) for i=2,3 to make the tests rational.
"""
from fractions import Fraction as Q
from math import factorial,prod
from functools import cache
from pathlib import Path
import sys
base=Path(__file__).resolve().parent.parent
sys.path.insert(0,str(base/'signed-integral'))
from reassembly import part,choices,integer_weight_trace
from cycles import centralizer
from mixed import perms,direct
from cycle import weight,alpha
from moments import contents
assert __debug__


@cache
def ordinary(a,b,beta):
    data={}
    for u in alpha(a*b-sum(beta),3):
        val=0
        for shift,sign in perms(len(beta)):
            v=tuple(x+y for x,y in zip(beta,shift))
            if v and min(v)<0: continue
            val+=sign*weight(a,b,tuple(sorted(u+v,reverse=True)))
        assert val>=0
        data[u]=val
    return data


@cache
def H(d,l,x,y):
    if d<0: return Q()
    return sum((x**(l*u)*y**(l*v) for _,u,v in alpha(d,3)),Q())


def cycles(a,b,beta,x,y):
    answer=Q()
    negatives=0
    for pi in part(a,a):
        val=Q()
        for k in choices(pi,sum(beta)):
            tr=integer_weight_trace(beta,tuple(sorted((l,j) for l,j in zip(pi,k) if j)))
            negatives+=int(tr<0)
            val+=tr*prod(H(b-j,l,x,y) for l,j in zip(pi,k))
        answer+=val/centralizer(pi)
    return answer,negatives


def run():
    count=positive=neg=ties=0
    for a,b in [(3,4),(3,5),(4,5),(4,6),(5,6)]:
        for beta in ((),(1,),(2,),(1,1),(2,1),(2,2)):
            if len(beta)>a-3: continue
            m=a*b-sum(beta)
            tab=ordinary(a,b,beta)
            J=sum(contents(beta,a).values())
            for v in (max(beta or (1,)),m//4,m//3):
                for u in sorted({v,(m-v)//2}):
                    lam=(m-v-u,u,v)+beta
                    assert tuple(sorted(lam,reverse=True))==lam
                    x,y=Q(u,u+a),Q(v,v+a)
                    actual,negatives=cycles(a,b,beta,x,y)
                    other=sum(c*x**p*y**q for (_,p,q),c in tab.items())
                    assert actual==other
                    S=direct(a,b,lam)
                    D=1/((1-x)*(1-y))
                    bound=J*prod(D+i for i in range(a))/factorial(a)
                    assert S*x**u*y**v<=actual<=bound
                    assert sum(D**len(pi)/centralizer(pi) for pi in part(a,a))==bound/J
                    count+=1
                    positive+=int(S>0)
                    neg+=negatives
                    ties+=int(u==v)
    print('Exact source restrictions:',count,'positive sources:',positive,'tied:',ties)
    print('Negative stabilizer trace terms encountered:',neg)
    assert neg and positive


if __name__=='__main__':
    run()
