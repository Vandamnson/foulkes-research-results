"""Laurent identities and direct character checks for Three.md."""
from adjacent import one,u,v,z,G,mul,add,hw,clean,direct,ordinary,coeff,partial

def symbolic():
    # v=z^a, u=z^b, kept independent. J(z^i)=(z-1/z)[i].
    def J(x):return x-x**-1
    p=v*z**-1
    r=u*z**-1
    d=u*v**-1
    f=J(z)
    term3=(J(r)*J(v*z)*J(u*z**-2)*J(v*z**2)
           -J(p)*J(u*z)*J(v*z**-2)*J(u*z**2))
    term2=-J(p*r)*((v+v**-1)*J(r)-(u+u**-1)*J(p))
    # Multiply the ratio to R by f^3 J(z^2) J(z^3).
    ratio=f*term3+f*term2*J(z**2)*J(z**3)
    factor=J(d)*(J(p*z**-2)*J(r)+f*J(d*z**-1))
    transfer=(J(d)*J(p*z**-2)+f*J(d*p**-1*z**-1))*J(r)+f*J(v)*J(p)
    assert factor==transfer and ratio==factor*J(z**2)*J(z**3)
    print("cleared identities passed, nonzero Laurent terms",len(ratio))

def string(n):
    return (1,)*n

def prediction(a,b):
    p,r,d=a-1,b-1,b-a
    first=mul(string(d),string(p-2))
    if d==1:
        second=()
    elif d==p:
        second=string(d-1)
    else:
        second=string(p+1)
        first=add(first,string(abs(d-p-1)),1 if d>p else -1)
    assert min(hw(first).values(),default=0)>=0
    return clean(add(mul(first,G(p,r-1)),mul(second,G(p-1,r))))

def V(l,c):
    return add(mul(G(c,l-3),G(c-1,3)),mul(string(2*c),G(c,l-2)),-1)

def finite():
    cases=inv=cyc=0
    for a in range(3,25):
        for b in range(a+1,a+25):
            ans=prediction(a,b)
            assert ans==clean(add(V(b,a),V(a,b),-1))
            assert not ans or len(ans)-1<=a*b-9
            assert min(hw(ans).values(),default=0)>=0
            cases+=1
            if a<=13 and b-a<=12:
                assert ans==clean(add(direct(b,a,(3,)),direct(a,b,(3,)),-1))
                inv+=1
            if a<=9 and b-a<=6:
                assert ans==clean(add(ordinary(b,a,(3,)),ordinary(a,b,(3,)),-1))
                cyc+=1
        coeff.cache_clear()
        partial.cache_clear()
    print("binary comparisons",cases)
    print("transverse involution comparisons",inv)
    print("ordinary cycle comparisons",cyc)

if __name__=='__main__':
    assert __debug__
    symbolic()
    finite()

