"""Further low-degree examples and finite algebra checks."""
from itertools import product,permutations
from math import comb
from slice import mixed,dim,monomials,free
assert __debug__


def example():
    print('T relative to finite space at the three examples of ordinary.txt')
    for c in range(6,26,2):
        row=[]
        for j,d,theta,alpha,delta in ((1,2,(1,),(2,),(1,)),
                                       (1,3,(),(),(3,)),(2,3,(),(),(4,2))):
            beta=tuple(c-i for i in reversed(delta))+theta
            val=mixed(c-j,d,1,(c,)*(d-j)+beta,alpha)
            n=dim(d,theta,alpha,delta)
            if c>=12: assert val>=n
            row.append((val,n))
        print(c,row)


def figures():
    count=0
    for j in range(3,20):
        for q in range(1,9):
            d=j+q
            prev=0
            for k in range(j,101):
                h=k+q
                E=comb(h+d-1,d)-h*h
                assert E-k>comb(k+j-1,j) and E>prev
                prev=E
                count+=1
    print('Polynomial growth inequalities:',count)
    count=0
    for h in range(4,16):
        for d in range(3,h+1):
            for j in range(1,d):
                q=d-j
                for u,v in product(range(9),repeat=2):
                    k=j+v-u
                    if k<0: continue
                    cost=h if (u,v) in ((1,0),(0,1)) else int((u,v)==(1,1))
                    assert comb(h+d+v-u-1,d+v-u)-cost>=comb(h-q+k-1,k)
                    count+=1
    print('Free generator dimension inequalities:',count)
    count=0
    for j,d in ((1,2),(1,3),(2,3)):
        for u,v in product(range(7),repeat=2):
            if u+v==0: continue
            targets=set(free(d,u,v))
            for w in free(j,u,v):
                t=w+(1,)*(d-j)
                assert t in targets
                if d==2 and w[0]>0:
                    assert (w[0]-1,2) in targets
                count+=1
    print('Low-degree images avoid all removed generators:',count)


def stabilizer():
    # The normal monomials at Fermat, and the kernel of the
    # finite monomial stabilizer on them. Avoid counting permutations
    # separately for each root tuple, by testing the two kernels.
    for h,d in ((3,3),(4,3),(5,3),(6,3),(4,4),(5,4),(5,5)):
        normal=[u for u in monomials(d,h) if max(u)<=d-2]
        assert len(normal)==comb(h+d-1,d)-h*h
        p=sum(all(tuple(u[i] for i in perm)==u for u in normal)
              for perm in permutations(range(h)))
        phases=sum(all(sum(a*b for a,b in zip(t,u))%d==0 for u in normal)
                   for t in product(range(d),repeat=h))
        assert (p,phases)==((6,9) if h==3 else (1,d))
        print('h,d:',(h,d),'normal:',len(normal),'permutation kernel:',p,'diagonal kernel:',phases)


if __name__=='__main__':
    example()
    figures()
    stabilizer()
