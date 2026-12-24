"""Exact small models for (15) and a shared Bernoulli count."""
from fractions import Fraction as F
from itertools import product
assert __debug__


def law(letters,limit,geom):
    # probability masses and first two unnormalized moments in one coordinate
    m=[(F(1),F(0),F(0))]+[(F(0),)*3]*limit
    mean=var=coord=spread=0
    for t,d in letters:
        norm=1-t if geom else 1/(1+t)
        for i in range(1,limit+1) if geom else range(limit,0,-1):
            p,a,b=m[i-1]
            v,w,q=m[i]
            m[i]=(v+t*p,w+t*(a+d*p),q+t*(b+2*d*a+d*d*p))
        m=[tuple(w*norm for w in row) for row in m]
        u=t/(1-t if geom else 1+t)
        v=t/(1-t if geom else 1+t)**2
        mean+=u
        var+=v
        coord+=d*u
        spread+=d*d*v
    return m,mean,var,coord,spread


def joint(A,B,C,i,j):
    prob=second=0
    for k,(t,c,d) in enumerate(C[0]):
        if k>min(i,j):
            break
        p,a,b=A[0][i-k]
        q,u,v=B[0][j-k]
        m=A[3]+B[3]+C[3]
        first=a*q*t+p*u*t+p*q*c
        s=b*q*t+p*v*t+p*q*d+2*(a*u*t+a*q*c+p*u*c)
        prob+=p*q*t
        second+=s-2*m*first+m*m*p*q*t
    return prob,second


def main():
    x,u=F(3,4),F(2,5)
    n=cases=dominant=0
    masses=[]
    ratios=[]
    for z,y,v in product((F(1,2),F(4,5),F(39,40)),(F(1,3),F(3,4),F(8,9)),
                         (F(1,2),F(2))):
        sites=[(x**i*u**k,i+2*k) for i in range(4) for k in range(4-i)]
        A,B=[law([(t*r,d) for t,d in sites],70,True) for r in (z,y)]
        C=law([(t*v,d-1) for t,d in sites],len(sites),False)
        dominant+=int(z/(1-z)**2>A[2]/2)
        for dist in (A,B,C):
            p=[row[0] for row in dist[0]]
            assert all(b*b>=a*c for a,b,c in zip(p,p[1:],p[2:]))
        i0=round(A[1]+C[1])
        j0=round(B[1]+C[1])
        assert i0+2<=70 and j0+2<=70
        for i,j in product(range(i0-2,i0+3),range(j0-2,j0+3)):
            p,s=joint(A,B,C,i,j)
            assert p>0 and s>=0
            n+=1
            if (i,j)==(i0,j0):
                cases+=1
                masses.append(p*p*A[2]*B[2])
                ratios.append(s/(p*(A[4]+B[4]+C[4])))
        # Both counts have the shared variance as covariance.
        mu=A[1]+C[1]
        mv=B[1]+C[1]
        prod_mean=sum(t*(A[1]+k)*(B[1]+k) for k,(t,_,_) in enumerate(C[0]))
        assert prod_mean-mu*mv==C[2]>0
    assert min(masses)>F(1,10000) and max(ratios)<5
    print("shared models",cases,"joint masses and second moments",n)
    print("unit supplies over half of first count variance",dominant)
    print("squared probability times two variances",*(f"{float(t):.7f}" for t in
          (min(masses),max(masses))))
    print("conditional second moment over original variance",*(f"{float(t):.7f}" for t in
          (min(ratios),max(ratios))))


if __name__=='__main__':
    main()
