"""Test the prefix-kernel rank bound on two-term incidence diagrams.

V has differential d from degree -1 to 0, strictly raising the filtration.
The horizontal map is a quotient onto W, with differential induced by d.
Both are already in the form after the vertical transfer. The total
differential out of degree -1 is the stack of d and the quotient map.
"""
from random import Random
from collections import Counter
from transfer import rank
assert __debug__


def trial(rng,n):
    # Last coordinate 0 denotes the kernel of the quotient at the site.
    def sites():
        return [(m,t,j) for m in range(n) for t in range(2)
                for j in range(rng.randrange(3))]
    inputs,outputs = sites(),sites()
    cols = []
    for a,t,j in inputs:
        col = {}
        for row in outputs:
            b,u,h = row
            if b>a and u<=t and rng.randrange(3)==0:
                col[row] = rng.choice([-1,1])
        cols.append(col)

    full = projected = ker = 0
    upper = 0
    positive = strict = local_failure = False
    for m in range(n):
        through = [{i:v for i,v in col.items() if i[0]<=m} for col in cols]
        prev_q = [{i:v for i,v in col.items() if i[0]<m and i[1]} for col in cols]
        through_q = [{i:v for i,v in col.items() if i[0]<=m and i[1]} for col in cols]
        prev_and_q = [{i:v for i,v in col.items() if i[0]<m or i[1]} for col in through]
        # Rank on the m-th leading boundaries after projection comes from
        # inputs killed at all earlier positions before projecting.
        assert rank(prev_q)==projected
        mapped = rank(prev_and_q)-full
        v = rank(through)
        q = rank(through_q)
        k = rank([c for a,c in zip(inputs,through) if not a[1]])
        dV,dW,dK = v-full,q-projected,k-ker
        assert 0<=mapped<=dW and dK<=dV-mapped
        positive |= mapped<dW
        local_failure |= dK>dV-dW
        strict |= dK<dV-mapped
        upper += dV-dW
        full,projected,ker = v,q,k

    total = []
    for a,col in zip(inputs,cols):
        x = col.copy()
        if a[1]:
            x[(-1,)+a] = 1
        total.append(x)
    h = len(inputs)-rank(total)
    e = sum(not a[1] for a in inputs)
    assert h==e-ker
    # The quotient on whole images is always onto in this special model.
    # It need not be onto on a chosen graded part of the image.
    assert h>=e-upper
    if not positive:
        assert not local_failure
        assert strict==(h>e-upper)
    return positive,strict,local_failure


def main():
    rng = Random(230412)
    tests = Counter(trial(rng,n) for n in range(3,9) for _ in range(300))
    kept = sum(v for (pos,s,b),v in tests.items() if not pos)
    strict = sum(v for (pos,s,b),v in tests.items() if not pos and s)
    failed = sum(v for (pos,s,b),v in tests.items() if pos and b)
    assert 0<strict<kept and failed>0
    print("filtered two-term diagrams",sum(tests.values()))
    print("no positive incidence cohomology on initial boundaries",kept)
    print("among these, strict rank bound",strict)
    print("diagrams with failure at a single position if positive degrees are ignored",failed)


if __name__=="__main__":
    main()
