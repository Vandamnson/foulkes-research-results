"""Check the Gaussian orbital normalization and finite-height reductions."""
from math import prod,factorial as fact
from fractions import Fraction as Q
assert __debug__


def det(A):
    a=[list(map(Q,row)) for row in A]
    out=1
    for i in range(len(a)):
        if not a[i][i]:
            j=next((j for j in range(i+1,len(a)) if a[j][i]),None)
            if j is None: return 0
            a[i],a[j]=a[j],a[i]
            out=-out
        row=a[i]
        u=row[i]
        out*=u
        for r in a[i+1:]:
            t=r[i]/u
            for j in range(i,len(a)):
                r[j]-=t*row[j]
    return out


def moment(t,h):
    # E X^h e^(t X) / E e^(t X) for a standard real Gaussian X.
    u,v=1,t
    for i in range(h):
        u,v=v,t*v+(i+1)*u
    return u


def normalizers():
    count=0
    for r in range(2,15):
        gram=[[int(i==j)-Q(1,r) for i in range(r-1)] for j in range(r-1)]
        assert det(gram)==Q(1,r)
        A=[[moment(0,i+j) for j in range(r)] for i in range(r)]
        assert fact(r)*det(A)==prod(fact(i) for i in range(1,r+1))
        for d in (1,2,3,4):
            y=[Q(i**d-i*d+3*i,5) for i in range(r)]
            # Use a strictly increasing test list.
            y=[x+2*i for i,x in enumerate(y)]
            y=[x-sum(y)/r for x in y]
            assert all(x<z for x,z in zip(y,y[1:]))
            M=[[moment(t,h) for h in range(r)] for t in y]
            # Expand the determinant in the orbital Fourier integral and integrate
            # each Gaussian separately, stripping off the common exponential.
            assert det(M)==prod(y[j]-y[i] for i in range(r) for j in range(i+1,r))
            count+=1
    print('Gaussian moment determinants:',count,'quotient and scalar constants:',13)


def divisors():
    lo=hi=0
    for b in range(3,251):
        for a in range(2,b):
            for r in range(2,a):
                if a*b%r: continue
                L=a*b//r
                F=max(1,Q(L-a,b))
                w=Q(r*(L-a)**2+(b-r)*a*a+L*r*(b-r),b*b-1)/F**2
                if 2*r<=b:
                    assert w>=Q(r,2)
                    lo+=1
                else:
                    assert (a-r)*(b-r)%r==0 and (b-r)**2>=r
                    assert w>=Q(b-r,2)
                    hi+=1
    print('Divisible heights below the source rank:',lo,'short,',hi,'tall')


if __name__=='__main__':
    normalizers()
    divisors()

