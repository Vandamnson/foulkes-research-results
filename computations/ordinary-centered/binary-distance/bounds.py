"""Check the finite test, the local thresholds and the incidence calculation."""
from criterion import parameters,test,isqrt
from math import comb
from collections import Counter
from pathlib import Path
import sys
base = Path(__file__).resolve().parents[1]
sys.path.insert(0,str(base/"binary-incidence"))
from equations import geometric,modules,assignments
assert __debug__


def check(nu,a,B,C,full):
    L,q,P,vals = parameters(a,nu)
    V = isqrt(2*B-1)+1
    H = max(V+(P+L-1)//L,max(nu[u-1]+u for u in range(1,V+1)))
    p = sum(nu)
    assert test(a,nu,B) and V*(V+1)>2*B
    C["finite tests"] += 1
    C["beyond the column-height endpoint"] += int(2*B>(L-q)**2)
    C["rank bound needs the second alternative"] += int(B>=(L-H+3)*(a-H+1))
    for w in range(q-1):
        R = sum(max(0,t-w) for t in (q,q)+nu)
        brute = min(q+comb(y+2,2)+max(1,L-w-y)*(a-w)-R
                    for y in range(P//(w+2)))
        assert brute==vals[w]
        C["exact minima over y"] += 1
    for v in range(1,V+1):
        assert (L-v-1)*L-P+2*v+2>0
        for r in range(v):
            u = v-r
            old = nu[v]-v + H-v+r
            target = nu[u-1]-1-u
            assert old+comb(r,2)>target
            C["absorption tests"] += 1
            if old<=target and nu[v]<nu[v-1] and nu[u]<nu[u-1]:
                C["interval pairs using the exterior gain"] += 1
        for m in sorted({L+1,L+2,a-v,(a-v+L+1)//2}):
            if not L<m<=a-v:
                continue
            K = min(H-v+1,q+m-L)
            assert (K-1)*L>=P and K+v<=L+1
            for earlier in range(max(L,m-(V-v+1)),m):
                order = v+m-earlier
                assert K+v>=min(H+1,q+order)
            for t in sorted({0,v//2,v}):
                M,k,r = m+t,K+t,v-t
                w = q-1-v+t*(K-1)+t*(t+1)//2
                label = p+2*w
                s = M+r
                U = a-s
                assert (M-r)*L>=label and M*(k-1)>=label
                for y in sorted({0,(k-2)//2,k-2}):
                    z = M-y
                    F = z*(2*U+z-2*k+3+2*y)
                    signed = 2*(1-v)+(s-y)**2+z+r*(2*k-1)+F
                    corrected = -2*(p+w)+(s-y)**2+z-r+2*(r+1)*y+2+F+2*M*(k-2)
                    assert min(signed,corrected)>2*B
                    assert signed>=2*max(L-H+3,L-q+1)*(a-H+1)
                    C["terminal estimates"] += 1
                if not full or m!=L+1 or v not in (1,2,V) or t not in (0,v):
                    continue
                for i in sorted({M-k+2,s}):
                    args = M,r,label,k,U,U+s,i
                    char,terms = geometric(*args)
                    assert char==modules(*args)==assignments(*args)
                    C["full incidence characters"] += 1
                    for z,coh,w0 in terms:
                        if coh>0:
                            assert w0+(U+i)*(U+s-i)<a*(2*s+U)-p-2*B
                            C["positive-degree terms excluded"] += 1


def main():
    C = Counter()
    for L,q,a,B in [(12,10,18,20),(13,11,19,24),(15,11,21,40)]:
        check((q,4,3)+(2,)*(L-5),a,B,C,True)
    for L in (18,24,32,48,64,100):
        for q in sorted({3,5,L//4,L//2,L-5,L-2}):
            for z in sorted({1,2,5}):
                nu = (q,)*z+(2,)*(L-2-z)
                for a in (L,L+5,2*L,4*L):
                    for B in sorted({a+1,2*a,L*L//8,L*L//4,3*L*L//8}):
                        if test(a,nu,B):
                            check(nu,a,B,C,False)
    # Two genuine drops 3 positions apart. The old offset estimate alone
    # ties the top possible target for the pair v=4, u=1.
    check((24,3,3,3)+(2,)*26,50,100,C,False)
    C["explicit family"] = 0
    for n in range(64,501):
        L = 2**n
        a = 2*L
        d = 2*(L//(2*n))
        q = L-d
        p = q+2*n*(L-3)
        P = p+2*q
        B = q+L*d
        V,D = isqrt(2*B-1)+1,isqrt(P-1)+1
        assert 2*B>d*d and L>=V+3*D and L>q+D and q>V
        assert 3*L*D+P+q<d*d
        assert (L-q-D)*(a-q-D)>B+P
        assert 2*n<=q and d%2==q%2==0 and 2*B+p<L*L
        C["explicit family"] += 1
    for key in sorted(C):
        print(key,C[key])
    assert C["rank bound needs the second alternative"]>0
    assert C["interval pairs using the exterior gain"]>0


if __name__=="__main__":
    main()
