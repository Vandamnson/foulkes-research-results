"""Check the word estimate, the high bracket block and section Euler characters."""
from pathlib import Path
import sys
base = Path(__file__).resolve().parents[1]
sys.path.insert(0,str(base/"binary-incidence"))
from equations import modules, geometric, assignments
assert __debug__


def words(q,L,n,j,p,d,u,k,i):
    s = n+j
    D = s+u+k
    T = (u+i)*(k-i)
    ab = (s+u)*(s+k)
    count = lifted = 0
    for t in range(min(j,1)+1):
        r = i-t
        if not 0<=r<=n:
            continue
        for R in {0,r*(n-r)}:
            e = (n-r)*(D-t)+r*(s-i)-p-2*d-2*R
            assert e>=n*(s-i)-p-2*d
            assert 2*i*i+2*e>L*(L-2*q)
            if e<=-2:
                weight = -e-2+(j-t)*(D+1-j)
                assert weight+T < ab-p-L*(L-2*q)
                lifted += 1
            count += 1
    return count,lifted


def main():
    n = negative = positive = high = 0
    for q in range(3,10):
        for L in (2*q+1,2*q+3,3*q):
            p = (L-2)*q
            for j in (0,1,3,6):
                # Last choice at j=0 is the largest shifted string in (10).
                data = [(L,0),(L+3,q-2)]
                if not j:
                    data.append((L+2,2*q-2))
                for m,d in data:
                    s = m+j
                    for u,k in ((0,s),(2,s+3),(0,2)):
                        for i in range(1,min(s,k)+1):
                            a,b = words(q,L,m,j,p,d,u,k,i)
                            n += a
                            negative += b
    for q in range(3,7):
        for L in (2*q+1,2*q+3):
            p = (L-2)*q
            m = L+1
            s = m+1
            K = q+1
            for d in (0,q-2):
                P = p+2*d
                assert (m-1)*K-P>=0
                for u,k in ((0,2),(0,s),(1,s+1)):
                    for i in sorted({1,min(k,s),min(k,m-K+3)}):
                        key = m,1,P,K,u,k,i
                        pol,degrees = geometric(*key)
                        assert pol == assignments(*key) == modules(*key)
                        for z,coh,w in degrees:
                            if coh>0:
                                assert w+(u+i)*(k-i)<(s+u)*(s+k)-p-L*(L-2*q)
                                positive += 1
                        high += 1
    print("word endpoints",n)
    print("negative line degrees excluded by weight",negative)
    print("high bracket characters from three calculations",high)
    print("positive degree terms excluded by weight",positive)


if __name__ == "__main__":
    main()
