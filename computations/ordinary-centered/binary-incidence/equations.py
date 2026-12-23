"""Full binary Euler characters from three resolutions of the same incidence."""
from pathlib import Path
import sys
base = Path(__file__).resolve().parents[1]
sys.path.insert(0,str(base/'binary-diagonal'))
from diagonal import G, wedge, product, line, divisor, add, clean, hw
assert __debug__


def geometric(m,j,P,K,u,k,i):
    s = m+j
    D = s+u+k
    result = ()
    degrees = []
    for z in range(m+1):
        e = m*(j+K-1)-P-K*j-z*(j+1)
        A = D+1-j-K-z
        B = m+1-i-K-z
        value = product(wedge(m-1,z),line(1,e),line(s-i,A),line(i,B))
        result = add(result,value,(-1)**z)
        if value:
            q = int(e<0)+(s-i)*int(A<0)+i*int(B<0)-z
            assert all(t>0 for t in hw(tuple(abs(v) for v in value)).values())
            degrees.append((z,q,len(value)-1))
    return clean(result),degrees


def modules(m,j,P,K,u,k,i):
    s = m+j
    D = s+u+k
    result = ()
    for l in range(i+1):
        c = D-l
        assert m*c-P-K*j>=0 and c>=K+j-1
        value = product(line(1,m*c-P-K*j),wedge(c-K,j),divisor(s,i,u,k,l))
        result = add(result,value,(-1)**(i-l))
    return clean(result)


def assignments(m,j,P,K,u,k,i):
    s = m+j
    D = s+u+k
    result = ()
    for t in range(max(i-m,0),min(i,j)+1):
        e = m*D-P-K*j-(i-t)*(D-s+i)-(m-i+t)*t
        weight = ()
        for R,n in enumerate(G(i-t,m-i+t)):
            weight = add(weight,line(1,e-2*R),n)
        value = product(weight,line(j-t,D+1-j-K),line(t,1-t-K))
        result = add(result,value)
    return clean(result)


def main():
    n = top = 0
    for m in (5,7,9):
        for j in (0,1,2,4):
            for K in range(1,5):
                for u,k in ((0,2),(1,4),(0,m+j)):
                    for i in range(1,min(m+j,k)+1):
                        data = m,j,2*m,K,u,k,i
                        x,degrees = geometric(*data)
                        assert x==modules(*data)==assignments(*data),data
                        assert all(l<=1 or i>=m-K+3 for z,l,w in degrees)
                        n += 1
                        top += sum(l>=2 for z,l,w in degrees)
    print("full Euler characters agreeing in all three calculations",n)
    print("terms in total degree at least two before the weight test",top)
    # Former filtered upper bound charged 1 at B=47.
    data = (19,2,72,2,0,2,2)
    x,degrees = geometric(*data)
    assert x==modules(*data)==assignments(*data)
    assert max(l for z,l,w in degrees)<2
    print("s=21 i=2 maximum total degree",max(l for z,l,w in degrees))


if __name__=="__main__":
    main()
