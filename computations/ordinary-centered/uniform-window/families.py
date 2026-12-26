"""Check the two families by exact arithmetic on runs, including large n."""
from math import comb, log


def area(a,b,runs):
    assert all(x>=0 and l>=0 for x,l in runs)
    assert all(x>=y for (x,l),(y,m) in zip(runs,runs[1:]))
    assert sum(l for x,l in runs)==a
    assert sum(x*l for x,l in runs)==a*b


def binary(n,w):
    v = 8**n
    q,b = 6*v,24*v
    a = b-n
    runs = [(b+4,q+w),(b+1,2*q),(b,a-2-3*q-w),(6*v,1),(6*v-4*w,1)]
    area(a,b,runs)
    assert a-3*q-2*w-8>=0
    assert (b-runs[-1][0],b-runs[-2][0])==(3*q+4*w,3*q)
    gamma = [sum(l for x,l in runs if x>=b+i) for i in range(1,5)]
    assert gamma==[3*q+w]+[q+w]*3
    assert a+sum(gamma)-2*gamma[0]==a+2*w
    assert 3*a+sum(gamma)-2*sum(gamma[:3])==3*a-4*q-2*w>a+2*w
    f = n+2
    p0,p2,p4 = [comb(f+n+i-1,f-1) for i in (0,2,4)]
    R,P = p0+3*p2,p0+6*p2+p4
    if n>=4:
        assert P<=a
    return a,P,R


def outlier(n,large):
    v = 4**(n*n)
    b,w = 24*v,2*2**(n*n)
    if large:
        w = 2*(v//n.bit_length())
    a = b-n
    assert w<=2*v and w%2==0
    top = [(b+4+w,1),(b+4,9*v-1),(b,15*v-n-5),(b-w,1)]
    runs = top+[(20*v,3),(0,1)]
    area(a,b,runs)
    assert sum(l*(max(x-b-4,0)+max(b-x,0)) for x,l in top)==2*w
    assert sum(l*max(b+2-x,0) for x,l in top)==2*(15*v-n-4)+w
    assert all(x%2==0 for x,l in runs)
    assert sum(l*(x//2) for x,l in runs)==a*(b//2)
    assert a+4*9*v-2*9*v>a
    if n<=3:
        # Check the count of positions in the column pairs by height.
        slot = [0]*a
        start = 0
        for i,(x,l) in enumerate(runs):
            start += l
            next_x = runs[i+1][0] if i+1<len(runs) else 0
            width = (x-next_x)//2
            if width:
                assert start<=a
                for row in range(start):
                    slot[row] += width
        assert sum(slot)==a*b//2
        assert divmod(sum(slot),a)==(b//2,0)


if __name__ == "__main__":
    for n in range(1,101):
        for w in (0,1,2**n,4**n,6**n,8**n):
            binary(n,w)
        outlier(n,False)
        outlier(n,True)
    print("600 binary instances and 200 outlier instances checked")
    print("dimension ratios and normalized main terms only, no large plethysm evaluations")
    print("n logP/loga R/P h=0 h=2*6^n")
    for n in (8,32,128,512,2048):
        a,P,R = binary(n,6**n)
        c = log(P)/log(a)
        x = (R/P)*(1-c)
        y = x+(1-R/P)*(log(P+2*6**n)-log(P))/log(a)
        print(n,*(format(z,'.6f') for z in (c,R/P,x,y)))
