"""Check the two-variable Casimir identities at exact rational argument pairs."""
from collections import Counter
from fractions import Fraction as Q
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent.parent/'balanced-flags'))
from check import pts,dim,branch,info
assert __debug__


def h(q):
    y=(q+1)/(q-1)
    dy=(1-y*y)/2
    return y,dy,-y*dy


def apply(T,n,Z,V,U,A=True,order=2):
    # T is a jet of partial derivatives, index 0 for z and 1 for t.
    ans={}
    for i in range(order+1):
        for j in range(order+1-i):
            ans[i,j]=T[i+2,j] if A else T[i,j+2]
            for a in range(i+1):
                for b in range(j+1):
                    p=T[i-a+1,j-b]
                    q=T[i-a,j-b+1]
                    if A:
                        val=(Z[a]*((n-1)*p+q) if b==0 else 0)+U[a+b]*(-1)**b*(p-q)
                    else:
                        val=V[b]*((n-1)*q+p) if a==0 else 0
                    ans[i,j]+=(2 if i==2 and a==1 or j==2 and b==1 else 1)*val
    return ans


def verify(x,q,s):
    n=len(x)
    m=n-2
    d,_,_,v=info(x)
    c=(n*n-1)*v
    counts=Counter()
    f1=f2=0
    for y in branch(x):
        k=sum(x)-sum(y)
        gap=c-n*(n-2)*info(y)[3]-(k-d)**2/(n-1)
        for z in branch(y):
            l=sum(y)-sum(z)
            val=dim(z)*q**k*s**l
            counts[k,l]+=val
            f1+=gap*val
            f2+=gap*gap*val
    T={(i,j):sum(val*(k-d)**i*(l-d)**j for (k,l),val in counts.items())
               for i in range(5) for j in range(5-i)}
    H,V,U=h(q),h(s),h(q/s)
    def op(F,a,order=2):
        return apply(F,n,H,V,U,a,order)
    A=op(T,True)
    B=op(T,False)
    AA=op(A,True,0)[0,0]
    AB=op(B,True,0)[0,0]
    BA=op(A,False,0)[0,0]
    assert A[0,0]==f1
    C=c*T[0,0]-A[0,0]-B[0,0]
    predicted=AA+AB-BA-2*H[1]*(T[2,0]+T[1,1]+C)-m*H[2]*((m+1)*T[1,0]+T[0,1])
    assert predicted==f2,(x,q,s,predicted,f2)
    return len(counts)


if __name__=='__main__':
    tests=levels=0
    for n in range(3,8):
        for size in range(12):
            for x in pts(size,size,n):
                for q,s in [(Q(3,2),Q(5,4)),(Q(2,3),Q(4,3))]:
                    levels+=verify(x,q,s)
                    tests+=1
    print('Two-coordinate radial tests:',tests,'label and angle choices,',levels,'level pairs')

