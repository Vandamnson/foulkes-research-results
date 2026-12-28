"""The all-threes character and the projected scalar at two extra sites."""
from itertools import combinations, permutations
from math import prod
from base import eliminate, K, partial, coeff, PRIME, string, G, clean, mul, add


def occupied(s, c):
    # Lower index is the number s of rows. There are s+1 sites.
    g = mul(G(s-2, c-s), G(3, c-4))
    g = add(g, mul(G(s-1, c-s-1), string(2*c-2)))
    return clean(add(g, mul(string(c+1), G(s, c-s-2)), -1))


def expansion(s, c):
    B = add(string(2*s), mul(string(s-1), string(s-2)))
    g = mul(G(3, s-4), G(s+1, c-s))
    g = add(g, mul(B, G(s+1, c-s-1)))
    g = add(g, mul(mul(string(2), string(s+2)), G(s+1, c-s-2)), -1)
    return clean(add(g, mul(string(2), G(s+1, c-s-3))))


def projection(s):
    # Extract the cube coefficient at s-4 sites. Then extract six singletons
    # by inclusion-exclusion, independently of the predicted sign.
    k = s-2
    X = (1, 0)
    Y = (0, 1)
    fixed = [(1, j+2) for j in range(s-4)]
    binary = [X]*3+[Y]*3
    sites = tuple(range(6))

    def br(A, B):
        return A[0]*B[1]-A[1]*B[0]

    def vand(U):
        return prod(br(a, b) for a, b in combinations(U, 2))

    total = 0
    # C0 order and the permutations of the two remaining C sites are fixed.
    for J in combinations(sites, 2):
        left = [i for i in sites if i not in J]
        for perm in permutations(left):
            P, R = perm[:2], perm[2:]
            h = vand(fixed+[binary[i] for i in J])*vand([binary[i] for i in R])
            h *= prod(br(binary[i], binary[j])**k for i, j in zip(P, R))
            if not h:
                continue
            for mask in range(64):
                def D(T):
                    v = J+T
                    cols = [binary[i]+(binary[i] if mask >> i & 1 else (0, 0))
                            for i in v]
                    return eliminate(cols)[1]
                total += (-1)**mask.bit_count()*h*D(P)**2*D(R)
    # Nine choices of J, four choices of P, one cross pairing in two orders.
    # Each of the two squared differences gives coefficient -2.
    expected = 9*4*2*4*(-1)**k*vand(fixed+[X, Y])
    assert total % PRIME == expected % PRIME != 0, (s, total % PRIME, expected % PRIME)
    return total % PRIME


def main():
    n = 0
    for s in range(4, 17):
        for c in range(s, s+14):
            assert occupied(s, c) == expansion(s, c)
            n += 1
    print("character identities", n)
    n = 0
    for s in range(4, 9):
        for c in range(s, s+6):
            nu = (3,)*(s-2)
            g = K(s+1, c, nu)
            assert K(s, c, nu) == G(s, c-s-2)
            assert clean(add(g, mul(string(c+1), K(s, c, nu)), -1)) == occupied(s, c)
            n += 1
        partial.cache_clear()
        coeff.cache_clear()
    print("direct Weyl character pairs", n)
    for s in range(4, 13):
        print("s", s, "projected coefficient modulo", PRIME, projection(s))


if __name__ == "__main__":
    main()
