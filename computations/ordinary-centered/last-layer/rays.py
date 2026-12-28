"""At D=3,5,7,9 test the entire infinite n-range by partial fractions."""
from itertools import chain
from functools import cache
from math import comb,lcm
import sys
sys.path.insert(0,'../hook-coefficients')
from narrow import roots,subset_counts
assert __debug__
START=220

def height(t,D):
    return max(2*t+4,(D*D-1)//4+2 if t==1 else 0)

def factors(t,D):
    k=t+2
    p=D+t
    yield -1,0,0,tuple(range(-1,k-1))+tuple(range(1,p+1)),tuple(range(2,k+1))+tuple(range(2,p+1))
    for i in range(2):
        yield (-1)**i,t+1,-2*(t+1)+k*i,tuple(range(1,D))+(t,),tuple(range(1,D))
    for i in range(2):
        for j in range(2):
            yield (-1)**(i+j+1),t+2,-(2*t+3)+i*(t+3)+j*(t+1),tuple(range(1,D-1)),tuple(range(1,D-1))

@cache
def setup(t,D):
    slope=D+2*t+2
    const=-2*t-2
    polys={}
    for sign,shift,delta,I,J in factors(t,D):
        if J not in polys:polys[J]=roots(J+(1,))
    q=lcm(*(row[-1] for row in polys.values()))
    degree=D+2*t-1
    rows=[]
    for sign,shift,delta,I,J in factors(t,D):
        p,e,den=polys[J]
        assert len(p)<=degree+1
        for i,cnt in enumerate(subset_counts(I)):
            val=sign*(-1)**i
            m=slope-2*(shift+i)
            assert m%2
            if m<0:
                assert m*START+const-2*(delta+min(cnt))<0
                continue
            assert m*START+const-height(t,D)-2*(delta+max(cnt))>=0
            moments=[sum(v*(const-2*(delta+s))**j for s,v in cnt.items()) for j in range(len(p))]
            coeff=[(val*u-v)*2**(degree-j)*(q//den) for j,(u,v) in enumerate(zip(p,e))]
            poly=[sum(comb(i,j)*moments[i-j]*coeff[i] for i in range(j,len(coeff))) for j in range(len(coeff))]
            rows.append((m,poly))
    return degree,rows

def check(t,D,h):
    degree,rows=setup(t,D)
    # Twice each partial fraction argument has the form m*n-h+constant.
    # Check every Taylor coefficient in n-START.
    result=[0]*(degree+1)
    for m,poly in rows:
        x=m*START-h
        for j in range(len(poly)):
            result[j]+=m**j*sum(comb(i,j)*x**(i-j)*poly[i] for i in range(j,len(poly)))
    return min(result)>0

if __name__=="__main__":
    for D in range(3,10,2):
        count=0
        for t in range(1,(D+1)//2):
            for h in range(2,height(t,D)+1):
                assert check(t,D,h),(D,t,h)
                count+=1
        print("D",D,"from",START,"inequalities",count)
