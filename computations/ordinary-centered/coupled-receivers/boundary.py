"""Test the boundary family directly with ordinary complementary minors."""
from itertools import combinations
from math import comb
from orders import prime
assert __debug__


def det(a):
    a = [r[:] for r in a]
    last = s = 1
    for i in range(len(a)-1):
        if not a[i][i]:
            j = next((j for j in range(i+1,len(a)) if a[j][i]),None)
            if j is None:
                return 0
            a[i],a[j]=a[j],a[i]
            s = -s
        for j in range(i+1,len(a)):
            for h in range(i+1,len(a)):
                x = a[i][i]*a[j][h]-a[j][i]*a[i][h]
                a[j][h],r=divmod(x,last)
                assert r==0
        last = a[i][i]
    return s*a[-1][-1]


def sample(k):
    assert k >= 4 and prime(k+1)
    a,b,m=3*k,4*k,k-1
    lam=(5*k-1,)*m + (4*k,)*(k+2)+(3*k+1,)*m
    assert len(lam)==a and sum(lam)==a*b
    assert lam[-1]==3*k+1 and b<4*k+2*m-3 and b%2==0

    def triplet(i,vals):
        r=[0]*a
        r[3*i:3*i+3]=vals
        return r

    Y=[triplet(i,[1,1,-2]) for i in range(m)]
    X=[triplet(i,[1,1,1]) for i in range(m)]
    Z=Y+[triplet(i,[1,-1,0]) for i in range(m)]
    Z += [[int(i==j) for j in range(a)] for i in range(3*m,a)]
    Z += [triplet(i,[1,0,0]) for i in reversed(range(m))]
    delta=det(Z)
    assert delta != 0
    for h,row in enumerate(Z):
        for i,x in enumerate(X):
            assert sum(v*w for v,w in zip(x,row)) == int(h==a-1-i)
    total=hits=0
    for I in combinations(range(a),m):
        y=det([[r[i] for i in I] for r in Y])
        if not y:
            continue
        hits+=1
        c=det([[r[i] for i in range(a) if i not in I] for r in Z[:a-m]])
        s=(-1)**(sum(I)+sum(range(a-m,a))+m*(m-1)//2)
        x=det([[r[i] for i in I] for r in X])
        assert delta*x==s*c
        total+=(s*c*y)**m
    value=delta**(b-m)*total
    assert hits==3**m and value==delta**b*(2-2**m)**m != 0
    print("gap",k,"lambda",lam)
    print("subsets",comb(a,m),"contributing",hits,"det",delta,"value",value)


if __name__ == "__main__":
    sample(4)
    sample(6)
