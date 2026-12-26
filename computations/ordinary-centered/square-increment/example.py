"""The family at b=46 by two independent mixed-character extractions."""
from increments import coef,positive
from itertools import permutations,product


def bags(n,A,B,C):
    # F_t = h_t[prod_i (1-y_i)^(-1)], through the indicated degrees.
    dims=A+1,B+1,C+1
    stride=dims[1]*dims[2],dims[2],1
    size=dims[0]*stride[0]
    table=[[1]+[0]*(size-1)]
    for m in range(1,n+1):
        result=[0]*size
        for j in range(1,m+1):
            v=table[m-j].copy()
            for d,z in zip(dims,stride):
                if j>=d:continue
                for a in range(0,size,d*z):
                    for i in range(a+j*z,a+d*z):v[i]+=v[i-j*z]
            for i,c in enumerate(v):result[i]+=c
        assert all(u%m==0 for u in result)
        table.append([u//m for u in result])

    def get(m,w):
        if min(w)<0:return 0
        return table[m][sum(x*y for x,y in zip(w,stride))]
    return get


def alt(get,n,weight,q):
    # The first alphabet has one letter, so its degree is fixed by the others.
    r=len(weight)
    ans=0
    for perm in permutations(range(r)):
        sign=(-1)**sum(x>y for i,x in enumerate(perm) for y in perm[i+1:])
        for eps in product((0,1),repeat=r):
            w=tuple(u-i+perm[i]-eps[i] for i,u in enumerate(weight))
            ans+=sign*(-1)**sum(eps)*(get(n,w)-q*get(n-1,w))
    return ans


def check(b):
    x=(b+2,)
    y=(b,2)
    z=(b,)+y
    get=bags(b,b+2,b+1,2)
    S,C,T=alt(get,b-1,y,0),alt(get,b,y,0),alt(get,b,z,1)
    assert S==coef(b-1,x,y) and C==coef(b,x,y) and T==coef(b,x,z)
    assert C-S==positive(2,(),(2,))==positive(2,(),(2,),True)==1
    assert S<=T
    print('b',b,'S C T',S,C,T,'square increment and predicted loss',C-S)


if __name__=='__main__':check(46)
