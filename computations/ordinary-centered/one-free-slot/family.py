"""Check both bounds, both determinant powers and the binary multiplicity certificate."""
from math import comb
assert __debug__


def run(n,m):
    assert n<=m<=3*n-2
    a=12*n
    b=16*n-2
    g=b-a
    t=4*n
    h=a-1
    d=b-t
    e=a-t-2
    assert g+2==t==max(5,g+2)
    lam=(132*n*n-16*n-6*n*m,6*n*m+8*n)+(6*n,)*(6*n-2)+(t,)*(6*n-1)
    assert len(lam)==h and sum(lam)==a*b and sorted(lam,reverse=True)==list(lam)
    p=sum(x-t for x in lam[1:])
    k=d//2
    A=e*(e+1)//2
    B=k*(d-k)
    assert p==12*n*n+6*n*m<min(A,B)
    assert A==(8*n-2)*(8*n-1)//2 and B==(6*n-1)**2
    # Earlier one-missing-row test has C>=g+2. Its prefix is too short.
    assert max(j*(b+1)-(g+2)*comb(j+1,2) for j in range(1,a+1))==24*n-3
    assert lam[1]>24*n-3 or n<3
    slots=[0]*a
    rows=[0]*a
    for size,degree in ((h,t),(6*n,2*n)):
        for i in range(size):
            slots[i]+=degree
            rows[i]+=degree
    for i in range(2*m):
        slots[i]+=6*n
        rows[i%2]+=6*n
    assert max(slots)==12*n<=b-2*n
    rows[0]+=sum(b-2*n-s for s in slots)
    rows[0]+=2*n*(a-1)
    rows[1]+=2*n
    assert tuple(rows)==lam+(0,)
    plus=(lam[0]-3,lam[1]+2)+lam[2:]+(1,)
    assert sum(plus)==a*b and sorted(plus,reverse=True)==list(plus)
    assert sum(max(0,u-t) for u in plus[1:])==p+2<min(A,B)
    # Lower the (a-1)-minor exponent by two and the padding target by three.
    # Add a full determinant and a determinant of quadratic monomials.
    assert max(slots)-2<=b-2*n-3
    mons=[(0,i) for i in range(a-1)]+[(1,1)]
    assert len(set(mons))==a
    assert all(tuple(sorted((j-1,v))) in mons for pair in mons
               for j,v in (pair,pair[::-1]) if j)
    rr=[u-2*int(i<h)+1 for i,u in enumerate(rows)]
    rr[0]-=3*a-2*h
    for i,j in mons:
        rr[i]+=1
        rr[j]+=1
    assert tuple(rr)==plus
    P=[a-2*g+2]+[k*(a+2*g+1)-(3*g-1)*comb(k+1,2)+g-2 for k in range(2,a)]
    assert max(P)==8*n+11<plus[1]
    assert max(P)+2*a<sum(plus[1:])==60*n*n-8*n+6*n*m+3
    r=n//2+1
    assert len({i*(a-i) for i in range(1,r+1)})==r
    print("n m",n,m,"a b",a,b,"height",h,"first three",lam[:3],
          "residuals",p,p+2,"thresholds",A,B,"source at least",r)


if __name__=="__main__":
    for n in (2,3,4,6,8,10,30,100,500):
        for m in (n,3*n-2):
            run(n,m)
