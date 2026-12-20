"""An independent check of the last contraction after polarization into a single variable."""
from collections import Counter
from math import comb
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'alternating-recovery'))
from operators import rank
assert __debug__


def transfer_reverse(F,D,b):
    # Apply v*d_z followed by z*d_v. Key i,j records second exponents on v,z.
    H=Counter()
    for (i,j),c in F.items():
        if b>j:
            H[i,j]+=c*(b-j)*(D+1-i)
            if i:
                H[i-1,j+1]+=c*(b-j)*i
        if j:
            H[i,j]+=c*j*(i+1)
            if D>i:
                H[i+1,j-1]+=c*j*(D-i)
    return H


def product(D,E,l,j):
    # Coefficient of u^l in x(v)^D x(z)^E z0^(n-j) z1^j, with x=(1,u).
    return Counter({(i,l-i+j):comb(D,i)*comb(E,l-i)
                    for i in range(max(0,l-E),min(D,l)+1)})


def check(a,g,k):
    E=a-1
    n=g+1
    b=E+n
    D=E*(k-1)
    shift=(k-1)*a*n+E*(D+1)+n
    assert shift-b*(D+1)==(k-1)*n
    total=0
    for s in range(D+b+1):
        input_rows=[]; op_rows=[]
        for j in range(max(0,s-D-E),min(s,n)+1):
            l=s-j
            F=product(D,E,l,j)
            G=Counter({u:a*n*w for u,w in F.items()})
            for idx,w in product(D-1,E+1,l,j).items():
                if n>j:
                    G[idx]-=E*(n-j)*w
                if j:
                    i,t=idx
                    G[i+1,t-1]-=E*j*w
            R=transfer_reverse(F,D,b)
            assert all((k-1)*G[u]==shift*F[u]-R[u] for u in set(G)|set(R)|set(F))
            input_rows.append(F)
            op_rows.append(G)
        t=rank(input_rows)
        assert t==rank(op_rows)==rank(input_rows+op_rows)
        total+=t
    assert total==(min(n,D)+1)*(D+b+1-min(n,D))
    print("a g k",a,g,k,"ordinary degree",D,"binary rank",total,"spectral margin",shift-b*(D+1),flush=True)


if __name__=="__main__":
    for args in [(4,1,2),(5,3,4),(6,5,7),(8,7,18),(10,4,24),(5,9,2)]:
        check(*args)
