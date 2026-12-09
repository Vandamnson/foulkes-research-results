"""Third part eight, fixed odd differences. Exact arithmetic throughout."""
from ternary_gaussian import (Counter, defaultdict, extract, D, mul, add, divide,
                              binom, shift, ev, slice_poly, base)
from functools import cache
from math import comb, factorial
from check_height_two import diffs
from check_diagonal_layers import envelope

def residue(E,n,a,r=0):
    V=Counter()
    for (k,j),v in E.items():
        e=j+k*a
        assert e%2==0
        V[e//2%n]+=v*e**r
    if n==1:return (V[0],)
    if n==6:return V[0]-V[3]-V[2]+V[5],V[1]-V[4]+V[2]-V[5]
    z=n//2 if n in (2,4) else 1
    return tuple(V[i]-V[i+z] for i in range(n-z))

@cache
def cost(n,i,u,L):
    P=shift(mul(*(binom(0,2*k) for k in range(1,7) if k!=n),
                *(binom(0,2*(u-k)) for k in range(i))),
            0,n-1-i*u+i*(i+1)//2)
    if i==1:return shift(mul(divide(P,0,2),binom(0,2*L)),0,1-L)
    assert i==2
    return mul(divide(P,0,2),{(0,k):1 for k in range(1-L,L,2)})

def options(d,n,a):
    for s,u,v in [(1,a-4,a+d-3),(-1,a+d-4,a-3)]:
        i=1+(-v)%n
        if i>2 or (u%n)<i:continue
        for j in range(2*n):
            L=v-n+j if i==1 else 1+j
            if (n-1-i*u+i*(i+1)//2+1-L)%2:continue
            assert L>0 and (v+i-1)%n==0
            assert n%2 or i==2 or u%2==0
            assert i==1 or v-1>=v+i-1-n
            assert i==2 or L-1>=v-n-1
            P=cost(n,i,u,L)
            assert max(abs(k) for _,k in P)<=2*(a+d+6)+42
            yield (s*i,j),P,L if i==2 else 1

def match(d,n,a,R):
    for rule,P,bound in options(d,n,a):
        if n in (3,4,6) and abs(rule[0])!=1:continue
        row=residue(P,n,0,int(n==3))
        if not any(row):continue
        j=next(i for i,x in enumerate(row) if x)
        c=R[j]//row[j]
        if c>0 and all(x*c==y for x,y in zip(row,R)):
            return rule,c,bound,P
    raise AssertionError((d,n,a,R))

def poles(d,E,A):
    for n in (1,2,3):
        for r in range(6//n-(n==3)):
            for a in range(n*(r+1)):
                assert not any(residue(E,n,a,r))
    count=0
    # Orders 4 and 5 have no interactions with the order-three correction.
    for n in (4,5):
        for a in range(A,A+n):
            R=residue(E,n,a)
            if not any(R):continue
            rule,c,bound,P=match(d,n,a,R)
            assert c*bound<=(1 if n==4 else 10)
            count+=1
    for a in range(A,A+6):
        P=ev(E,a)
        P1=ev(E,a+6)
        R=residue(P,6,0)
        charge=0
        if any(R):
            rule,c,bound,C=match(d,6,a,R)
            assert c*bound<=1
            charge+=c*bound
            P=add(P,shift(C,c=-c))
            Q=dict((key,cost0) for key,cost0,_ in options(d,6,a+6))[rule]
            P1=add(P1,shift(Q,c=-c))
            count+=1
        R=residue(P,3,0,1)
        S=residue(P1,3,0,1)
        if not any(R) and not any(S):continue
        rule,c,bound,C=match(d,3,a,R)
        coeff=residue(C,3,0,1)
        j=next(i for i,x in enumerate(coeff) if x)
        step=S[j]//coeff[j]-c
        assert step>=0 and all(v==(c+step)*x for v,x in zip(S,coeff))
        assert abs(rule[0])==1 and bound==1
        assert 3*(c+charge+11)<=a+d+60 and step<=2
        count+=1
    return count

def certificate(d,A,E):
    # First differences after changing to q=t^2. Slopes -3,...,3.
    groups=defaultdict(list)
    for (i,j),c in E.items():
        assert i%2==j%2==0 and abs(i)<=6
        groups[-i//2].append((j//2,c))
    R=max(abs(j) for g in groups.values() for j,c in g)+2
    K=max(80,A,R+2,d+7)
    scale=factorial(4)*60**4
    lim=8*K+400
    parts=[1]+[0]*lim
    for j in range(2,7):
        for k in range(j,len(parts)):parts[k]+=parts[k-j]
    data={}
    for i,g in groups.items():
        vals=[sum(parts[h-j]*c for j,c in g if h>=j)for h in range(-R,lim-R)]
        # Duplicating each index with zero padding lets us reuse the parity envelope.
        lo=envelope([u for x in vals for u in (x,0)],120,4*R,4,120)[0]
        data[i]=vals,lo

    def value(x,y,ell,mask,pen):
        a=x+y if ell<3 else x
        h=ell*a+y
        z=-(a+d+60)*scale//3*pen
        for i,(v,lo) in data.items():
            b=i*a-h
            if b< -R:continue
            moving=(mask&1 and i!=ell) or (mask&2 and (ell==3 or i!=ell+1))
            if not moving:
                z+=v[b+R]*scale
            else:
                assert b>=R
                u=0
                for c in reversed(lo):u=u*(2*b-2*R)+c
                assert u%16==0
                z+=u//16
        return z

    count=0
    for l in range(4):
        for mask in range(4):
            dx=mask&1
            dy=mask>>1
            for x in [K] if dx else range(K):
                for y in [K] if dy else range(K):
                    if (x+y if l<3 else x)<A:continue
                    pen=l==0 or (l==1 and y<=d+6)
                    out=[list(diffs([value(x+i,y+j,l,mask,pen) for i in range(4*dx+1)]))
                         for j in range(4*dy+1)]
                    for col in zip(*out):
                        assert min(diffs(list(col)))>=0,(d,R,l,mask,x,y,col)
                    count+=1
    return R,K,count

def verify(d):
    rows,E=extract(8,d,4)
    assert set(rows)==set(range(9))-{4}
    assert all(k==2 and c>=0 for row in rows.values() for (k,j),c in row.items())
    A=max(35,max((-j+1)//2 for row in rows.values() for k,j in row))
    assert A>d+6
    assert E=={(-i,42-j):v for (i,j),v in E.items()}
    P=mul(slice_poly(8,d),binom(0,2))
    for i,C in rows.items():
        term=add(*({(-2,1-j):c,(2,1+j):-c}for (_,j),c in C.items()))
        P=add(P,shift(mul(base(d,i,8),D(8),term),c=-1))
    assert P==mul(base(d,4,8),E,binom(0,2),binom(0,14),binom(0,16))
    print('gap, cutoff, pole rules, sign grid',d,A,poles(d,E,A),certificate(d,A,E),flush=True)
    return A
if __name__=='__main__':
    if not __debug__:raise RuntimeError('Assertions required')
    for d in range(1,22,2):verify(d)
