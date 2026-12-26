"""Use the regular representation to test propagation of alternating projections."""
from itertools import combinations,permutations
from collections import Counter


def sign(images):
    return (-1)**sum(i>j for i,j in combinations(images,2))


def alternate(w,A):
    out = Counter()
    perms = [(p,sign(p)) for p in permutations(range(len(A)))]
    for word,c in w.items():
        for p,z in perms:
            x = list(word)
            for j,i in enumerate(A): x[i] = word[A[p[j]]]
            out[tuple(x)] += z*c
    return {u:c for u,c in out.items() if c}


def check(t,n):
    # Young symmetrizer: symmetrize first row, then alternate first column.
    # Distinct symbols encode permutations. Check every (t+1)-subset directly.
    B = tuple(range(t))
    w = {(u[0],)+B[1:]+u[1:]:1 for u in permutations((0,)+tuple(range(t,n)))}
    w = alternate(w,B)
    assert w
    for i in range(t,n):
        rhs = Counter()
        for word,c in w.items():
            for j in B:
                p = list(word)
                p[i],p[j] = p[j],p[i]
                rhs[tuple(p)] += c
        assert {u:c for u,c in rhs.items() if c} == w
    checks = 0
    for A in combinations(range(n),t+1):
        assert not alternate(w,A)
        checks += 1
    print("t n",t,n,"support",len(w),"alternations",checks)


if __name__ == "__main__":
    for t,n in ((2,5),(3,6),(4,7),(5,6)): check(t,n)
