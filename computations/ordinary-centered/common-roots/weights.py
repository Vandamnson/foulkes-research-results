"""Binary characters by a weight recurrence in the dual rows. Standard library only."""
from functools import cache
from itertools import product
from math import comb
from cluster import G, mul, add, hw, wedge
from collections import Counter

# Substitute a large integer for the binary weight variable. No intermediate
# truncations. Bound the final digits before unpacking.
BITS=256
BASE=1<<BITS


@cache
def transitions(T):
    coeffs=Counter()
    for step in range(1,T[0]+1):
        for alpha in product(*(range(x//step+1) for x in T)):
            j=sum(alpha)
            if not j: continue
            v=tuple(sorted((x-step*y for x,y in zip(T,alpha) if x>step*y),reverse=True))
            coeffs[step,j,v]+=j
    return coeffs


@cache
def euler_terms(T):
    out=Counter()
    for idx,x in enumerate(T):
        for step in range(1,x+1):
            v=tuple(sorted((t for i,y in enumerate(T)
                           if (t:=(y-step if i==idx else y))>0),reverse=True))
            out[step,v]+=1
    return out


def times_geometric(a,step,k):
    # a * (1 + BASE^step + ... + BASE^(step*(k-1)))
    v=0
    d=step*BITS
    while k:
        if k%2: v=a+(v<<d)
        k//=2
        if k:
            a+=a<<d
            d*=2
    return v


@cache
def small_char(l,n):
    return sum(x<<(BITS*i) for i,x in enumerate(G(l,n)))


@cache
def weight(n,l,T):
    if not T:
        return small_char(l,n)
    v=0
    for (step,j,rest),num in transitions(T).items():
        if step<=n:
            v+=num*times_geometric(weight(n-step,l,rest),step,l+j+1)
    for (step,rest),num in euler_terms(T).items():
        v-=num*times_geometric(weight(n,l,rest),step,2)
    value,err=divmod(v,sum(T))
    assert not err
    return value


@cache
def alternant(beta):
    terms=Counter()
    # Jacobi-Trudi expansion from the bottom row. Prune a term
    # immediately if its complete symmetric degree would be negative.
    def visit(i,cols,tup,sign):
        if i<0:
            terms[tuple(sorted(tup,reverse=True))]+=sign
            return
        for j,col in enumerate(cols):
            x=beta[i]+col-i
            if x>=0:
                visit(i-1,cols[:j]+cols[j+1:],tup+((x,) if x else ()),sign*(-1)**(i-j))
    visit(len(beta)-1,tuple(range(len(beta))),(),1)
    return {t:c for t,c in terms.items() if c}


def K(n,c,r,beta):
    """Complement beta padded relative to width r at n sites. r must be even."""
    assert c>=r and r%2==0 and len(beta)<=n-3 and max(beta,default=0)<=r
    l=c-r
    # Highest vectors are bounded by the dimension of all *ordered* binary
    # polynomials with dual row degrees beta, before the incidence quotient.
    # Count dual monomials by stars and bars, and bound each binary degree.
    D=sum(beta)
    upper=(l+D+1)**n
    for x in beta: upper*=comb(n+x-1,x)
    assert upper<BASE,(n,c,r,beta,upper.bit_length())
    value=sum(coeff*weight(n,l,T) for T,coeff in alternant(beta).items())
    assert value>=0
    out=[]
    for _ in range(n*l+D+1):
        value,rem=divmod(value,BASE)
        out.append(rem)
    assert not value and out==out[::-1] and all(m>0 for m in hw(out).values())
    return tuple(out)


def project(s,c,r,defect,h):
    """Outer Koszul quotient. h is the number of zero rows at s sites."""
    result=()
    for j in range(h+1):
        pol=K(s-j,c,r,(r,)*(h-j)+defect)
        result=add(result,mul(pol,wedge(c,j)),(-1)**j)
    assert all(t>0 for t in hw(result).values())
    return result


def check():
    from dual import dual
    from cluster import parts
    checked=0
    for r in (2,4,6):
        for n in range(4,9):
            for m in range(6):
                for beta in parts(m,r):
                    if len(beta)>n-3:continue
                    c=r+n//2
                    assert K(n,c,r,beta)==dual(n,c,r,beta),(n,c,r,beta)
                    checked+=1
    print('dual weight recurrence vs cycle and strip formula',checked)


if __name__=='__main__':
    check()

