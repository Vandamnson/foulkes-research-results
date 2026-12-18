"""A formal Laurent polynomial certificate and separate finite tests."""
from itertools import product
from collections import defaultdict
from functools import cache
from one_two import G, mul, add, hw, clean, direct, ordinary, coeff, partial
from cluster import wedge


class Polynomial(dict):
    """Sparse in u, v, z, l, t with signed exponents and integral coefficients."""
    def __add__(self, other):
        ans=defaultdict(int,self)
        for powers,c in other.items():ans[powers]+=c
        return Polynomial((k,v) for k,v in ans.items() if v)
    def __neg__(self):
        return Polynomial((k,-v) for k,v in self.items())
    def __sub__(self,other):
        return self+(-other)
    def __mul__(self,other):
        ans=defaultdict(int)
        for i,a in self.items():
            for j,b in other.items():
                ans[tuple(i0+j0 for i0,j0 in zip(i,j))]+=a*b
        return Polynomial((k,v) for k,v in ans.items() if v)
    def __pow__(self,n):
        if n<0:
            assert len(self)==1 and next(iter(self.values()))==1
            return Polynomial({tuple(k*n for k in next(iter(self))):1})
        x=one
        for _ in range(n):x=x*self
        return x


one=Polynomial({(0,0,0,0,0):1})
u,v,z,l,t=(Polynomial({tuple(int(i==j) for j in range(5)):1}) for i in range(5))


def symbolic():
    w=v**-1
    C=lambda r:(one-r*u)*(one-t*r*u)
    D=lambda r:one+l*r*u+t*r**2*u**2
    P=(one+l*z+t*z**2)*(one+l*z**-1+t*z**-2)
    Lp=D(v*z**-1)*C(w)
    Lm=D(w*z)*C(v)
    a=v**2-z**2
    b=v**2-one
    def scaled_R(X):
        return (-a+(-l*v*a+t*z**3*w*b)*X-t*(t*z**2*b+v**4-z**2)*X**2+
                t**2*v*z*b*X**3)
    lhs=a*b*(w*Lp*(one-t*v*u)*(one-t*z**2*w*u)
        -u*D(v*z**-1)*D(w*z)*(one-t*v*u)*(one-t*w*u)-t*P*u**3*(one-t*u**2))
    rhs=w*Lp*scaled_R(z*u)-v*Lm*scaled_R(z**-1*u)
    assert lhs==rhs and max(i[0] for i in lhs)==7
    print("cleared Laurent identity, terms by u degree",
          [sum(i[0]==j for i in lhs) for j in range(8)])


@cache
def free(a,n,r,s):
    # [u^n x^r y^s] H
    ans=()
    for j in range(min(r,s,n)+1):
        term=mul(mul(G(a+1,n-r-s+j),G(a+1,j)),
                 mul(wedge(a-2,r-j),wedge(a-2,s-j)))
        ans=add(ans,term)
    return ans


def quotient(a,r,s):
    return add(free(a,a-2,r,s),free(a,a-4,r-1,s-1),-1)


def prediction(a,k,l):
    return add(quotient(a,k-1,l-1),quotient(a,k,l-2),-1)


def finite():
    checked=cycle=0
    for a in range(2,13):
        for k in range(1,a):
            for j in range(1,k+1):
                nu=(2,)*j+(1,)*(k-j)
                ans=prediction(a,k,j)
                assert min(hw(ans).values(),default=0)>=0
                obs=add(direct(a+1,a,nu),direct(a,a+1,nu),-1)
                assert clean(ans)==clean(obs),(a,k,j)
                checked+=1
                if a<=7:
                    assert clean(ans)==clean(add(ordinary(a+1,a,nu),ordinary(a,a+1,nu),-1))
                    cycle+=1
        coeff.cache_clear()
        partial.cache_clear()
    print("binary character comparisons by involution",checked)
    print("independent ordinary cycle comparisons",cycle)


if __name__=='__main__':
    assert __debug__
    symbolic()
    finite()
