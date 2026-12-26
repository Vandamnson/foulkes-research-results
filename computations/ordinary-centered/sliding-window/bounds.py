"""Check dimension bounds for negative shifts and the two-matrix case."""
from math import comb


def power(v,u):
    return comb(v+u-1,u) if u>=0 else 0


def strict(f,k):
    def D(i):
        return power(f,i+1)-power(f-1,i)
    assert D(0)==f-1 and D(1)>=4 and D(2)>=7 and D(3)>=11
    even = D(0)+comb(k,2)*D(2)-f*f-k*k-1-k//2
    odd = k*D(1)+comb(k,3)*D(3)-f*f-k*k-(k+1)//2
    assert min(odd,even)>0
    return even,odd


def matrices(t,g,l,j):
    f = t+g
    q = g-l+j-1
    s = [power(t,q-g+i) for i in range(-1,3)]
    if s[1]<j:
        return False
    G0,P0,A0,Q0 = s
    G,P,A,Q = [power(f,q+i) for i in range(-1,3)]
    assert min(f-4,q-3)>=0
    assert all(3*y<=x for x,y in zip((G,P,A,Q),s))
    assert comb(j,2)*(G-G0)>=j*f+1
    assert j*(G-G0)>=f and j*(A-A0)>=f and A-A0>=g
    assert P-P0>=j and Q-Q0>=Q0
    assert j*(P-P0-j)>=P>f*f+2
    if q==3:
        assert 3<=j<=f-2
        assert j*(comb(f-1,2)+f-j+1)>f*f-f
    else:
        assert comb(f,3)+comb(f-1,2)+2*(f-2)+2>f*f-f
    return True


if __name__=="__main__":
    gaps = [strict(f,k) for f in range(3,101) for k in range(3,101)]
    print("strict dimension pairs",len(gaps),"minimum gains",*map(min,zip(*gaps)))
    count = 0
    for t in range(1,16):
        for l in range(1,8):
            for g in range(l+1,l+10):
                f = t+g
                for i in range(20):
                    assert power(f,g-l+i)-power(t,i-l)>=power(f,i+1)-power(f-1,i)
                for j in range(l+2,l+16):
                    count += matrices(t,g,l,j)
    print("admissible shifted matrices",count,"including the cubic endpoint")
