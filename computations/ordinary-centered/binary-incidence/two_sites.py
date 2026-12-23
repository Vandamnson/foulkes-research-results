"""First-row Weyl coefficient with up to two site degrees beyond the cap."""
from equations import base, sys
sys.path.insert(0,str(base/"binary-pairs"))
from terms import M, add, lower, Counter
from increments import cycles, det, degree
from functools import cache
assert __debug__


def char(n,tail,c,r):
    # Outer exterior order r on the forbidden site letters.
    assert r in (0,1,2)
    B,q = tail[:2]
    if r==0:
        return degree(n,tail)
    if r==1 and B<=c or r==2 and B+q<2*(c+1):
        return 0
    assert q<=c and n>=3
    weighted = total = 0
    size = B+len(tail)
    rest = tail[1:]
    for mu,count in cycles(n-r):
        H = [1,-1]+[0]*(size-2)
        for e in mu:
            for i in range(e,size):
                H[i] += H[i-e]
        table = [[H[x+j-i] if x+j>=i else 0 for j in range(len(rest))]
                 for i,x in enumerate(rest)]
        if r==1:
            value = sum(H[:B-c])*det(table)
        else:
            weights = []
            for l in range(q+1):
                factor = 0
                for h in range(2*c+2-l,B+1):
                    N = h+l
                    multiplicity,rem = divmod(N-2*c-1-int(N%2==0)*(-1)**l,2)
                    assert not rem and multiplicity>=0
                    factor += multiplicity*H[B-h]
                weights.append(factor)
            for i,x in enumerate(rest):
                table[i][0] = sum(weights[l]*H[x-i-l] for l in range(min(q,x-i)+1))
            value = det(table)
        weighted += value*count
        total += count
    ans,rem = divmod(weighted,total)
    assert not rem and ans>=0
    return ans


def actual(n,c,tail):
    assert n>=3 and n*c>=sum(tail)+tail[0] and tail[1]<=c
    assert sum(tail[:3])<3*(c+1)
    vals = [char(n,tail,c,j) for j in range(3)]
    out = vals[0]-vals[1]+vals[2]
    assert out>=0
    return vals+[out]


def compare():
    L,q,v = 18,6,2
    a,b,B = 23,25,52
    h = q-2
    r,d = v+1,h-v
    nu = (q,)*v+(q-2,)*(L-2-v)
    assert 2*a+h+v*(v-1)//2<B<=L*(L-2*q)//2
    print("shape",(a*b-B-sum(nu),B)+nu)
    print("n c uncapped one two ordinary")
    for n,c in ((a,b),(b,a)):
        row = actual(n,c,(B,)+nu)
        print(n,c,*row,flush=True)
        if n==a:
            S = row[-1]
        else:
            T = row[-1]
    def increments(x):
        rho = (q-1,)*v+(x,)+nu[v:]
        return Counter({m:degree(m,rho)-degree(m-1,rho)
                        for m in range(L,b-r+2)})
    f,g = increments(h),increments(h+1)
    old = new = 0
    print("m matched former_bound_per_pair new_bound_per_pair")
    for m in range(L,b-r+1):
        z = min(f[m],g[m+1])
        if z:
            f[m] -= z
            g[m+1] -= z
            former = lower(a,b,m,r)[B-d]
            both = M(a,b,m,r,2).get(B-d,0)+M(a,b,m+2,r-1,2).get(B-d-2,0)
            print(m,z,former,both)
            old += z*former
            new += z*both
    for m in range(L,b-r+1):
        value = M(a,b,m,r)
        rest = f[m]*value.get(B-d,0)+g[m]*value.get(B-d-1,0)
        old += rest
        new += rest
    assert old<new<=T-S
    print("former polynomial lower estimate",old)
    print("strengthened lower estimate",new)
    print("ordinary difference",T-S)


if __name__=="__main__":
    compare()
