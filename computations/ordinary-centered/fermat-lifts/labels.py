"""Check determinant assignments, capacities and both permutation signs."""
from itertools import permutations
from math import factorial
from random import Random
from sympy import Matrix


def bits(j):
    return [set(i for i in range(j) if (i>>k)&1) for k in range((j-1).bit_length())]


def exhaustive(j):
    A = set(range(j))
    count = scans = 0
    for p in permutations(A):
        if all({p[i] for i in B} == B for B in bits(j)):
            assert p == tuple(range(j))
            count += 1
    for mask in range(1<<j):
        idx = sorted(i for i in A if mask>>i&1)
        keep = 0
        for perm in permutations(idx):
            pi = dict(zip(idx,perm))
            scans += 1
            if all(all((pi[i] in B)==(i in B) for B in bits(j)) for i in idx):
                assert perm == tuple(idx)
                keep += 1
        assert keep == 1
    assert count == 1
    return scans


def capacities(j,L,b):
    # One entry per vertex, counting the free tensor positions.
    assert max(b)<=L
    available = {(kind,l,i):j for kind in (0,1) for l in range(L)
                 for i in range(j) if not kind or l<b[i]}
    B = 0
    def use(lst):
        nonlocal B
        assert len(lst)==j and [v[2] for v in lst]==list(range(j))
        for v in lst:
            available[v] -= 1
            assert available[v] >= 0
        B += 1
    for l in range(L):
        use([(0,l,i) for i in range(j)])
        if l:
            for mask in bits(j):
                for side in (0,1):
                    use([(0,l-int((i in mask)^side),i) for i in range(j)])
        I = set(i for i in range(j) if l < b[i])
        for mask in [I]+[a&I for a in bits(j)]:
            if mask:
                use([(int(i in mask),l,i) for i in range(j)])
    assert B<=j*L
    for i in range(j):
        s = sum(available[0,l,i] for l in range(L))
        s += sum(available[1,l,i] for l in range(b[i]))
        assert s-(j*L-B)==j*b[i]
    return B,j*L-B,min(available.values())


def signs(j,L):
    # U=(Sym^j H)^(tensor j). Take the signed sum of x_i^j in the
    # distinct tensor positions, and read the x_1^j,...,x_j^j coordinate.
    k,m = j*j,j*j+j*L
    rng = Random(117+j)
    g = Matrix(j,j,lambda i,l: rng.randrange(1,6)+int(i==l)*40)
    q = g.inv()
    group = list(permutations(range(j)))
    def sgn(p):
        return (-1)**sum(x>y for i,x in enumerate(p) for y in p[i+1:])
    def component(z):
        raw = sum(sgn(p)**m*product(z[i,p[i]]**j for i in range(j)) for p in group)
        return raw
    def product(vals):
        y = 1
        for t in vals:
            y *= t
        return y
    start = g.det()**k * component(q)
    assert start != 0
    total = 0
    for p in group:
        # For h=permuted rows of g, h^(-1) is q with columns in order p.
        val = (sgn(p)*g.det())**k*component(q[:,list(p)])
        assert val == sgn(p)**(j*L)*start
        total += (sgn(p)*g.det())**(j*L)*val
    assert total == factorial(j)*g.det()**m * component(q)
    return (k%2,m%2,(j*L)%2,len(group))


def fermat(j):
    # Directly sum over the row choices in the two blocks. One local
    # determinant in each requires a permutation before the exchanged tests.
    masks = bits(j)
    assert len(masks)<j
    def parity(p):
        return (-1)**sum(x>y for i,x in enumerate(p) for y in p[i+1:])
    group = list(permutations(range(j)))
    single = sum(parity(p)**j for p in group)
    assert single == (0 if j%2 else factorial(j))
    value = survivors = 0
    for p in group:
        for q in group:
            z = (parity(p)*parity(q))**(j-len(masks))
            for mask in masks:
                u = tuple(q[i] if i in mask else p[i] for i in range(j))
                v = tuple(p[i] if i in mask else q[i] for i in range(j))
                if len(set(u))<j or len(set(v))<j:
                    z = 0
                    break
                z *= parity(u)*parity(v)
            if z:
                assert p==q
                survivors += 1
            value += z
    assert value == survivors == factorial(j)
    return single,value


def paired(j):
    # In the shear construction enumerate positions in every determinant
    # and verify the support budget even if all designated columns swap.
    f = j//32
    L = len(bits(j))
    assert f+L<j and L+2*f<=j//4
    uses = [[0]*j for _ in range(2)]
    for column in range(j):
        for side in range(2):
            for i in range(j):
                src = side ^ int(column<L and ((i>>column)&1))
                uses[src][i] += 1
    assert all(x==j for row in uses for x in row)
    return L,f,L+2*f


if __name__ == "__main__":
    print("permutations in all subsets checked",sum(exhaustive(j) for j in range(2,9)))
    print("twist, prescribed sign, determinant parity, permutations")
    for j in [3,4,5]:
        for L in [j+2,j+3]:
            print(j,L,*signs(j,L))
    print('rank, isolated block at Fermat, paired blocks at Fermat')
    for j in [3,4,5]:
        print(j,*fermat(j))
    rng = Random(19)
    print("rank, layers, tests, fillers, minimum spare, digits, marked columns, support cap")
    for j in [128,129,160,255,256,257,515]:
        for L in [1,3,11]:
            b = [0,L]+[rng.randrange(L+1) for i in range(j-2)]
            print(j,L,*capacities(j,L,b),*paired(j))
