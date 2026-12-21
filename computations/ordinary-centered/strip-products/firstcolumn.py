"""Verify the square-tail certificate by a one-column evaluation of the loss."""
from functools import cache
from math import factorial, perm
from pathlib import Path


def classes(n,limit=None):
    # Choose the set of longest cycles, then recurse on shorter lengths.
    if not n:
        yield (),1
        return
    for size in range(min(n,limit or n),0,-1):
        for num in range(1,n//size+1):
            blocks=perm(n,size*num)//(size**num*factorial(num))
            rest=n-size*num
            if size==1 and rest:
                continue
            for smaller,count in classes(rest,size-1):
                yield (size,)*num+smaller,blocks*count


def complete(pi,M):
    # Formal division by det(1-t P_pi). Store nonzero recurrence terms.
    q=[1]
    for d in pi:
        q=[u-v for u,v in zip(q+[0]*d,[0]*d+q)]
    support=[(j,-v) for j,v in enumerate(q) if j and v]
    h=[0]*(M+1)
    h[0]=1
    for i in range(1,M+1):
        h[i]=sum(c*h[i-j] for j,c in support if j<=i)
    return h


def two_dets(pi,mu,a):
    r=len(mu)
    h=complete(pi,mu[0]+r)
    def H(i):
        return h[i] if i>=0 else 0
    def C(i):
        return H(i)-H(i-1)

    # Both determinants have the same columns after the first.
    mat=[[C(u-i+j) for j in range(r)] for i,u in enumerate(mu)]
    @cache
    def minor(mask):
        if not mask:
            return 1
        j=r-mask.bit_count()
        val=0
        sgn=1
        left=mask
        while left:
            bit=left & -left
            i=bit.bit_length()-1
            v=mat[i][j]
            if v:
                val+=sgn*v*minor(mask^bit)
            left^=bit
            sgn=-sgn
        return val

    whole=(1<<r)-1
    cof=[(-1)**i*minor(whole^(1<<i)) for i in range(r)]
    minor.cache_clear()
    first=sum(mat[i][0]*c for i,c in enumerate(cof))
    loss=sum(H(mu[i]-i-a-1)*c for i,c in enumerate(cof))
    return first,loss


def sums(n,mu,a):
    total=weight=loss=types=0
    for pi,c in classes(n):
        inc,cost=two_dets(pi,mu,a)
        total+=c*inc
        loss+=c*cost
        weight+=c
        types+=1
    assert weight==factorial(n) and total%weight==loss%weight==0
    return total//weight,loss//weight,types


def run():
    transcript=(Path(__file__).resolve().parent/"rectangles.txt").read_text().splitlines()
    for k in (4,5,6):
        a=k*k
        mu=(k**3,k**3)+(k,)*k
        prev,cost,r=sums(a,mu,a)
        nex,_,s=sums(a+1,mu,a)
        D=nex-prev
        index=next(i for i,row in enumerate(transcript) if row.startswith(str(a)+" "))
        vals=[int(transcript[index+j].split()[-1]) for j in (1,2,3)]
        assert [D,cost,D-cost]==vals
        print("a, cycle types at a and a+1, D-Z",a,r,s,D-cost)
        if k==6:
            assert D>cost>0
            print("I_a",prev)
            print("I_(a+1)",nex)
            print("Z",cost)


if __name__=="__main__":
    run()
