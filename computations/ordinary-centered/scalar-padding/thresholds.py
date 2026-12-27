"""Check the uniform bounds and print where the new order test ends."""
assert __debug__


def bound(r):
    return (3*r+9)//4


def last(a):
    old = max(j for j in range(1, a-1, 2) if 2*j < a)
    new = max([old]+[r for r in range(5, a-1, 2) if a-r >= bound(r)])
    return old, new


if __name__ == "__main__":
    checks = 0
    for r in range(5, 1002, 2):
        c = bound(r)
        J = r//2
        assert c >= 6 and J+r-1 <= r+c-2
        for h in range(1, r+1):
            A = (r+h)//2
            B = J+4+max(1, (r-h)//2)
            assert min(A, B) <= c
            checks += 1
    print("uniform inequalities:", checks)
    print("a old_R new_R first_unexcluded_by_order_alone")
    for a in [11, 15, 19, 21, 25, 35, 41, 61, 101, 201, 1001]:
        old, new = last(a)
        print(a, old, new, new+2)
