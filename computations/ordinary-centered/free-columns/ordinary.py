"""Check the comparison, including the plateau and the stable character."""
from pathlib import Path
import sys
base=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(base/'hook-projection'))
from small import coef,raw
from finite import down,cache


@cache
def stable(x,y):
    # Logarithmic derivative in total excess degree. The generators are
    # precisely h_l h_l for l>=2, and j is the Adams index.
    m=sum(x)
    assert m==sum(y)
    if not m:return 1
    v=0
    for l in range(2,m+1):
        for j in range(1,m//l+1):
            for a,u in down(x,j,l):
                for b,w in down(y,j,l):
                    v+=l*u*w*stable(a,b)
    assert v>=0 and v%m==0
    return v//m


def compare(b,delta,alpha,gamma,target=True):
    beta=(b-delta,)+gamma
    k=b-gamma[0]
    n=k-len(alpha)
    o=sum(min(i,j) for i,j in zip(alpha,beta))
    m=sum(alpha)
    assert m==sum(beta) and b%2==0
    assert n>=max(5,len(gamma)+2) and k>=10 and (k>=24 or 2*n>=k)
    assert m+o<=2*k+1
    h=stable(alpha,beta)
    values=[coef(q,alpha,beta) for q in range(k,b+1)]
    assert values==[h]*len(values)
    print('b delta k N',b,delta,k,n,'alpha gamma',alpha,gamma,'slack',2*k+1-m-o,'site values',values)
    if target:
        t=coef(b,alpha,(b,)+beta)
        assert t>=h
        print('target',t)
    raw.cache_clear()


if __name__=='__main__':
    compare(12,0,(5,4,4),(1,))
    compare(12,0,(5,4,3,2),(2,))
    compare(12,0,(4,4,4,2),(2,))
    compare(12,1,(4,4,3,3),(2,1))
    compare(14,1,(4,4,4,4),(3,))
    compare(16,0,(5,5,5,4),(3,))
