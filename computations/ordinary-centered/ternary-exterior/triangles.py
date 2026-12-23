"""Finite packing, exact equalities and sizes along the family in Section 6."""
from itertools import combinations, product
from check import minimum,mixed
assert __debug__


def pack():
    pts = list(product(range(5),range(4)))
    tested = 0
    for n in range(1,8):
        for sub in combinations(pts,n):
            M = sum(x for x,_ in sub)
            Q = sum(y for _,y in sub)
            assert 9*(2*M+n)*(2*Q+n)>=8*n**3
            for p,q in ((1,1),(4,3),(7,2)):
                val,_ = minimum(n,p,q)
                assert M*q+Q*p>=val
            tested += 1
    print('finite sets checked', tested)


def small():
    tested = 0
    for t,k in ((2,1),(3,1),(4,1),(2,2),(3,2),(4,2)):
        E = [(v,i) for i in range(k+1) for v in range(t*(k-i)+1)]
        a = len(E)
        M = sum(x for x,_ in E)
        Q = sum(y for _,y in E)
        assert minimum(a,t,1)==(M+t*Q,t*k)
        for g in (1,2):
            b = a+g
            tail = (M+1,Q+1)+(1,)*(a-3)
            lam = (a*b-sum(tail),)+tail
            assert lam[0]>=lam[1]>=lam[2]
            S,T = mixed(lam,a,b,1),mixed(lam,b,a,1)
            assert S==T==1,(lam,S,T)
            tested += 1
    print('exact S = T = 1 checks',tested)


def sizes():
    print('k a B*q/a^3 first-cost-band-width')
    for k in (2,3,4,8,16,32,64,128,256):
        t = 2**k
        a = k+1+t*k*(k+1)//2
        M = sum(t*j*(t*j+1)//2 for j in range(k+1))
        Q = sum((k-j)*(t*j+1) for j in range(k+1))
        assert 2*M+Q <= a*a-a and M>=Q
        assert (2*M+a)*(2*Q+a)*9>=8*a**3
        assert a-t*k>0
        print(k,a,f'{(M+1)*(Q+1)/a**3:.9f}',a-t*k)


if __name__=='__main__':
    pack()
    small()
    sizes()
