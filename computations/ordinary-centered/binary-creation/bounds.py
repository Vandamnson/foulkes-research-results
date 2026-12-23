"""Stress the largest cutoffs and the extended range of incidence orders."""
from pathlib import Path
import sys
base = Path(__file__).resolve().parents[1]
sys.path.insert(0,str(base/"binary-incidence"))
from equations import geometric, modules, assignments

assert __debug__


def main():
    ends = labels = losses = strings = outside = positive = 0
    for q in range(3,23):
        for L in (2*q+1,2*q+2,3*q,4*q):
            p = (L-2)*q
            for v in range(1,L-q+1):
                P = p+2*(q-1-v)
                assert (L-v-1)*L-P>=0
                assert v+q<=L
                ends += 1
                for t in range(v+1):
                    m = L+1
                    M = m+t
                    r = v-t
                    s = M+r
                    k = q+1+t
                    w = q-1-v+t*q+t*(t+1)//2
                    assert M*(k-1)>=p+2*w
                    assert (M-r)*L>=p+2*w
                    assert L+1>=r+k
                    labels += 1
                    for y in range(k-1):
                        z = M-y
                        assert z>=m-q+1 and z*z+z>M
                        F = z*(z-2*k+3+2*y)
                        signed = 2*(1-v)+(s-y)**2+z+r*(2*k-1)+F
                        actual = (-2*(p+w)+(s-y)**2+z-r+2*(r+1)*y+2+F+2*M*(k-2))
                        assert min(signed,actual)>L*(L-2*q)
                        losses += 1
    for q,L in ((3,7),(3,9),(4,9),(5,11)):
        p = (L-2)*q
        for v in sorted({2,L-q}):
            for t in sorted({0,1,v//2,v}):
                m = L+1
                M = m+t
                r = v-t
                s = M+r
                k = q+1+t
                w = q-1-v+t*q+t*(t+1)//2
                for u,gap,i in [(0,1,1),(0,s,s),(0,s,s-1),(1,s+1,m-q+1)]:
                    args = M,r,p+2*w,k,u,gap,i
                    x,terms = geometric(*args)
                    assert x==modules(*args)==assignments(*args)
                    for z,coh,w0 in terms:
                        if coh>0:
                            assert w0+(u+i)*(gap-i)<(s+u)*(s+gap)-p-L*(L-2*q)
                            positive += 1
                    strings += 1
                    outside += int(M<2*k-1)
    print("largest free orders at smallest site degree",ends)
    print("terminal parameters",labels)
    print("signed and corrected losses tested",losses)
    print("full characters by three incidence constructions",strings)
    print("of these below the previous condition M >= 2k-1",outside)
    print("positive-degree terms excluded by weight",positive)


if __name__=="__main__":
    main()
