"""Independent integer checks of the near-rectangle transfer family.

No cofactor relation or complementary-minor signs are used here. Each
determinant is evaluated in its actual slot order. The squarefree derivative
in a set of edges is expanded among the b labeled determinant copies.
"""
from functools import lru_cache
from itertools import combinations, product
from math import prod
from random import Random


def determinant(rows):
    if not rows:
        return 1
    block = [list(row) for row in rows]
    sign = pivot = 1
    for k in range(len(block)-1):
        step = next((i for i in range(k, len(block)) if block[i][k]), None)
        if step is None:
            return 0
        if step != k:
            block[k], block[step] = block[step], block[k]
            sign *= -1
        for i in range(k+1, len(block)):
            for j in range(k+1, len(block)):
                z=block[i][j]*block[k][k]-block[i][k]*block[k][j]
                assert z % pivot == 0
                block[i][j]=z // pivot
        pivot=block[k][k]
    return sign * block[-1][-1]


def determinant_transfer(vectors, old, receivers, copies):
    edges = [(i,j) for i in receivers for j in old]
    row_options = [[None] + [(i,j) for j in old] for i in receivers]
    terms = []
    for chosen in product(*row_options):
        chosen = [edge for edge in chosen if edge is not None]
        substitution = {j:i for i,j in chosen}
        if len(substitution) < len(chosen):
            continue
        mask = sum(1 << edges.index(edge) for edge in chosen)
        value = determinant([vectors[substitution.get(j,j)] for j in old])
        terms.append((mask,value))

    @lru_cache(None)
    def extract(m, remaining):
        if not m:
            return int(not remaining)
        if remaining.bit_count() > m*len(receivers):
            return 0
        return sum(value*extract(m-1,remaining ^ subset)
                   for subset,value in terms if subset & remaining == subset)
    return extract(copies,(1 << len(edges))-1)


def check(a,gap,seed):
    b=a+gap
    rng=Random(seed)
    v=[[rng.randrange(-3,4) for _ in range(a-1)] for _ in range(b)]
    assert b%2==0
    source=sum((v[j][0]*determinant([v[k] for k in range(a) if k!=j]))**b
               for j in range(a))
    fixed_sums = []
    for j in range(b):
        result=0
        for receivers in combinations([k for k in range(b) if k!=j],gap):
            body=[k for k in range(b) if k!=j and k not in receivers]
            prefactor=prod(range(b-gap+1,b+1))*v[j][0]**a*prod(v[i][0] for i in receivers)
            result += prefactor*determinant_transfer(v,body,receivers,b)
        fixed_sums.append(result)
    assert source
    if gap==1:
        assert not any(fixed_sums)
    else:
        assert sum(fixed_sums)
    print('a',a,'b',b,'seed',seed,'source',source,
          'sum before averaging',sum(fixed_sums))


for a,gap in [(3,1),(5,1),(7,1),(4,2)]:
    for seed in [11,19]:
        check(a,gap,seed)
