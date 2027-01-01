"""Finite checks for the reduction and the rank-three example.

Use exact integers throughout. No test purports to find the asymptotic
threshold or to put an explicit value on the earlier constants.
"""


def shapes(n, a, cap):
    if a == 1:
        if n <= cap:
            yield (n,)
        return
    for x in range((n+a-1)//a, min(n, cap)+1):
        for y in shapes(n-x, a-1, x):
            yield (x,)+y


def examples():
    tested = 0
    for t in list(range(8, 401, 2)) + [10**i for i in (4, 8, 12, 50, 100, 250)]:
        a = t**6+1
        b = a+1
        q = 2*t*a
        z = a-2*t*t-1
        rest = a*b - q - (a-4)*z
        assert rest % 2 == 0
        u, h = divmod(rest//2, 3)
        top = tuple(2*(u+int(i<h)) for i in range(3))
        assert all(x % 2 == 0 for x in top+(q, z, b))
        assert sum(top)+q+(a-4)*z == a*b
        assert top[2] >= q >= z > 0 and 20*z > 19*a
        assert (top[2]-a)**4 >= a**5
        assert top[1]*top[2] < a**3 and top[1]*top[2]*q < a**4
        dev3, dev2 = q-z, q-z+top[2]-z
        assert t*dev3 <= 5*(top[2]-a)
        assert dev2 >= top[2]-a
        assert t*top[0] < a*a
        area = sum(top)+q-4*a
        hole = (a-4)*(a-z)
        assert area-hole == a and (area+hole)**4 >= a**5
        # Two-sided comparison at the scales used in the text.
        assert 0 < 2*t*t*a - 3*top[0] <= 2*t*a
        assert 0 < 2*t*a - dev3 < a
        tested += 1
    print("Gap-one families with three leading rows", tested)


def reduction():
    count = centers = 0
    for a in range(4, 8):
        for b in range(a+1, a+4):
            for lam in shapes(a*b, a, a*b):
                area = sum(max(x-a, 0) for x in lam)
                hole = sum(max(a-x, 0) for x in lam)
                assert area-hole == a*(b-a)
                assert area+hole == sum(abs(x-a) for x in lam)
                z = lam[2+(a-2)//2]
                dev = sum(abs(x-z) for x in lam[2:])
                assert (a-2)*abs(z-a) <= area-hole+dev+sum(abs(x-a) for x in lam[:2])
                assert area+hole <= dev+(a-2)*abs(z-a)+sum(abs(x-a) for x in lam[:2])
                count += 1
                for d in range(2, a):
                    z = lam[d+(a-d)//2]
                    dev = sum(abs(x-z) for x in lam[d:])
                    for c in (0, z, a, 2*a):
                        padded = sum(abs(x-c) for x in lam[d:])+(b-a)*c
                        assert dev <= padded
                        for r in range(d+1, a+1):
                            tail = sum(abs(x-c) for x in lam[r-1:])+(b-a)*c
                            assert padded <= tail+(r-1-d)*max(lam[d], c)
                            centers += 1
    print("Partitions and center comparisons", count, centers)


if __name__ == "__main__":
    examples()
    reduction()
