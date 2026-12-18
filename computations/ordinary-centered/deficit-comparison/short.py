"""Binary factors and independent character comparisons for One-short.md."""
from full import includes, clean, ordinary
from dual import dual
from cluster import add, mul, G
from functools import reduce, cache
from collections import Counter
from cluster import parts


def product(*args):
    return reduce(mul,args)


def binary(n,p,k):
    left=mul(G(n,p),G(n+1,k))
    new=mul(G(n,p+k),G(k,1))
    rest=mul(G(n-1,p+k),G(p-2,1))
    goal=mul(G(n,p+k-1),G(n+k,1))
    assert add(new,rest)==goal
    assert includes(mul(rest,G(2,k-1)),rest)
    assert includes(left,add(new,mul(rest,G(2,k-1))))


@cache
def one_row(n,l,m):
    if m<0:
        return ()
    pol=()
    for shape in parts(m):
        if len(shape)>n:
            continue
        profile=Counter(shape)
        profile[0]=n-len(shape)
        pol=add(pol,product(*(G(l+i,r) for i,r in profile.items())))
    return pol


def rectangle(n,c,r):
    # With one missing row only one dual letter occurs. The two
    # incidence equations contribute -U_1 and then +U_0.
    l=c-r
    return add(add(one_row(n,l,r),mul(G(1,1),one_row(n,l,r-1)),-1),one_row(n,l,r-2))


def run():
    count=0
    for n in range(2,15):
        for p in range(3,15):
            for k in range(1,12):
                binary(n,p,k)
                count+=1
    print('two binary restrictions and exact character identities',count)
    count=checked=0
    for r in (4,6,8):
        for a in range(2*r,2*r+6):
            n,p=a-1,a-r
            base=rectangle(a,a,r)
            if a<=10: assert base==dual(a,a,r,(r,))
            separated=product(G(n,p),G(a,1))
            assert includes(base,separated)
            primitive=add(base,separated,-1)
            for d in range(1,6):
                source=rectangle(a,a+d,r)
                lift=mul(primitive,G(a,d))
                upper=add(lift,product(G(n,p+d),G(a+d,1)))
                lower=add(lift,product(G(n,p),G(a,d+1)))
                assert includes(upper,source) and includes(lower,upper),(a,d,r)
                if r==4 and d<=2 and a<=10 or r==6 and a==12 and d==1:
                    target=dual(a+d,a,r,(r,)*(d+1))
                    assert includes(target,lower)
                    checked+=1
                    print('a b r',a,a+d,r,'dimensions source <= upper <= lower <= target',
                          sum(source),sum(upper),sum(lower),sum(target))
                count+=1
    print('source and intermediate checks',count,'including full target',checked)


if __name__=='__main__':
    run()

