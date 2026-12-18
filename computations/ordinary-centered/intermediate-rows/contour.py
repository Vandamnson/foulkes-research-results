"""High precision confluent residues versus direct complete homogeneous recurrence."""
from collections import Counter
from mpmath import mp
mp.dps=65
assert __debug__


def residues(X,D):
    counts=Counter(X)
    exponent=D+len(X)-1
    f=[]
    for x,k in counts.items():
        z=[mp.binomial(exponent,i)*x**(exponent-i) for i in range(k)]
        for y,l in counts.items():
            if x==y: continue
            # Taylor expansion of (x+t-y)^(-l).
            z=[mp.fsum(z[i-j]*mp.binomial(-l,j)/(x-y)**(l+j)
                       for j in range(i+1)) for i in range(k)]
        f.append((x,z[-1]))
    return f


def H(X,D):
    return mp.fsum(y for x,y in residues(X,D))


def complete(X,d):
    h=[mp.mpf(1)]+[mp.mpf(0)]*d
    for x in X:
        for j in range(1,d+1):
            h[j]+=x*h[j-1]
    return h


def sites():
    trials=confluent=complexes=above=0
    for d in (19,32,53,121):
        for center in ((0,0,0),(1,0,-1),(1,1,-2)):
            for extra in ((1,),(1,1),(1,2),(1,1,3)):
                for complex_tilt in (False,True):
                    A=mp.mpf(d)**mp.mpf('.7')
                    w=[mp.mpf(t) for t in center]
                    if complex_tilt: w[1]+=mp.j/5;w[2]-=mp.j/5
                    X=[mp.exp(t/d) for t in w]+[mp.exp((-x+mp.j*int(complex_tilt)/4)/A) for x in extra]
                    plain=complete(X,d)
                    mu=mp.mpf(d)*5/13
                    D=d-mu
                    for k in (0,1,4,d//2,d-1,d,d+1,d+len(X)-1,d+len(X)):
                        v=H(X,D-k+mu)
                        if k<=d:
                            assert abs(v-plain[d-k])<mp.mpf('1e-43')*max(1,abs(v))
                        elif k<d+len(X):
                            assert abs(v)<mp.mpf('1e-43')
                        else:
                            assert abs(v)>mp.mpf('1e-5')
                            above+=1
                        trials+=1
                        confluent+=int(len(X)>len(set(X)))
                        complexes+=int(complex_tilt)
    print('Contour evaluations:',trials,'with repeated poles:',confluent,'complex:',complexes)
    print('Nonzero extended values at d+r above cap:',above)


def scalecheck():
    print('    D    H/B        max secondary residue / B      D times the log derivative')
    for d in (100,1000,10000,100000,1000000,10000000,100000000):
        D=mp.mpf(d)
        a=D**mp.mpf('.8')
        b=D**mp.mpf('.65')
        X=[mp.mpf(1)]*3+[mp.exp(-1/a)]*2+[mp.exp(-1/b)]
        B=D**2*a**2*b/2
        H0=H(X,D)
        extra=max(abs(z)/B for x,z in residues(X,D) if x!=1)
        grad=mp.diff(lambda t:mp.log(H(X,t)),D)
        assert H0>0 and abs(grad*D)<8
        print('%9d   %9.6f      %14.5e                 %10.6f'%
              (d,float(H0/B),float(extra),float(grad*D)))
    assert abs(H0/B-1)<mp.mpf('.15')


if __name__=='__main__':
    sites()
    scalecheck()

