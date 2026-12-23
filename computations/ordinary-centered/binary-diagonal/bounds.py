"""Check integer bounds coming from both orders of the double complex."""
from math import comb
from itertools import combinations
assert __debug__


def outside():
    cases = equal = 0
    for L in range(5,25):
        for m in range(1,min(9,L)):
            b = L+m
            for a in range(L,b):
                for s in range(L,a+1):
                    u,k = a-s,b-s
                    for i in range(k+1):
                        T = (u+i)*(k-i)
                        assert T<=m*m
                        if i<=u:
                            assert (k+i)*(u-i)<=T
                        for l in range(i+1):
                            c = a+k-l
                            W = l*(s-l+1)+i*(u+k-1)
                            cost = 2*(s-L)*c+a*b-s*c+W+T
                            diff = -l*(l-1)+i*(2*k-i-1)
                            exact = a*m-L*k+L*l-comb(l,2)+i*k-comb(i+1,2)
                            assert cost==2*exact<=2*a*m
                            assert s*c+W+T-a*b==diff<=m*(m-1)
                            equal += int(cost==2*a*m)
                            cases += 1
    print("outer indices",cases,"equal to upper bound",equal)


def splits():
    first = last = 0
    for L in range(4,32):
        for x,y in combinations(range(1,L+1),2):
            v = x+y-3
            if not v:
                continue
            seq = [i for i in range(1,L+1) if i not in (x,y)]
            # Largest possible equal first transverse block.
            run = next((l for l,t in enumerate(seq) if t!=seq[0]+l),len(seq))
            if seq[-1]==L:
                assert seq[0]<y and v>=run
                first += 1
            else:
                assert y==L and v>=L-2
                for j in range(v+1,L+8):
                    assert j*(j-1)-2*(L-2)>=(L-2)*(L-3)
                last += 1
    print("shuffles fixing the last index",first,"moving it",last)


def inside():
    cases = equal = highest = 0
    # Use v as the number of first cohomology factors on P^1.
    # The p-dependence cancels identically, use an arbitrary positive value.
    p = 41
    for s in range(4,16):
        for k in range(1,min(6,s-1)):
            for u in range(k):
                a,b = s+u,s+k
                for i in range(1,k+1):
                    for h in range(i+1,min(s,u+k+i)+1):
                        x = h-i-1
                        for l in range(s-h+1):
                            d,z = s-h-l,h+l
                            for q in range(d+x+2,s-i+1):
                                for v in range(z-i+1,s+1):
                                    for r in range(i+v-z):
                                        w = r+(s-i)*(u+k-1-x)+i*x+d*(s-d+1)
                                        w += s*(d+x)+p+2*q+r-2*v*(d+x+1)
                                        w += (u+i)*(k-i)
                                        wt = a*b-s*s+p+2*q+d*d+2*(z-v)*d+2*(i-v)*x
                                        wt += 2*(r-v)-z+i*(1-2*u-i)
                                        assert wt==w
                                        excess = w-(a*b-s*s+p)
                                        assert excess<=2*q+(q-2)**2+2*(i-1)*(q-2)<=(q+i)**2
                                        equal += int(i+v==h+l+r+1)
                                        highest = max(highest,v)
                                        cases += 1
    print("diagonal indices",cases,"total degree one",equal,"largest v",highest)


def sufficient():
    count = 0
    for L in range(4,100):
        for m in range(1,L-2):
            for q in range(2,L-2-m):
                p = L-3+q
                # Smallest p and largest B, worst case for the weight exclusions.
                B = ((L-3)**2-(q+m)**2)//2-p
                if B<q:
                    continue
                t = L*(L+m)-p-2*B
                assert t>m*m
                assert t>L*(L+m)-p-(L-2)*(L-3)+m*(m-1)
                assert t>L*(L+m)-L**2+p+(q+m)**2
                count += 1
    print("extreme admissible parameters",count)


if __name__=="__main__":
    outside()
    splits()
    inside()
    sufficient()
