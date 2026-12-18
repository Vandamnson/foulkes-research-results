"""Check the two projection arguments via actual polynomials over a prime field."""
from math import comb
from itertools import permutations, combinations_with_replacement, combinations
from collections import Counter
from monomials import sign
from transfer import rank


def det_poly(k):
    # Transverse rows on the quotient. Last two sites are the two pivots.
    # Binary rows have pivot columns e1,e2 and nonpivots (1,i+1).
    a=k+2
    D=Counter()
    for pi in permutations(range(k)):
        poly={():sign(pi)}
        for row,j in enumerate(pi):
            v={}
            for key,c in poly.items():
                for site,w in [(j,1),(k,-1),(k+1,-j-1)]:
                    v[key+(row*a+site,)]=c*w
            poly=v
        D.update(poly)
    return {key:c for key,c in D.items() if c}


def full_rank(k,h):
    a=k+2
    cols=[]
    D=det_poly(k)
    for extra in combinations_with_replacement(range(k*k),h):
        pol=D
        for var in extra:
            row,j=divmod(var,k)
            nxt=Counter()
            for key,c in pol.items():
                for site,w in [(j,1),(k,-1),(k+1,-j-1)]:
                    nxt[tuple(sorted(key+(row*a+site,)))]+=c*w
            pol=nxt
        cols.append({key:c for key,c in pol.items() if len(set(i%a for i in key))==a and c})
    assert rank(cols)==len(cols)==comb(k*k+h-1,h)
    return len(cols)


def det(matrix):
    from math import prod
    n=len(matrix)
    return sum(sign(pi)*prod(matrix[i][j] for i,j in enumerate(pi)) for pi in permutations(range(n)))


def cofactor(H,col):
    return (-1)**(len(H)-1+col)*det([row[:col]+row[col+1:] for row in H[:-1]])


def mixed():
    # Seven sites, one dual row and f=product of its seven coordinates.
    # det^7 cancels the denominators. Test every pair of pivot columns
    # and use a generic moment curve for the other five columns.
    # Mixed coefficient of the two pivot scalars in the seven cofactors.
    passed=0
    for i,j in combinations(range(7),2):
        def vals(x,y):
            H=[[ (s+1)**r*(1 if r<2 else x if s==i else y if s==j else 1)
                 for s in range(7)] for r in range(7)]
            return [cofactor(H,s) for s in range(7)]
        base,dx,dy,dxy=vals(0,0),vals(1,0),vals(0,1),vals(1,1)
        poly={(0,0):1}
        for u,v,w,z in zip(base,dx,dy,dxy):
            terms={(0,0):u,(1,0):v-u,(0,1):w-u,(1,1):z-v-w+u}
            nxt=Counter()
            for (r,s),coeff in poly.items():
                for (a,b),c in terms.items():
                    if r+a<=1 and s+b<=1:
                        nxt[r+a,s+b]+=coeff*c
            poly=nxt
        assert poly[1,1]!=0
        passed+=1
    return passed


if __name__=='__main__':
    for k,h in [(1,2),(2,2),(2,3),(3,2),(3,3),(4,2)]:
        print('quotient dimension',k,'extra degree',h,'full rank modulo 1000003',full_rank(k,h))
    print('nonzero integer pivot coefficients',mixed())

