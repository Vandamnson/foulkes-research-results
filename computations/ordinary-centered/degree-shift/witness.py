"""Extract the simultaneous top term of the strict family by interpolation."""
from itertools import combinations
from math import factorial, comb
from criterion import family

# Field of order 65537. The interpolation only uses degrees < 65537.
p = 65537


def det(M):
    W=[list(row) for row in M]
    d=1
    for i in range(len(W)):
        t=next((k for k in range(i,len(W)) if W[k][i]%p),None)
        if t is None:
            return 0
        if i!=t:
            W[i],W[t]=W[t],W[i]
            d=-d
        d=d*W[i][i]%p
        inv=pow(W[i][i],-1,p)
        for j in range(i+1,len(W)):
            v=W[j][i]*inv%p
            if v:
                W[j][i:]=[(x-v*y)%p for x,y in zip(W[j][i:],W[i][i:])]
    return d


def scaled(a,r,z):
    # Sites on the moment curve, with the first r scaled by a common z.
    return [[1]+[(z if i<=r else 1)*pow(i,k,p)%p for k in range(1,a)]
            for i in range(1,a+1)]


def test():
    k=family(1)
    a,b,r,s=k.a,k.a+1,2,2
    # Evaluate the entire symmetric polynomial on scaled sites.
    # Cache the minor sum as a polynomial in the scaling variable:
    # each determinant is quadratic at most, before taking the power.
    matrices=[scaled(a,r,z) for z in (0,1,2)]
    def coefficients(rows,length):
        v0,v1,v2=(det([M[i][:length] for i in rows]) for M in matrices)
        c2=(v2-2*v1+v0)*pow(2,-1,p)%p
        return (v0,(v1-v0-c2)%p,c2)
    full=coefficients(range(a),a)
    minors=[coefficients(I,r+1) for I in combinations(range(a),r+1)]
    def value(z):
        def at(q):
            x,y,w=q
            return (x+y*z+w*z*z)%p
        return pow(at(full),s,p)*sum(pow(at(q),b-s,p) for q in minors)%p
    d=r*b
    witness=sum((-1)**(d-i)*comb(d,i)*value(i) for i in range(d+1))
    witness=witness*pow(factorial(d),-1,p)%p
    direct=pow(full[2],s,p)*sum(pow(q[2],b-s,p) for q in minors)%p
    assert witness==direct and witness and sum(bool(w) for _,_,w in minors)==a-r
    print("n=1, all",len(minors),"minors, total degree",k.d,
          "coefficient at simultaneous degree",d,"mod",p,"=",witness)


if __name__=="__main__":
    test()
