"""Two interacting cohomology terms and their four corner polynomials."""
from collections import Counter
from boundary import mul, add, clean, image, kernel, cokernel, positive, string
from kernels import G
from character import wedge


def parameters(r):
    # h, t, M, beta
    return ((3, r, r, 1-r), (4, r-1, r+1, -r-1),
            (3, r-2, r+3, -r-9), (4, r-2, r+3, -r-13))


def section(n, c, h, t, M, beta):
    f = ()
    for j in range(t, min(n-M, c-h+1)+1):
        u = M*c+beta-h*j
        assert u >= 0
        term = mul(mul(wedge(c-h, j), string(u+1)), G(c, n-M-j))
        f = add(f, term, (-1)**(j-t))
    return clean(f)


def split(r, n, c):
    return tuple(section(n, c, *data) for data in parameters(r))


def total(values):
    f = ()
    for g in values:
        f = add(f, g)
    return clean(f)


def independent_rows(r, n, c):
    return clean(add(section(n, c, 1, r, r, 1-r),
                     section(n, c, 1, r, r+1, -r-3)))


def corrected(r, n, c):
    return clean(add(independent_rows(r, n, c),
                     mul(image(r, c, r), G(c, n-2*r)), -1))


def cycles(r, n, c):
    f = ()
    for j in range(r, min(n-r, c)+1):
        w = add(kernel(r, c, j), cokernel(r, c, j), -1)
        if j == r:
            w = kernel(r, c, j)
        f = add(f, mul(w, G(c, n-r-j)), (-1)**(j-r))
    if n >= r+c+1:
        f = add(f, mul(cokernel(r, c, c+1), G(c, n-r-c-1)), (-1)**(c-r))
    return clean(f)


def main():
    counts = Counter()
    for r in range(3, 11):
        for c in range(r+1, 2*r+5):
            for n in range(2*r, 2*r+6):
                f = corrected(r, n, c)
                assert total(split(r, n, c)) == f
                assert cycles(r, n, c) == f
                assert positive(f)
                counts["four terms versus subtraction and cycles"] += 1
        for a in range(2*r, 2*r+5):
            for b in range(a+1, a+6):
                for u, v in zip(split(r, b, a), split(r, a, b)):
                    assert positive(clean(add(u, v, -1)))
                    counts["individual corner comparisons"] += 1
    for k, v in sorted(counts.items()):
        print(k, v)
    for r, n, c in [(3, 6, 6), (4, 8, 8), (5, 10, 10), (6, 12, 12)]:
        print("r n c", r, n, c, "before", sum(independent_rows(r, n, c)),
              "image", sum(image(r, c, r)), "after", sum(corrected(r, n, c)))


if __name__ == "__main__":
    main()
