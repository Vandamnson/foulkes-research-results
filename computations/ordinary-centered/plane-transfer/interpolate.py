"""Compare (11) with solving (10) directly for all coefficient polynomials."""
from math import comb
from random import Random
from ranks import rank,prime
assert __debug__

def moments(A,B,L):
    N=len(A)
    c=[]
    for j,b in enumerate(B):
        denominator=1
        for h,x in enumerate(B):
            if j!=h:
                denominator=denominator*(b-x)%prime
        c.append(pow(denominator,-1,prime))
    M=[{(i,h):v*pow(a,i,prime)*pow(b,h,prime)%prime
         for i in range(N-L-1) for h in range(N-L-1-i)}
       for a,b,v in zip(A,B,c)]
    return N-rank(M)

def direct(A,B,L,r):
    N=len(A)
    # Unknowns are the coefficients of f_i, including those of f_0.
    # Rows are (i,k) for i>0. For degree at least N-1 all values
    # interpolate, so that block has no effect on f_0.
    top=min(r,N-L-2)
    mat=[]
    for c in range(L+1):
        mat.append({(i,k):-pow(b,c,prime)*pow(a,i,prime)%prime
                    for i in range(1,top+1) for k,(a,b) in enumerate(zip(A,B))})
    for i in range(1,top+1):
        for c in range(L+i+1):
            mat.append({(i,k):pow(b,c,prime) for k,b in enumerate(B)})
    # Uniqueness for fixed f_0 follows since every retained degree is <N.
    return len(mat)-rank(mat)

def check():
    rng=Random(227)
    runs=blocked=extra=boundary=0
    for d in range(4,36):
        for t in range((d-3)//2+1):
            N=d-t-1
            s=N-t
            assert s>=2
            for trial in range(10):
                A=rng.sample(range(1,prime),N)
                B=rng.sample(range(1,prime),N)
                free=moments(A,B,t)
                if free==max(N-comb(s,2),0):
                    break
            else:
                raise AssertionError((d,t))
            assert direct(A,B,t,d-2)==free
            runs+=1
            blocked+=not free
            extra+=bool(not free and 3*t>d-4)
            boundary+=comb(s,2)==N
    print('direct vs moment systems mod',prime,'pairs',runs,'forced zero',blocked,
          'beyond 3t <= d-4',extra,'equal row and column counts',boundary)
    for s in range(3,16):
        d=(s-1)**2
        t=s*(s-3)//2
        N=d-t-1
        assert N==comb(s,2)
        for trial in range(10):
            A=rng.sample(range(1,prime),N)
            B=rng.sample(range(1,prime),N)
            if moments(A,B,t)==0:
                break
        else:
            raise AssertionError(s)
        print('square test',s,'d',d,'t',t,'full rank',N)

def family():
    for s in range(7,408,4):
        d=(s-1)**2
        a=d+1
        n=s*(s-3)//4
        k=d//32
        c=d-2-4*k
        w=2+c*(a//3)
        assert n+3<=a and c>0 and c%2==0
        top=(a*d-2*w-2*n-4*k+2,w+4*k+2,w+2)
        assert top[0]>=top[1]>=top[2]>4
        assert sum(top)+4*n+2*(a-3-n)==a*(a+1)
        assert s==a-4*n-2 and comb(s,2)==a-2*n-2
        assert w+4*k>=a-1 and 2*w+4*k>=a*(a-1)//2
        if s==7:
            assert top==(592,368,364) and n==7 and a-3-n==27
    print('family parameters checked for 101 values of s from 7 through 407')

if __name__=='__main__':
    check()
    family()
