"""Polynomial identities and character tests for Overlap.md."""
from itertools import permutations, combinations, product
from math import comb, prod
from monomials import sign
from cluster import hw, add, mul, G
from bounds import spin_j


def det(rows):
    return sum(sign(perm)*prod(rows[i][j] for i,j in enumerate(perm))
               for perm in permutations(range(len(rows))))


def wronskian(k,x,y,s,t):
    def coeff(u,v,i):
        return comb(k,i)*u**(k-i)*v**i if 0<=i<=k else 0
    mat=[[coeff(u,v,i-j) for u,v in [(x,y),(s,t)] for j in (0,1)] for i in range(4)]
    expected=k*k*(k*k-1)//12*(x*t-y*s)**4*(x*s)**(2*k-4)
    assert det(mat)==expected


def tags(c):
    # Shape (2,1). Check the alternating coefficient after selecting the
    # exact transverse support, row labels and exponents in Section 3.
    # An initial column has two binary labels and either one or two transverse labels.
    ps=[0,1]+[i+2 for i in range(2,c)]
    choices=list(combinations(range(2,c),3))
    def extract(sites,tab):
        x,y,z=sites
        cols=[(0,1,x,z),(0,1,y)] if tab==0 else [(0,1,x,y),(0,1,z)]
        out={}
        # Expand both determinants before site alternation, keep rows 0,1 binary.
        for alpha,beta in product(permutations(cols[0]),permutations(cols[1])):
            e=sign(alpha)*sign(beta)
            powers=ps.copy()
            powers[alpha[1]]+=1
            powers[beta[1]]+=1
            trans=[(alpha[2],0),(alpha[3],1),(beta[2],0)]
            if len(set(i for i,r in trans))<3:
                continue
            for pi in permutations(range(c)):
                labels=tuple(sorted((pi[i],r) for i,r in trans))
                if labels[0][0]<2:
                    continue
                if any(powers[j]!=(ps[pi[j]] if pi[j]>=2 else [0,3][pi[j]]) for j in range(c)):
                    continue
                out[labels]=out.get(labels,0)+e*sign(pi)
        return {k:v for k,v in out.items() if v}
    for triple in choices:
        x,y,z=triple
        v=extract(triple,0)
        w=extract(triple,1)
        assert all(tuple(i for i,r in label)==triple for label in set(v)|set(w))
        a,b=((x,0),(y,0),(z,1)),((x,0),(y,1),(z,0))
        assert v.get(a,0)*w.get(b,0)!=v.get(b,0)*w.get(a,0)
    return 2*len(choices)


def run():
    count=0
    for k in range(2,25):
        for x,y,s,t in product((-2,0,1,3),repeat=4):
            wronskian(k,x,y,s,t)
            count+=1
    print('four-point Wronskian identities',count)
    count=0
    for k in range(2,42):
        for h in range(4,32):
            E,j=spin_j(k,h)
            assert E==2*min(abs(2*k-4+(2*i-h+2)*(k-1)) for i in range(h-1))
            assert E<=2*(k-1)
            u,v=2*k-4+j*(k-1),(h-2-j)*(k-1)
            order=2*min(u,v)
            survivors=[i for i in range(order+1)
                       if i<=u and i<=v and order-i<=u and order-i<=v]
            assert survivors==[order//2]
            count+=1
    print('transvectant choices',count)
    print('independent explicit (2,1) alternating polynomials at c=5,6',tags(5),tags(6))
    count=0
    for h in range(6,16):
        for N in range(4,33):
            for s in range(1,h-4):
                if (h-s)%2==0: continue
                p=(h-s+1)//2
                F=N-2*s-2
                if F<0: continue
                l1=(p-1)*(N-2)-2*s
                l2=p*(N-2)-2*s+2
                lower=mul(mul(G(l1,1),G(l2,1)),G(F,s))
                diff=hw(add(G(N,h),lower,-1))
                assert all(v>0 for v in diff.values())
                count+=1
    print('complete binary cluster character inclusions',count)


if __name__=='__main__':
    run()

