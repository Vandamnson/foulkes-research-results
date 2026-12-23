"""Stress the estimates for transfers, incoming boundaries and incidence."""
from pathlib import Path
import sys
base = Path(__file__).resolve().parents[1]
sys.path.insert(0,str(base/"binary-incidence"))
from equations import geometric, modules, assignments
assert __debug__


def main():
    edges = pre = labels = losses = changed = 0
    for q in range(3,20):
        for L in sorted({2*q+1,2*q+2,3*q,4*q}):
            V = L-q
            p = (L-2)*q
            assert V*(V+1)>L*(L-2*q)
            for v in range(1,V+1):
                # Maximal possible offset before any absorption.
                P = p+2*(q-1-v)
                assert (L-v-1)*L-P>=L-2*q+2
                # Worst case over the old arguments that survive.
                j = v+1
                l = q+j
                for r in range(v):
                    for i in range(r+1):
                        h = r-i
                        e = l-(j-r)
                        assert e==q+r and (1-v)+e>q-1-(v-r)
                        c = L+2
                        wt = L*c-p-2*(1-v)+r*c+(L+i)+h+c+1-2*e
                        assert wt<(L+r+1)*(c+1)-p-2*(q-1-(v-r))
                        edges += 1
                for m in sorted({L+1,L+2,L+V-v+1,L+V-v+2,3*L}):
                    K = q+min(m-L,V-v+1)
                    assert q+1<=K<=m and m-K>=L-q and K+v<=L+1
                    for old in range(L,m):
                        if v-1+m-old<=V:
                            assert K+v>=q+v+m-old
                            pre += 1
                    for t in range(v+1):
                        M,r,k = m+t,v-t,K+t
                        s = M+r
                        w = q-1-v+t*(K-1)+t*(t+1)//2
                        assert M*(k-1)>=p+2*w and (M-r)*L>=p+2*w
                        assert L+1>=r+k and w+p<=L*q+t*L
                        labels += 1
                        changed += int(K>q+1)
                        for y in sorted({0,(k-2)//2,k-2}):
                            z = M-y
                            assert z>=L-q+2 and z*z+z>M
                            F = z*(z-2*k+3+2*y)
                            signed = 2*(1-v)+(s-y)**2+z+r*(2*k-1)+F
                            actual = (-2*(p+w)+(s-y)**2+z-r+2*(r+1)*y+2+F+2*M*(k-2))
                            assert min(signed,actual)>L*(L-2*q)
                            losses += 1
    print("ordered absorption counts and weight bounds",edges)
    print("possible preimage positions checked",pre)
    print("terminal parameters",labels,"with larger boundary threshold",changed)
    print("loss comparisons at low, middle and high y",losses)
    tests = pos = outside = 0
    for q,L in ((3,7),(3,8),(4,9),(4,10)):
        p = (L-2)*q
        for v in sorted({1,2,L-q-1}):
            m = L+L-q-v+1
            K = q+min(m-L,L-q-v+1)
            assert K>q+1
            for t in sorted({0,1,v//2,v}):
                M,r,k = m+t,v-t,K+t
                s = M+r
                w = q-1-v+t*(K-1)+t*(t+1)//2
                for u,gap,i in [(0,1,1),(0,s,s),(0,s,s-1),(1,s+1,M-k+2)]:
                    args = M,r,p+2*w,k,u,gap,i
                    x,terms = geometric(*args)
                    assert x==modules(*args)==assignments(*args)
                    for z,coh,w0 in terms:
                        if coh>0:
                            assert w0+(u+i)*(gap-i)<(s+u)*(s+gap)-p-L*(L-2*q)
                            pos += 1
                    tests += 1
                    outside += int(M<2*k-1)
    print("incidence characters checked three ways",tests)
    print("among them with M < 2k-1",outside)
    print("positive-degree terms excluded",pos)


if __name__=="__main__":
    main()
