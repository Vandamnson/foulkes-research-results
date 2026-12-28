"""Direct odd-column expansion, followed by independent checks of the cubic jets."""
from itertools import permutations
from collections import defaultdict
from math import comb,factorial
from fractions import Fraction
assert __debug__

def sign(perm):
    return (-1)**sum(x>y for i,x in enumerate(perm) for y in perm[i+1:])
def ext(even):
    # Project the determinant to three copies of the two-dimensional quotient.
    M=[((1,0),(0,1)),((0,0),(1,0)),((0,1),(0,0))] # columns
    cols=[]
    extra=[]
    for k in range(3):
        col=[[] for _ in range(6)]
        ev=[]
        for i,j,t in permutations(range(3)):
            if t!=k:continue
            for a in range(2):
                idx=2*i+a
                for h,val in enumerate(M[k][a]):
                    if val:col[2*j+h].append((idx,sign((i,j,k))*val))
                if even and (j,a)==(2,0):ev.append((idx,sign((i,j,k))))
        if even:
            for h,val in enumerate(M[k][0]):
                if val:col[4+h].append((6+k,val))
            ev.append((6+k,1))
            extra.append(ev)
        cols.extend((col,col))
    value=0
    for perm in permutations(range(6)):
        state={0:sign(perm)}
        for choice in [col[j] for col,j in zip(cols,perm)]+extra:
            out=defaultdict(int)
            for mask,count in state.items():
                for a,v in choice:
                    if not mask>>a&1:
                        out[mask|(1<<a)]+=count*v*(-1)**((mask>>a).bit_count())
            state=out
        value+=state.get((1<<(9 if even else 6))-1,0)
    return value

def project():
    # In each block row the linear change on X is (I - u u*).
    # Integrate monomials exactly for uniform u on the complex unit sphere.
    M=[((1,0),(0,1)),((0,0),(1,0)),((0,1),(0,0))]
    cols=[]
    for i in range(3):
        for a in range(2):
            col=[[] for _ in range(6)]
            for j in range(3):
                if i==j:continue
                k=3-i-j
                val=sign((i,j,k))
                for h,m in enumerate(M[k][a]):
                    if not m:continue
                    col[2*j+h].append((k,val,(),()))
                    if a==0:
                        for row in range(3):
                            col[2*row+h].append((k,-val,(row,),(j,)))
            cols.append(col)
    out=defaultdict(int)
    for perm in permutations(range(6)):
        V={((),(),()):sign(perm)}
        for i,j in enumerate(perm):
            A=defaultdict(int)
            for k,m,l,r in cols[i][j]:
                for (z,x,y),v in V.items():
                    A[(z+(k,),x+l,y+r)]+=m*v
            V=A
        for (z,x,y),v in V.items():
            if sorted(z)==[0,0,1,1,2,2] and sorted(x)==sorted(y):
                out[tuple(x.count(i) for i in range(3))]+=v
    raw=out[(0,0,0)]
    avg=sum(Fraction(2*factorial(i)*factorial(j)*factorial(k)*c,factorial(i+j+k+2))
            for (i,j,k),c in out.items())
    print("unmodified determinant and color average",raw,avg)
    assert raw!=0 and 4*avg==raw

def det(cols):
    u=[c[:] for c in cols]
    n=len(u)
    assert all(len(v)==n for v in u)
    prev=sg=1
    for i in range(n-1):
        if u[i][i]==0:
            k=next((t for t in range(i+1,n) if u[t][i]),None)
            if k is None:return 0
            u[i],u[k]=u[k],u[i]
            sg=-sg
        for j in range(i+1,n):
            for k in range(i+1,n):
                v,r=divmod(u[i][i]*u[j][k]-u[i][k]*u[j][i],prev)
                assert not r
                u[j][k]=v
        prev=u[i][i]
    return sg*u[-1][-1]

def jet(q):
    # W is cut out by the constant coefficient plus epsilon times exponent two.
    def F(t,j):
        d=2*q-1
        return [0]*j+[comb(d,i)*t**i for i in range(d+1)]+[0]*(q-j)
    values=(0,1,3)
    W=[F(t,j) for t in values for j in range(1,q+1)]
    assert not det(W)
    c=0
    for h,t in enumerate(values):
        a=W[:]
        a[h*q+1]=F(t,0)
        c-=det(a)
    return c

if __name__=='__main__':
    project()
    for even in (False,True):
        c=ext(even)
        print("block coefficient with extra evaluations",even,c)
        assert c
    for q in range(5,17):
        c=jet(q)
        print("q",q,"order-two jet sign",1 if c>0 else -1,"digits",len(str(abs(c))))
        assert c
