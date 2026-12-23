"""Stress the changed truncation estimate and the higher bracket orders."""
from ordinary import scores,base,sys
sys.path.insert(0,str(base/"binary-incidence"))
from equations import geometric, modules, assignments
assert __debug__


def main():
    words = boundary = neg = high = excluded = full = 0
    for L,q in [(9,5),(10,6),(11,7),(12,7),(13,8),(15,10),
                (16,11),(18,12),(20,14),(22,16),(30,23),(44,35),(80,67)]:
        V = L-q
        nu = (q,)+(2,)*(L-3)
        p = sum(nu)
        B = min(scores(nu))//2
        assert 2*B<=V*V and 2*q>=L and B>=q
        for s in [L,L+2,2*L]:
            for m in range(1,s+1):
                j = s-m
                for d0 in sorted({2-L,0,q-2}):
                    P = p+2*d0
                    if P>m*q:
                        continue
                    for i in range(1,s+1):
                        for t in range(min(1,j)+1):
                            r = i-t
                            if r>m:
                                continue
                            # u=0, k'=i, maximal inversion count.
                            R = (m-r)*r
                            e = (m-r)*(s+i-t)+r*(s-i)-P-2*R
                            assert e>=m*(s-i)-P
                            words += 1
                            if e<=-2:
                                loss = j*(j-1)+2*d0+2*i*i+2*R+2*t*(m-r)+2*e+2
                                assert 2*loss>=2*s*s+m*m-2*j-4*p-4*d0+4>4*B
                                neg += 1
        for v in range(1,V+1):
            for m in sorted({L+1,L+V-v+1,2*L}):
                K = q+min(m-L,V-v+1)
                for t in range(v+1):
                    M,k,r = m+t,K+t,v-t
                    w = q-1-v+t*(K-1)+t*(t+1)//2
                    P = p+2*w
                    s = M+r
                    assert (M-r)*L>=P and K+v<=L+1 and M*(k-1)>=P
                    for y in range(k-1):
                        z = M-y
                        F = z*(z-2*k+3+2*y)
                        signed = 2*(1-v)+(s-y)**2+z+r*(2*k-1)+F
                        adj = -2*(p+w)+(s-y)**2+z-r+2*(r+1)*y+2+F+2*M*(k-2)
                        assert min(signed,adj)>2*B
                        boundary += 1
                        high += int(2*z<=L)
                    if L not in (9,11,12) or v not in (1,V) or t not in (0,v) or m==2*L:
                        continue
                    for i in sorted({1,M-k+2,s-1,s}):
                        args = M,r,P,k,0,s,i
                        char,terms = geometric(*args)
                        assert char==modules(*args)==assignments(*args)
                        full += 1
                        for z,coh,w0 in terms:
                            if coh>0:
                                assert w0+i*(s-i)<s*(2*s)-p-2*B
                                excluded += 1
    print("word estimates",words,"negative line degree at most -2",neg)
    print("terminal loss checks",boundary,"with 2z <= L",high)
    print("incidence characters agreed three ways",full)
    print("positive-degree terms excluded",excluded)
    assert min(neg,high,excluded)>0


if __name__=="__main__":
    main()
