"""Compute the exceptional map on the alternating basis, by second weight."""
from collections import Counter, defaultdict
from itertools import combinations, product
from equations import rank

assert __debug__


def character(m,c,P,j,k,w):
    # Degrees here are chosen with ample twists for all runs.
    ans = Counter()
    if j < 0 or j > c-k+1:
        return ans
    D = m*c-P-k*j
    assert D >= 0
    for I in combinations(range(c-k+1),j):
        for t in range(D+1):
            ans[w+k*j+sum(I)+t] += 1
    return ans


def image(m,k,t,I):
    # Differentiate in x minus m times in y at x=y=z after removing (y-x)^k.
    # For each spectator u strip (u-z)^(k-1) from the answer. Expand the
    # remaining product of (u-z), and its derivative, into determinants.
    j = len(I)
    row = Counter()
    for i,h in enumerate(I):
        rest = I[:i]+I[i+1:]
        for eps in product(range(2),repeat=j-1):
            exps = tuple(a+b for a,b in zip(rest,eps))
            if len(set(exps))!=j-1:
                continue
            assert exps == tuple(sorted(exps))
            l = j-1-sum(eps)
            v = (-1)**(i+l)*(t-m*h+k*l)
            if v:
                assert t+h+l-1 >= 0
                row[(t+h+l-1,exps)] += v
    return row


def block(m,k,c,j):
    P = k*(m-1)
    D = m*c-P-k*j
    source = character(m,c,P,j,k,0)
    target = character(m+1,c,P+2*k+2,j-1,k,k+1)
    kernel = character(m,c,P,j,k+2,0)
    kernel.update(character(m+1,c,P+2*k,j-1,k+3,k))
    cokernel = character(m+3,c,P+6*k+8,j-3,k+3,3*k+4)
    cokernel.update(character(m+3,c,P+6*k+4,j-3,k+2,3*k+2))
    matrix = defaultdict(list)
    if 1 <= j <= c-k+1:
        for I in combinations(range(c-k+1),j):
            for t in range(D+1):
                ell = k*j+t+sum(I)
                matrix[ell].append(image(m,k,t,I))
    total = 0
    for ell in source.keys() | target.keys() | kernel.keys() | cokernel.keys():
        d = rank(matrix[ell])
        assert source[ell]-d == kernel[ell], (m,k,c,j,ell,"kernel",d)
        assert target[ell]-d == cokernel[ell], (m,k,c,j,ell,"cokernel",d)
        total += d
    return sum(source.values()),total,sum(target.values()),sum(kernel.values()),sum(cokernel.values())


def main():
    tests = both = columns = ranks = 0
    for k in (1,2,3,4):
        for m in (k+2,k+5):
            for c in range(k+3,k+8):
                for j in range(c-k+3):
                    src,r,tgt,ker,cok = block(m,k,c,j)
                    tests += 1
                    both += int(min(r,ker,cok)>0)
                    columns += src
                    ranks += r
                    if (k,m,c,j)==(2,4,7,3):
                        print("example k=2 M=4 c=7 j=3")
                        print("source",src,"rank",r,"target",tgt,"kernel",ker,"cokernel",cok)
    print("exterior degrees including the boundaries",tests)
    print("blocks with nonzero rank, kernel and cokernel",both)
    print("total source dimension",columns)
    print("total rank by exact elimination",ranks)


if __name__ == "__main__":
    main()
