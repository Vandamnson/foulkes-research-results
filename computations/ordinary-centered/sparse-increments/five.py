"""Evaluate the highest inputs in degree four on five centered sites."""
from itertools import combinations,permutations
from math import prod,factorial

def bracket(x,y):return x[0]*y[1]-x[1]*y[0]

def volume(x,y,z):
    return x[2]*bracket(y,z)-y[2]*bracket(x,z)+z[2]*bracket(x,y)

def row(u,j):
    # Donor polarization is summed over distinct subsets of size j.
    # All normalizations are fixed separately in each column.
    slots=range(5)
    F=G=extra=0
    for S in combinations(slots,j):
        rest=sorted(set(slots)-set(S))
        m=prod(u[i][0] for i in rest)
        for y in u:
            F+=m*y[0]**(4-j)*prod(bracket(u[i],y) for i in S)
        for y,z in combinations(u,2):
            # Coefficient of t^2 in (y+t z) applied to all four slots.
            factors=[(y[0],z[0])]*(4-j)+[(bracket(u[i],y),bracket(u[i],z)) for i in S]
            G+=m*sum(prod(pair[int(k in T)] for k,pair in enumerate(factors))
                     for T in combinations(range(4),2))
        if j<=2:
            for y,z in combinations(u,2):
                extra+=m*bracket(y,z)**(2-j)*prod(volume(u[i],y,z) for i in S)
    return F,G,extra

def det(rows):
    if len(rows)==1:return rows[0][0]
    return sum((-1)**i*s*det([r[:i]+r[i+1:] for r in rows[1:]])
               for i,s in enumerate(rows[0]))

def data(configs):
    U=[q+[tuple(-sum(x) for x in zip(*q))] for q in configs]
    minors=[]
    for j in range(5):
        A=[row(u,j)[:2]+((row(u,0)[2],) if j==2 else ()) for u in U]
        extra=[row(U[0],k)[2] for k in (1,2)]
        minor=det(A[:len(A[0])])
        minors.append(minor)
    return minors+extra

def verify_polarization(configs):
    # Independent enumeration of all 120 bijections for the donor.
    # Recover the t^2 coefficient of a quartic by its even part.
    for q in configs:
        u=q+[tuple(-sum(x) for x in zip(*q))]
        for j in range(5):
            f=g=L=0
            for word in permutations(u):
                m=prod(v[0] for v in word[j:])
                def value(y):
                    return m*prod(bracket(x,y) for x in word[:j])*y[0]**(4-j)
                f+=sum(value(y) for y in u)
                for y,z in combinations(u,2):
                    even=value(tuple(a+b for a,b in zip(y,z)))+value(tuple(a-b for a,b in zip(y,z)))
                    assert even%2==0
                    g+=even//2-value(y)-value(z)
                    if j<=2:
                        L+=m*bracket(y,z)**(2-j)*prod(volume(x,y,z) for x in word[:j])
            assert (f,g,L)==tuple(t*factorial(j)*factorial(5-j) for t in row(u,j))

if __name__=='__main__':
    configs=[[(-2,1,1),(2,-1,-1),(1,1,1),(2,0,1)],
             [(-2,0,0),(1,-1,1),(-2,1,0),(-1,0,-1)],
             [(1,-1,-1),(1,-1,0),(-2,1,0),(-1,0,0)]]
    verify_polarization(configs)
    values=data(configs)
    assert values==[60456960,-84464640,-512234496,2293632,180288,-816,162]
    print('j=0 j=1 j=2 j=3 j=4 (6,2,1) (5,2,2)')
    print(*values)
