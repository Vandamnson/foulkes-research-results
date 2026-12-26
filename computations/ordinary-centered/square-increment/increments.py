"""Compute the positive character in the two tails. Compare with finite mixed coefficients."""
from pathlib import Path
import sys
base=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(base/'hook-projection'))
from small import cache,coef,parts,raw
from finite import down


def modes(j,x,y,loss):
    if not loss and x and y:yield (0,1,1)
    for m in range(2 if loss else 1,j+1):
        for p in range(1+min(x,m if loss else m+1)):
            for q in (range(m,m+1) if loss else range(1+min(m+1,y))):
                if q>y or (m==1 and max(p,q)<2):continue
                yield m,p,q


@cache
def positive(j,x,y,loss=False):
    # Euler recursion with positive grading m+p+q on each generator.
    k,g=sum(x),sum(y)
    D=j+k+g
    if not D:return 1
    total=0
    for m,p,q in modes(j,k,g,loss):
        for l in range(1,D//(m+p+q)+1):
            if l*m>j or l*p>k or l*q>g:break
            for u,a in down(x,l,p):
                for v,c in down(y,l,q):
                    total+=(m+p+q)*a*c*positive(j-l*m,u,v,loss)
    assert total>=0 and total%D==0
    return total//D


def verify(g,delta,cap):
    j=g-delta
    b=2*((max(2*(g+1)+2,j+cap+g,cap+g+3,2*cap-j)+1)//2)
    labels=nonzero=losses=0
    for y in parts(g,g,g):
        for k in range(cap+1):
            for x in parts(k,k,k):
                alpha=(b+j-k,)+x
                beta=(b-delta,)+y
                assert beta[0]>=y[0] and alpha[0]>=max(x,default=0)
                assert len(alpha)+len(beta)<=b-1 and b>=j+k+g
                v=positive(j,x,y)
                F=coef(b,alpha,beta)-coef(b-1,alpha,beta)
                assert F==v,(b,alpha,beta,v,F)
                labels+=1
                nonzero+=v>0
                if not delta:
                    z=positive(j,x,y,True)
                    assert v>=z
                    losses+=z>0
    print('g delta b',g,delta,b,'tail cap',cap,'labels',labels,'positive',nonzero,'positive loss',losses)
    raw.cache_clear()


if __name__=='__main__':
    for g in range(1,5):
        for d in (0,1):
            verify(g,d,3*g-2*d if g<=3 else g)
