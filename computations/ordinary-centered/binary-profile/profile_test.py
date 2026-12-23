"""Enumerate short profiles and check the two endpoints and simple criterion."""
from itertools import combinations_with_replacement
from ordinary import scores
assert __debug__


def main():
    total = valid = high = interior = internal_only = closes = 0
    for L in range(6,13):
        for q in range(3,L-2):
            V = L-q
            for seq in combinations_with_replacement(range(1,q+1),L-3):
                nu = (q,)+tuple(reversed(seq))
                P = 2*q+sum(nu)
                A = scores(nu)
                f = min(A)
                tau = (q,q)+nu
                col = [sum(x>=i for x in tau) for i in range(1,q+1)]
                assert A==[(L-i)**2-2*sum(col[i:]) for i in range(q+1)]
                assert L*(L-2*q)<=f<=V*V
                assert q*q*f>=q*q*V*V-max(0,P-q*V)**2
                if P<=q*V:
                    assert f==V*V
                total += 1
                if f<2*q:
                    continue
                valid += 1
                high += int(2*q>=L)
                interior += int(f<min(A[0],A[-1]))
                internal_only += int(f//2<min(A[0],A[-1])//2)
                assert V>=3 and 2*P+f<=L*L
                for v in range(1,V+1):
                    assert (L-v-1)*L-P+2*v+2>0
                    closes += 1
    print("diagrams",total,"admitting some B",valid)
    print("eligible with 2q >= L",high)
    print("strictly internal minimum",interior)
    print("internal minimum changes integer B bound",internal_only)
    print("finite degree margins",closes)
    assert internal_only>0
    for n in range(2,501):
        L = 4*n*n
        q,V = L-4*n,4*n
        a = L+V
        p = q+2*L-4
        B = 2*L
        assert a%2==q%2==0 and a+q==B and L<=2*q
        assert p+2*q<=q*V and V**2==2*B
        assert q+2<=a+1 and 2*B+p<=a*(a+1)
    print("boundary family parameters through n",n)


if __name__=="__main__":
    main()
