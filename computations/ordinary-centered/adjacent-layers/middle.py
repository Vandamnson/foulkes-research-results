"""Finite tests of the shared-core marker insertion. Python 3 standard library."""
from itertools import combinations, product, permutations
from math import factorial as fact, comb, prod

assert __debug__


def rank_mod(matrix, prime=1000000007):
    if not matrix:
        return 0
    m = [[x % prime for x in row] for row in matrix]
    i = 0
    for j in range(len(m[0])):
        pivot = next((k for k in range(i, len(m)) if m[k][j]), None)
        if pivot is None:
            continue
        m[i], m[pivot] = m[pivot], m[i]
        inv = pow(m[i][j], prime - 2, prime)
        row = m[i] = [(x * inv) % prime for x in m[i]]
        for k in range(i + 1, len(m)):
            if (c := m[k][j]):
                m[k] = [(x - c*y) % prime for x,y in zip(m[k], row)]
        i += 1
        if i == len(m):
            break
    return i


def test_transfer():
    # Basis Y0a^p Y0b^(r-p) Yia^u Yib^(t-u), direct powers of La+Lb.
    checks = 0
    for r in range(1, 12):
        for t in range(min(5, r)):
            for c in range(1, r-t+1):
                rows = list(product(range(r-c+1), range(t+c+1)))
                cols = list(product(range(r+1), range(t+1)))
                matrix = [[0]*len(cols) for _ in rows]
                for j,(p,u) in enumerate(cols):
                    for b in range(c+1):
                        if b <= p and c-b <= r-p:
                            i = rows.index((p-b,u+b))
                            matrix[i][j] += comb(c,b)*fact(p)//fact(p-b)*fact(r-p)//fact(r-p-c+b)
                assert rank_mod(matrix)==len(cols)
                checks += 1
    return checks


def test_unshuffle():
    # The polarized, antisymmetrized unshuffle on an ordered list.
    # Twisting the V permutation by sign sends it to the positive multinomial.
    count = 0
    for r in range(2,8):
        for s in range(1,min(r,4)):
            for cut in combinations(range(1,r),s):
                shape = (0,)+cut+(r,)
                fac=1
                for lo,hi in zip(shape,shape[1:]):
                    fac*=fact(hi-lo)
                total=0
                for perm in permutations(range(r)):
                    if all(perm[lo:hi]==tuple(sorted(perm[lo:hi]))
                           for lo,hi in zip(shape,shape[1:])):
                        sign = (-1)**sum(perm[i]>perm[j] for i in range(r) for j in range(i+1,r))
                        total += sign*sign
                        count+=1
                assert total*fac==fact(r)
    return count


def conversion(q, f, v):
    # Exponents for OE site conversion and grouping all V blocks together.
    return sum(q*(f[i]+v[i]) + v[i]*(q+f[j])
               for i in range(len(v)) for j in range(i+1,len(v)))


def test_site_sign():
    # At labelled output, move from prefix [donor, V tags] then old slots
    # to [donor, (old fixed, tags, old V) ...] by exterior reordering.
    # Twist the V permutation, cancelling all V-with-V intersections.
    # Verify independence of the tag profile at fixed total size.
    checks = 0
    for n in (2, 3, 4):
        for q, fd, vd in product(range(2), repeat=3):
            for f in product(range(2), repeat=n):
                for v in product(range(2), repeat=n):
                    signs = {}
                    for tags in product(range(2), repeat=n):
                        sign = conversion(q, f, v)
                        for i in range(n):
                            sign += tags[i] * sum(f[:i+1])  # pass fixed blocks
                            sign += tags[i] * sum(v[:i])  # pass old V blocks
                            sign += tags[i] * sum(v[:i])  # transpose V
                        out = (vd,)+tuple(u+t for u,t in zip(v,tags))
                        sign += conversion(q, (fd,)+f, out)
                        parity = sign % 2
                        assert signs.setdefault(sum(tags), parity) == parity
                        checks += 1
    return checks


def components():
    """Test (7) including unshuffle factors and subtract the two equations."""
    systems = columns = multipliers = 0
    for k in (1,2,3,4):
        for ds in product(range(4), repeat=k):
            if sum(ds)>6:
                continue
            B = max(2,sum(ds))
            n = 4*(B+3)
            # Keep the active shifts, two pure positions and n-k-2 other pure ones.
            labels = list(product(*(range(d+1) for d in ds)))
            z = 1-n
            delta = z**2*(1-z)**2
            grid = product(*(range(2,d+3) for d in ds))
            matrix = []
            for varied in grid:
                total = 6*n
                # Keep the total fixed while changing the tested entries.
                rest = n-k-2
                t,r = divmod(total-sum(varied)-6,rest)
                other = (t+1,)*r+(t,)*(rest-r)
                assert min(other)>=2 and max(other)<=20
                rows = []
                for pair in ((2,4),(3,3)):
                    gamma = varied+pair+other
                    assert len(gamma)==n and sum(gamma)==total
                    row = []
                    for beta in labels:
                        val = sum(z**g for g in gamma[k:])
                        for g,b in zip(varied,beta):
                            val += z**(g+b)
                        scale = 1
                        for d,g,b in zip(ds,varied,beta):
                            u = d+g
                            tags = g+b
                            raw = comb(u-1,tags-1)*fact(tags)*fact(d-b)
                            assert raw==fact(u-1)*tags and raw%fact(tags)==0
                            scale *= raw//fact(tags)
                            multipliers += 1
                        row.append(val*scale)
                    rows.append(row)
                diff = [x-y for x,y in zip(*rows)]
                expected = [delta*prod(prod(g+l for l in range(b,d))
                                        for g,b,d in zip(varied,beta,ds))
                            for beta in labels]
                assert diff==expected
                matrix.append(diff)
            assert rank_mod(matrix)==len(labels)
            systems += 1
            columns += len(labels)
    print("Differential factors, interpolation systems, columns",multipliers,systems,columns)


if __name__ == "__main__":
    print("Site signs",test_site_sign())
    print("Unshuffle signs",test_unshuffle())
    print("Transfer matrices",test_transfer())
    components()
