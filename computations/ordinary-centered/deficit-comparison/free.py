"""Tests for Free.md. The character comparisons test necessary consequences of the maps."""
from full import ordinary, clean, includes
from dual import dual
from cluster import parts, mul, G, hw


def levels(a,nu):
    t=sum(nu)-a+2
    good=[]
    if t+nu[0]-1<=a-2:
        good.append(1)
    for r in range(2,a+1,2):
        h=max(nu[0]-r,0)
        if sum(abs(i-r) for i in nu)+h+int(h>0)<=a-r:
            good.append(r)
    return good


def run():
    checks=free=gen=odd=both=0
    for a in range(3,9):
        for m in range(a-2,11):
            for nu in parts(m):
                if len(nu)!=a-2:
                    continue
                ok=levels(a,nu)
                base=ordinary(a,a,nu)
                for d in (1,2,3):
                    source=ordinary(a,a+d,nu)
                    target=ordinary(a+d,a,nu)
                    mid=mul(base,G(a,d))
                    if m>=a:
                        assert includes(target,mid),(a,d,nu,'free')
                        free+=1
                    if ok:
                        assert includes(mid,source),(a,d,nu,'generated')
                        gen+=1
                        if a%2==0 and d%2 and (m-a)%2==0:
                            odd+=1
                        if any(nu[0]>r>nu[-1] for r in ok):
                            both+=1
                    assert includes(target,source)
                    checks+=1
    print('ordinary tail comparisons',checks,'free target comparisons',free)
    print('generation comparisons',gen,'including even a, odd gap, even excess',odd)
    print('mixed additions and deletions in the sample',both)
    generated=even=0
    for q in (2,4,6,8):
        for a in range(max(q,4),13):
            for m in range(min(7,a-q)+1):
                for beta in parts(m,q-1):
                    if len(beta)>a-3:
                        continue
                    nu=(q,)*(a-2-len(beta))+tuple(q-i for i in reversed(beta))
                    assert q in levels(a,nu)
                    base=dual(a,a,q,beta)
                    for d in (1,2,3):
                        source=dual(a,a+d,q,beta)
                        if sum(nu)<=10 and a<=8:
                            assert clean(ordinary(a,a+d,nu))==clean(source)
                            even+=1
                        mid=mul(base,G(a,d))
                        assert includes(mid,source),(a,d,nu)
                        generated+=1
    print('even determinant twist vs ordinary',even)
    print('even third part generation comparisons',generated)
    print('test beyond generation range, third part 3 at (a,b)=(5,7)')
    assert not hw(ordinary(5,5,(3,3,3)))
    assert hw(ordinary(5,7,(3,3,3)))=={0:1}
    print('diagonal zero, source one scalar')


if __name__=='__main__':
    run()

