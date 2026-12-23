"""Ordinary multiplicities via capped Weyl coefficients and the s=L lower bound."""
from pathlib import Path
import sys
base = Path(__file__).resolve().parents[1]
sys.path.insert(0,str(base/"binary-incidence"))
from two_sites import actual, degree, M
assert __debug__


def check(q,r,L,H,gap,areas):
    a,b = L+H,L+H+gap
    nu = (q,)+(r,)*(L-3)
    p = sum(nu)
    dims = {h:degree(L,(q-1,h)+(r,)*(L-3)) for h in range(r,q)}
    print("q r L a b",q,r,L,a,b,"generators at L by h",dims)
    print("B c* S T difference bound removed from source removed from target")
    cnt = pos = 0
    for B in areas:
        assert q<=B and 2*B<=L*(L-2*q)
        assert B+q+r<3*(a+1)
        cap = max(2*q-2,(p+2*B+L-1)//L)
        assert cap<=L
        def lower(c):
            marks = M(a,b,L,2,c+1)
            assert min(marks.values(),default=0)>=0
            return sum(v*marks.get(B-h+1,0) for h,v in dims.items())
        z = lower(cap)
        if r==2 and L==3*q and 1<=H<=q*q//2 and B==H+4*q-1:
            assert cap==2*q-2 and z>=dims[2]>0
        source = actual(a,b,(B,)+nu)
        target = actual(b,a,(B,)+nu)
        S,T = source[-1],target[-1]
        assert S+z<=T and S+lower(L)<=T
        print(B,cap,S,T,T-S,z,source[0]-S,target[0]-T,flush=True)
        cnt += 1
        pos += int(z>0)
    return cnt,pos


def main():
    ans = [
        check(6,2,16,1,1,(17,18,19,24,30)),
        check(6,2,18,1,1,(24,31)),
        check(6,2,18,3,2,(26,32)),
        check(7,2,21,1,1,(28,)),
        check(7,3,18,2,2,(25,31)),
        check(8,2,20,1,2,(32,)),
    ]
    print("total comparisons",sum(n for n,_ in ans))
    print("strict by the retained bound alone",sum(p for _,p in ans))


if __name__ == "__main__":
    main()
