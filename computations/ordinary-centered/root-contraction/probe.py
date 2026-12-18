"""Check an obstruction to arbitrary cancellation. This is not a plethysm example."""
from cluster import G,mul,hw,add
from math import gcd


def divide(w,q):
    # Quotient by 1+x+...+x^(q-1), with remainder checked by multiplication.
    out=[]
    for j in range(len(w)-q+1):
        out.append(w[j]-sum(out[max(0,j-q+1):j]))
    if mul(out,(1,)*q)==tuple(w):
        return tuple(out)
    return None


if __name__=='__main__':
    cases=0
    for p in range(3,40):
        for q in range(2,p):
            r=divide(G(p,q-1),q)
            assert (r is not None)==(gcd(p,q)==1)
            if r is not None:
                assert r[:2]==(1,0)
                assert min(hw(mul(r,(1,1))).values())>=0
                cases+=1
    print("coprime quotients checked through p=39",cases)
    J=add(G(54,1),(1,))
    out=divide(mul(G(16,3),J),4)
    assert out is not None
    negative={w:v for w,v in hw(out).items() if v<0}
    assert negative=={1:-1}
    print("R(16,4) times (U54+U0), negative constituents",negative)
