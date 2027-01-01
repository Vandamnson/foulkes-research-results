"""Orbit evaluation in Flags.md. A nonsingular reduction certifies rational rank."""
from itertools import permutations, product
from math import prod, factorial
from random import Random

P = 1000003


def determinant(cols):
    mat = [list(v) for v in cols]
    n = len(mat)
    det = 1
    for j in range(n):
        pivot = next((k for k in range(j,n) if mat[k][j] % P),None)
        if pivot is None:
            return 0
        if pivot != j:
            mat[j],mat[pivot] = mat[pivot],mat[j]
            det = -det
        v = mat[j][j] % P
        det = det*v % P
        iv = pow(v,-1,P)
        for k in range(j+1,n):
            c = mat[k][j]*iv % P
            for i in range(j+1,n):
                mat[k][i] = (mat[k][i]-c*mat[j][i]) % P
    return det % P


def evaluate(j, sizes, fixed, blocks):
    states = list(product(*(permutations(range(d)) for d in sizes)))
    orders = max(sizes)**2
    reference = [r[:j] for r in fixed[:j]]
    matrix = []
    for wanted in states:
        recipe = [[(i,c+1) for i,u in enumerate(images) for c in range(d)
                   if c!=u] for d,images in zip(sizes,wanted)]
        row = []
        for image in states:
            value = 1
            for h in range(orders):
                cols = list(reference)
                for r,items in enumerate(recipe):
                    if h>=len(items):
                        continue
                    i,c = items[h]
                    b = blocks[r][image[r][i]]
                    cols[r] = [b[k]-c*reference[r][k] for k in range(j)]
                value = value*determinant(cols)%P
                if not value:
                    break
            row.append(value)
        matrix.append(row)
    return matrix

def run():
    rng = Random(70031)
    cases = [(1,[4]),(2,[3,2]),(3,[3,2,2]),(4,[2,2,2,2]),
             (3,[4,2]),(2,[3,3]),(4,[3,2])]
    special = generic = 0
    for j,sizes in cases:
        fixed = [[int(i==k) for k in range(j)] for i in range(j)]
        blocks = [[[c*v for v in fixed[r]] for c in range(1,d+1)]
                  for r,d in enumerate(sizes)]
        mat = evaluate(j,sizes,fixed,blocks)
        assert len(mat) == prod(factorial(d) for d in sizes)
        assert all(bool(e)==(i==k) for i,row in enumerate(mat) for k,e in enumerate(row))
        special += len(mat)**2
    for trial in range(3):
        fixed = [[rng.randrange(2,300) for _ in range(4)] for _ in range(4)]
        for j,sizes in cases:
            blocks = [[[rng.randrange(2,300) for _ in range(4)] for _ in range(d)]
                      for d in sizes]
            mat = evaluate(j,sizes,fixed,blocks)
            assert determinant(mat)
            generic += 1
    print("specialized entries",special)
    print("full-rank matrices with shared reference columns",generic)
    print("largest orbit",max(prod(factorial(d) for d in sizes) for _,sizes in cases))


if __name__=="__main__":
    run()
