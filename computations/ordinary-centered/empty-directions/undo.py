"""Image of one binary transfer and the bracket test on all monomial inputs."""
from math import comb,perm,factorial
from directions import Counter,clean,rank
assert __debug__


def transfer(b,d):
    # Return target exponents (s2,v2). The total degrees are b+1,d-1.
    for i in range(b+1):
        for j in range(d+1):
            yield clean({(i,j):d-j,(i+1,j-1):j})


def test_column(b,d,i,j):
    # Apply delta^(b+1) to s1^(b+1-i) s2^i v1^(d-1-j) v2^j.
    n=b+1
    c=(-1)**i*factorial(n)*perm(d-1-j,i)*perm(j,n-i)
    return clean({j-n+i:c})


def direct_column(b,d,i,j):
    M={(i,j):1}
    for t in range(b+1):
        L=Counter()
        for (u,v),c in M.items():
            L[u,v-1]+=c*(b+1-t-u)*v
            L[u-1,v]-=c*u*(d-1-t-v)
        M=clean(L)
    assert all(u==0 for u,v in M)
    return {v:c for (u,v),c in M.items()}


def verify(b,d):
    D={(i,j):test_column(b,d,i,j) for i in range(b+2) for j in range(d)}
    assert all(col==direct_column(b,d,i,j) for (i,j),col in D.items())
    columns=list(transfer(b,d))
    for v in columns:
        result=Counter()
        for t,c in v.items():
            for k,w in D[t].items():
                result[k]+=w*c
        assert not clean(result)
    assert rank(columns)==len(columns)
    assert rank(D.values())==d-b-1
    assert (b+2)*d==len(columns)+d-b-1
    # [x,v]^(d-1) times a degree b+1 monomial in s.
    for i in range(b+2):
        result=Counter()
        for j in range(d):
            for k,c in D[i,j].items():
                result[d-1-j,k]+=c*(-1)**(d-1-j)*comb(d-1,j)
        n=d-b-2
        scale=factorial(b+1)*perm(d-1,b+1)
        expect={(i+n-j,j):scale*(-1)**(n-j)*comb(n,j) for j in range(n+1)}
        assert clean(result)==expect
    return len(D)


if __name__=='__main__':
    params=[]
    for d in range(2,19):
        for b in range(d-1):
            params.append(verify(b,d))
    print('degrees 2..18, image tests over Q',len(params),'monomial columns',sum(params))
    for b,d in ((3,8),(4,10),(9,20),(15,32)):
        print('b',b,'d',d,'columns',verify(b,d),'image dimension',(b+1)*(d+1),
              'cokernel',d-b-1)
