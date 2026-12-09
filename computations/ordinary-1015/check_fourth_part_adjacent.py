"""Exact certificate for the small adjacent cases in fourth-part-adjacent.txt."""

from check_third_part_three import gaussian, multiplicity, shifted_sum


def weights(outer, inner, bound):
    # Coefficients of t^outer in the product (1-t*y^i*z^j)^(-1)
    # over i+j<=inner, truncated at z^4 and y^bound.
    rows = [[[0] * (bound + 1) for _ in range(5)] for _ in range(outer + 1)]
    rows[0][0][0] = 1
    for j in range(min(4, inner) + 1):
        for i in range(inner - j + 1):
            for k in range(1, outer + 1):
                for z in range(j, 5):
                    row = rows[k][z]
                    previous = rows[k - 1][z - j]
                    for y in range(i, min(bound, k * inner - z) + 1):
                        row[y] += previous[y - i]
    return rows[outer]


def adjacent_character(a):
    total = a * (a + 1)
    result = [0] * (total - 3)
    h = gaussian(2 * a - 3, a - 2)
    b = gaussian(2 * a - 3, a - 3)
    for i in range(2 * a - 3):
        shifted_sum(result, h, a - 1 + i)
    for i in range(5):
        shifted_sum(result, h, 2 * a - 5 + i, -1)
    shifted_sum(result, h, 2 * a - 3, -1)
    for i, value in enumerate(gaussian(a, 2)):
        shifted_sum(result, b, a + i, value)
    shifted_sum(result, b, 2 * a - 2, -1)
    assert result == result[::-1]
    return result


def check(a):
    total = a * (a + 1)
    last_r = (total - 4) // 2
    src = weights(a, a + 1, last_r + 1)
    dst = weights(a + 1, a, last_r + 1)
    char = adjacent_character(a) if a >= 4 else None
    gaps = []
    for r in range(4, last_r + 1):
        shape = (total - 4 - r, r, 4)
        gap = multiplicity(dst, shape) - multiplicity(src, shape)
        assert gap >= 0, (a, shape, gap)
        if char is not None:
            assert gap == char[r] - char[r - 1], (a, shape, gap)
        gaps.append(gap)
    return len(gaps), min(gaps), max(gaps)


if __name__ == "__main__":
    print("a    shapes    minimum gap    maximum gap")
    for a in range(3, 15):
        print(a, *check(a))
