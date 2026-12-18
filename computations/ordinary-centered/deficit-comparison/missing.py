"""Checks of One-short.md Section 5 with nonconstant tails, using the dual character."""
from cluster import G, mul, add, hw, parts
from dual import dual
from full import includes


def case(a,r,beta,k,complete=False):
    n=a-1
    b=n+k
    def N(j):
        return dual(n,j,r,beta)
    assert includes(mul(N(a-3),G(n,1)),N(a-2))
    right=mul(N(b),G(n+k,1))
    first=mul(N(b+1),G(k,1))
    J=add(right,first,-1)
    assert includes(right,first)
    assert hw(J).get(2,0)>=hw(J).get(0,0)
    lifted=add(first,mul(J,G(2,k-1)))
    left=mul(N(a),G(n+1,k))
    assert includes(left,lifted) and includes(lifted,right)
    if complete:
        P=add(dual(a,a,r,(r,)+beta),mul(N(a),G(a,1)),-1)
        assert all(x>0 for x in hw(P).values())
        seed=mul(P,G(a,k-1))
        target=dual(b,a,r,(r,)*k+beta)
        source=dual(a,b,r,(r,)+beta)
        assert includes(target,add(seed,left)) and includes(add(seed,right),source)
        print('a b r beta',a,b,r,beta,'dimensions',sum(source),sum(add(seed,right)),
              sum(add(seed,left)),sum(target),'J scalars and adjoints',hw(J).get(0,0),hw(J).get(2,0))


if __name__=='__main__':
    checks=both=0
    for r in (4,6,8):
        for d in range(1,5):
            for beta in parts(d,r-3):
                a=2*r+d
                for k in (2,3,4,5):
                    case(a,r,beta,k)
                    checks+=1
                    both+=int(k%2==0 and d%2==0)
    print('contraction, scalar bound and character comparisons',checks)
    print('including even k and even deletions',both)
    for a,r,beta in [(9,4,(1,)),(10,4,(1,1)),(11,4,(1,1,1))]:
        case(a,r,beta,2,True)

